# TECHNICAL_ARCHITECTURE (proposal, not implemented)

## Decision (REVISED 2026-12-01 after reading Wlfiess/unstable-terrain)
The user's terrain ships a Fabric edition AND a Paper edition on 1.21.11 / Java 21. So Fabric is viable. Two options, final choice at prototype:
- **Option A (recommended): Fabric mod** on 1.21.11 + Fabric API, Unstable Terrain Fabric jar (standard edition), singleplayer world type `Unstable`. Wemmbu is the real local player; client-side UI, skins, fog and custom HUD are possible; the Fabric simulator maps become compatible reference/structure sources. Licensing: the Fabric source is MIT but embedded assets are unverified, so use the author's released jar unmodified.
- **Option B: Paper plugin** + vanilla client (+ optional Terrain client mod for fog). Simpler server-side NPCs, weaker UI.
Caveat: Fabric NPCs need own entity code (Citizens is Bukkit-only).

### Original proposal (kept for reference)
**Paper plugin (Java 21, target Minecraft 1.21.11) running as a local single-player server, vanilla client + optional resource pack.**

Why: the only verified Unstable Terrain build is a server-side Paper/Purpur plugin (S1). Fabric client mods and a Paper plugin cannot share one runtime, so the gameplay layer must also be a Paper plugin. 1.21.11 / Java 21 is chosen over 26.x (Java 25) for broader plugin compatibility; this is a judgement, not tested. Re-evaluate if the user's own Terrain build targets another version.

Not compatible: Fabric-only simulator maps (S10-S12) as live content. They are reference/structure-conversion sources only.

## "The player is Wemmbu"
- Local offline-mode server, single player slot. Plugin forces display name "Wemmbu", applies Wemmbu skin (SkinsRestorer-style API or own packet skin), and NPC dialogue addresses the player as Wemmbu. Caveat: the skin shown to the client is server-driven; the player's own client may still show their real skin in first person/F5 unless a resource pack or skin plugin handles it. To test.
- Wemmbu is never an NPC: NPC registry rejects the player's role id.

## Modules (Gradle multi-module, package `unstable.*`)
core, identity, progression, world (Terrain integration/config, landmark loader), npc, memory, relationships, factions, events, timeline (canon/alt/save slots), equipment, building, persistence, ui, config.

- **NPCs:** prefer own lightweight entity-backed NPCs (Villager/Mannequin-style or packet NPCs) over a hard dependency on Citizens (license/compat unverified, S13). Decide at prototype.
- **Simulation:** tiered. Tier 0 important NPCs within ~64 blocks: full goal-based AI (GOAP-lite, utility scores). Tier 1 loaded but far: scheduled activity ticks every N seconds. Tier 2 unloaded: abstract state updates on a world-clock step (per in-game day).
- **Persistence:** SQLite (xerial) per save slot: player, NPC state/memory, relationships, faction state, event log, timeline flags. Slots: canon / alt-N / sandbox / free-roam / replay; each slot = its own world folder + DB.
- **Event engine:** data-driven JSON events (prereqs, triggers, actors, location, choices, outcomes, flags) loaded from `data/events/`. Canon events cite lore IDs from the database.
- **AI:** none required; deterministic only. Optional external LLM dialogue is out of scope until the core works, and would be strictly opt-in.
- **Terrain:** unmodified UnstableTerrain jar downloaded by the installer; plugin only configures worlds and spawns/locates structures. Landmarks come from user-supplied assets (if permitted).
- **UI:** server-driven: custom inventory GUIs, boss bars/action bar, maps/books for lore, optional resource pack for icons.

## Build/test plan
Gradle + Paper API; MockBukkit for unit tests; a headless Paper server in CI-style script for smoke tests (start, load Terrain, spawn NPC, save/restart/load). Nothing here has been built yet.
