# WORLD_ASSET_RESEARCH

## 1. Unstable Terrain: what is actually downloadable (CONFIRMED, source S1, fetched 2026-12-01)
- Modrinth project "UnstableTerrain", author **CrownTV**, plugin for **Paper / Purpur** (also tagged Folia on the project, but the body says Folia is unsupported). Latest version 2.1.7 Beta, published 2026-11-15, ~3.7k downloads.
- Per-version jars (~371 KB) for MC 1.21.6-1.21.11 (Java 21) and 26.1.1 / 26.1.2 / 26.2 (Java 25). Builds are version-specific; no dependencies declared.
- **Server-side only.** Vanilla clients can join. **Fabric, Forge, NeoForge, Spigot not supported.**
- License: **All Rights Reserved**; no source URL. => Use the unmodified jar; do not redistribute or modify. Installer must fetch it from Modrinth at install time.
- Content listed: Amplified, Great Sea, Mist (server-side atmosphere, `/mistconfig`), Smuggler's Pass, Far Lands (many zone styles), Furtherlands, Underworld (below the Nether), Spokelands (10 bands), custom End.
- Only affects newly generated chunks.
- NOT listed in the Modrinth page: Lakerek Temple, Prince Zam Empire, Orbital array, "landmark / no-landmark editions".

## 2. The user's repo: Wlfiess/unstable-terrain (CONFIRMED, cloned and read 2026-12-01)
This is a DIFFERENT project from section 1 (author BxltRust/Wlfies, not CrownTV). Facts from README.md, ASSETS.md, docs/Paper-verification.md and source tree:
- v1.0 targets Minecraft 1.21.11, Java 21. **Fabric edition** (Loader >=0.18.4, Fabric API >=0.141.4; world type `greatsea:unstable`, set `level-type=greatsea:unstable` on servers) and **Paper edition** (standalone plugin, fresh world only; the matching client mod only adds precise Mist fog). Each has Standard and No-landmark jars.
- Standard adds Lakerek Temple, Prince Zam Empire, Orbital array (100 stations, Stab/Nuke Shots via fishing rod + pearl-pull mechanic; nether portals disabled there; ops use `/farlands orbitals`). 17 Farlands regions, 9 Spokelands regions, Great Sea, Amplified, Mist, Underworld. OP commands: `/farlands list`, `/spokelands list`, `/greatsea list`, `/mist`, `/amplified`, `/underworld`, `/unstableterrain settings`.
- Paper verification doc reports tests on Paper 1.21.11 build 132 (author's claims, not re-run by me). Release SHA-256s: standard 2C09C320...5C5D, no-landmark 2DD901BA...9061.
- Repo contents: source snapshot only (272 files; Fabric mixins + Paper plugin + tests). Fabric part has an MIT LICENSE (source/fabric/LICENSE). Release jars, schematics, voxel assets and `libs/terrain-core.jar` are NOT in the repo. README says closed-source; ASSETS.md says redistribution rights for embedded reference assets were NOT verified. **Paper source cannot be built from the repo alone** (needs omitted terrain-core.jar).
- **Release jars not downloaded:** GitHub API/download access from this sandbox returned 403/400. Need the jar from the user.
- Orbital note: the README describes in-game weapon mechanics; for this project they are only world landmarks. I will not build gameplay or write further operating guidance around them beyond what the author documents publicly.

### Earlier note (superseded)
The Modrinth UnstableTerrain plugin appears to be a separate third-party project. Previously flagged discrepancy:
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
