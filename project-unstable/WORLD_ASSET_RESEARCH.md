# WORLD_ASSET_RESEARCH

## 1. Unstable Terrain: what is actually downloadable (CONFIRMED, source S1, fetched 2026-12-01)
- Modrinth project "UnstableTerrain", author **CrownTV**, plugin for **Paper / Purpur** (also tagged Folia on the project, but the body says Folia is unsupported). Latest version 2.1.7 Beta, published 2026-11-15, ~3.7k downloads.
- Per-version jars (~371 KB) for MC 1.21.6-1.21.11 (Java 21) and 26.1.1 / 26.1.2 / 26.2 (Java 25). Builds are version-specific; no dependencies declared.
- **Server-side only.** Vanilla clients can join. **Fabric, Forge, NeoForge, Spigot not supported.**
- License: **All Rights Reserved**; no source URL. => Use the unmodified jar; do not redistribute or modify. Installer must fetch it from Modrinth at install time.
- Content listed: Amplified, Great Sea, Mist (server-side atmosphere, `/mistconfig`), Smuggler's Pass, Far Lands (many zone styles), Furtherlands, Underworld (below the Nether), Spokelands (10 bands), custom End.
- Only affects newly generated chunks.
- NOT listed in the Modrinth page: Lakerek Temple, Prince Zam Empire, Orbital array, "landmark / no-landmark editions".

## 2. Discrepancy with the user's brief (UNRESOLVED, needs user input)
The brief describes a GitHub repo `Wlfiess/unstable-terrain`, "1.0 release", Fabric **and** Paper editions, landmark edition with Lakerek Temple / Prince Zam Empire / Orbital array. I could not open that repo (403). The only matching public project I found is by a different author and has no Fabric build or landmark edition. These may be different projects, or the repo may be newer/private. **I need from you: the repo's release download (or the jar/zip) and its README.**

## 3. Alternative: UnstableSMP Farlands (S2)
Paper/Spigot/Bukkit/Folia plugin, MC 1.21-1.21.11 and 26.x, All Rights Reserved. Farlands only (zone config via `/uf tp`). Narrower than UnstableTerrain; fallback only.

## 4. Prebuilt world / simulator maps (search snippets only, UNVERIFIED)
- Orbital Defense Simulator (1.21.11, Fabric API + Modify Player Data, per listing).
- Civil War Finale Simulator (1.21.11 Fabric).
- Final Law Battle / Great Sea / Tournament simulators (CarpetPVPMaps).
- An "Experience Simulator" map exists per a snippet (S12 note).
These are event/arena maps, not a full SMP world. I found no complete Unstable SMP world save. None checked for permissions/license. They use Fabric, so they cannot run in the same server as a Paper-only terrain plugin; usable as **reference** or by converting structures (permission needed from authors).

## 5. User's own Orbital world: NOT inspected
Need the world folder (zipped) and any mod/datapack list. Not yet requested beyond this note; see roadmap Phase 2.
