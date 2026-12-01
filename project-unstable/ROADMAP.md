# ROADMAP

| Phase | Goal | Exit criteria | Status |
|---|---|---|---|
| 1 Research | Lore DBs from primary sources (Wemmbu YouTube, creators' videos, wikis as secondary) | Coverage report; each claim sourced + classified | **Started** (infrastructure/asset research partly done; lore NOT done) |
| 2 Asset inspection | Get user's Terrain download + Orbital world; check versions/mods | Compat report | Blocked on user files |
| 3 Prototype | Paper 1.21.11 + UnstableTerrain boots; player named/skinned Wemmbu; 1 NPC; save/load across restart | Scripted smoke test passes | Not started |
| 4 World integration | Landmarks, Orbital, coordinates | Walkthrough test | Not started |
| 5 Wemmbu gameplay | Start state, earned progression, equipment | Tests | Not started |
| 6 NPCs + factions | Memory, relationships, tiered sim | Persist-across-restart tests | Not started |
| 7 Canon campaign | Event engine + verified events | Event tests | Not started |
| 8 Alt timelines | Branching + persistent consequences | Tests | Not started |
| 9 Polish | Perf, UI, docs, test report | Acceptance tests (Part 18) | Not started |

**First playable milestone (M1):** `install.sh` downloads Paper 1.21.11 + UnstableTerrain 2.1.7 from Modrinth, starts a local server, you join as "Wemmbu" in the Spokelands/Farlands, one persistent NPC (e.g. Parrot) greets you by name and remembers a choice after a full restart.
