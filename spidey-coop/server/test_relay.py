#!/usr/bin/env python3
"""Spins up the relay and 5 fake players; checks each sees the other 4 (and not itself)."""
import asyncio, socket, struct, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import relay as R

async def client(port, n, results):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.setblocking(False)
    loop = asyncio.get_running_loop(); dst = ("127.0.0.1", port)
    s.sendto(R.HDR.pack(R.MAGIC, R.JOIN, 0, 0), dst)
    pid = None
    for tick in range(40):
        s.sendto(R.HDR.pack(R.MAGIC, R.STATE, 1, tick) +
                 R.STATE_FMT.pack(99, n * 10.0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0), dst)  # id=99 must be overwritten
        await asyncio.sleep(0.03)
        try:
            while True:
                data = s.recv(2048)
                _, t, c, _ = R.HDR.unpack_from(data)
                if t == R.WELCOME: pid = data[R.HDR.size]
                elif t == R.STATE:
                    seen = {R.STATE_FMT.unpack_from(data, R.HDR.size + i * R.STATE_FMT.size)[0:2] for i in range(c)}
                    results[n] = (pid, seen)
        except BlockingIOError:
            pass
    s.sendto(R.HDR.pack(R.MAGIC, R.LEAVE, 0, 0), dst)

async def main():
    port = 27999
    loop = asyncio.get_running_loop()
    await loop.create_datagram_endpoint(lambda: R.Relay(30), local_addr=("127.0.0.1", port))
    results = {}
    await asyncio.gather(*(client(port, n, results) for n in range(5)))
    ok = True
    for n in range(5):
        pid, seen = results[n]
        ids = {i for i, _ in seen}
        good = len(ids) == 4 and pid not in ids and all(i < 8 for i in ids)
        ok &= good
        print(f"client {n}: id={pid} sees {sorted(ids)} {'OK' if good else 'FAIL'}")
    print("PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)

asyncio.run(main())
