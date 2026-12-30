#!/usr/bin/env python3
"""UDP relay for Spider-Man co-op. Host runs this (or forwards the UDP port).

Each client sends its own state; the server keeps the latest state per player
and broadcasts a snapshot of everybody *else* to each client at TICK_HZ.
"""
import asyncio, struct, time, argparse

MAGIC, MAX_PLAYERS, TIMEOUT = 0x5350, 8, 5.0
JOIN, WELCOME, STATE, LEAVE = 1, 2, 3, 4
HDR = struct.Struct("<HBBI")                 # magic, type, count, seq
STATE_FMT = struct.Struct("<B3f4f3fI")       # id, pos, rot, vel, anim  (45 bytes)


class Relay(asyncio.DatagramProtocol):
    def __init__(self, tick_hz):
        self.players = {}   # addr -> dict(id, last_seen, state_bytes)
        self.seq = 0
        self.tick_hz = tick_hz

    def connection_made(self, transport):
        self.transport = transport
        asyncio.ensure_future(self.broadcast_loop())

    def free_id(self):
        used = {p["id"] for p in self.players.values()}
        return next((i for i in range(MAX_PLAYERS) if i not in used), None)

    def datagram_received(self, data, addr):
        if len(data) < HDR.size:
            return
        magic, ptype, count, _ = HDR.unpack_from(data)
        if magic != MAGIC:
            return
        now = time.monotonic()
        if ptype == JOIN:
            p = self.players.get(addr)
            if p is None:
                pid = self.free_id()
                if pid is None:
                    return  # lobby full
                p = self.players[addr] = {"id": pid, "state": None}
                print(f"+ player {pid} joined from {addr[0]}:{addr[1]}")
            p["seen"] = now
            self.transport.sendto(HDR.pack(MAGIC, WELCOME, 1, 0) + bytes([p["id"]]), addr)
        elif ptype == STATE and addr in self.players and count == 1:
            if len(data) < HDR.size + STATE_FMT.size:
                return
            p = self.players[addr]
            p["seen"] = now
            # Never trust the client's id field; stamp the server-assigned one.
            body = bytearray(data[HDR.size:HDR.size + STATE_FMT.size])
            body[0] = p["id"]
            p["state"] = bytes(body)
        elif ptype == LEAVE and addr in self.players:
            print(f"- player {self.players.pop(addr)['id']} left")

    async def broadcast_loop(self):
        while True:
            await asyncio.sleep(1 / self.tick_hz)
            now = time.monotonic()
            for addr in [a for a, p in self.players.items() if now - p["seen"] > TIMEOUT]:
                print(f"- player {self.players.pop(addr)['id']} timed out")
            self.seq += 1
            for addr, me in self.players.items():
                others = [p["state"] for a, p in self.players.items() if a != addr and p["state"]]
                if others:
                    pkt = HDR.pack(MAGIC, STATE, len(others), self.seq) + b"".join(others)
                    self.transport.sendto(pkt, addr)


async def main(host, port, hz):
    loop = asyncio.get_running_loop()
    await loop.create_datagram_endpoint(lambda: Relay(hz), local_addr=(host, port))
    print(f"Spider-Man co-op relay listening on UDP {host}:{port} ({hz} Hz, max {MAX_PLAYERS} players)")
    await asyncio.Event().wait()

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="0.0.0.0")
    ap.add_argument("--port", type=int, default=27015)
    ap.add_argument("--hz", type=int, default=30)
    a = ap.parse_args()
    asyncio.run(main(a.host, a.port, a.hz))
