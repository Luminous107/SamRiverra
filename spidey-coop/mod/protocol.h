// Wire protocol shared by the mod DLL and the relay server (little-endian, packed).
#pragma once
#include <cstdint>

namespace coop {

constexpr uint16_t kMagic = 0x5350;      // "SP"
constexpr int      kMaxPlayers = 8;

enum PacketType : uint8_t {
    kJoin  = 1,   // client -> server: request a slot
    kWelcome = 2, // server -> client: your player id
    kState = 3,   // client -> server: my transform. server -> client: world snapshot
    kLeave = 4,
};

#pragma pack(push, 1)
struct PlayerState {
    uint8_t  id;
    float    pos[3];     // world position
    float    rot[4];     // quaternion x,y,z,w
    float    vel[3];     // velocity (for smoothing / extrapolation)
    uint32_t anim;       // animation/state hint (swinging, running, ...)
};

struct Header {
    uint16_t magic;
    uint8_t  type;
    uint8_t  count;      // number of PlayerState entries that follow (0 or 1 from clients)
    uint32_t seq;
};
#pragma pack(pop)

static_assert(sizeof(Header) == 8, "header size");
static_assert(sizeof(PlayerState) == 45, "state size");

} // namespace coop
