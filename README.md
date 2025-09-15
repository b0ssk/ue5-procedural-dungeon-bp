
# UE5 Blueprint Procedural Dungeon (Skeleton)

A tiny **Blueprint-only** UE5 skeleton that generates deterministic **procedural dungeons** from a **Seed** using a **Random Stream**. Includes a **UMG settings widget** and a Python script to scaffold assets.

> ✅ Works on UE **5.4+** (tested on 5.2/5.3 too).  
> ✅ Deterministic with `Seed` (Epic docs on Random Streams)  
> https://dev.epicgames.com/documentation/en-us/unreal-engine/random-streams-in-unreal-engine

---

## Features

- Base grid in **tiles**; each tile scaled to `TileWorldSize` (e.g., 400 uu).
- `RoomCount`, `MinRoomSizeTiles`, `MaxRoomSizeTiles`, `Seed` exposed in UI.
- **Corridor** generation with L-shaped Manhattan paths.
- **Door alignment** on room perimeters; **Instanced Static Meshes** (floors, corridors, walls, doors) for performance.
- **Docs/FunctionNodeMaps.md** shows **Blueprint node flows** for all functions.

---

## Quickstart

1) **Clone**
```bash
git clone https://github.com/b0ssk/ue5-procedural-dungeon-bp
```

2) **Open** `DungeonBP.uproject` with **UE 5.4+**.  
   When prompted, let UE update project files if needed.

3) Ensure plugins are enabled:
   - **Editor Scripting Utilities**
   - **Python Editor Script Plugin**

4) **Run scaffold script** (creates folders, structs, enums, materials, empty BPs & widget):
   - Open **Window → Developer Tools → Output Log**, then run:
     ```
     py "import unreal, sys; sys.path.append('Content/Python'); import CreateDungeonAssets as c; c.run()"
     ```
   - Or use **Window → Developer Tools → Python** and:
     ```py
     import sys; sys.path.append('Content/Python'); import CreateDungeonAssets as c; c.run()
     ```

5) Open **`/Game/Dungeon/Blueprints/BP_DungeonManager`** and **`/Game/Dungeon/Widgets/WBP_DungeonSettings`**.  
   Follow **Docs/FunctionNodeMaps.md** to wire the functions (copy the flows).

6) Open **`/Game/Dungeon/Maps/Demo_Dungeon`** and **Play**.  
   Use the on‑screen UI to tweak **Seed**, **RoomCount**, **Min/Max** and click **Regenerate**.

---

## Folder Layout (after running the script)

```
/Game/Dungeon/
  Types/       (SGridPos, SDoor, SRoom, SEdge, ECardinal)
  Blueprints/  (BP_DungeonManager)
  Widgets/     (WBP_DungeonSettings)
  Materials/   (M_Floor, M_Corridor, M_Wall, M_Door)
  Maps/        (Demo_Dungeon)
```

---

## Determinism

All random calls use **Random Stream** nodes (`Random Int in Range from Stream`, etc.) seeded by the UI, so the same `Seed` reproduces the same dungeon.  
Docs: Random Streams in Unreal Engine.  
- https://dev.epicgames.com/documentation/en-us/unreal-engine/random-streams-in-unreal-engine  
- https://forums.unrealengine.com/t/understanding-random-seed/85576

---

## Credits / License

MIT. Feel free to use and adapt. PRs welcome!
