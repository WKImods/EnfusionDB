# 09 — Terrain

> The ground itself: heightmap + surface materials + streamed tiles, plus sky/atmosphere and the
> clutter/vegetation that dresses it. Terrain data is the single largest slice of vanilla by file
> count (~98k `.ntile/.ttile` tiles).

> **Deep-dive subpage:** [Terrain System](TerrainSystem.md) ✅ — `GenericTerrainEntity`; streamed tiles
> (`.ntile` **93,337** = most numerous file in game, `.ttile` 5,282); surfaces (`.gamemat`) via masks;
> roads/rivers via `SCR_LineTerrainShaperGeneratorEntity` + `RoadNetworkBridgeComponent`; procedural
> forests; World Editor terrain tools + snap-to-terrain.

**Importance:** Important · **Modding complexity:** Intermediate→Advanced · **Learning difficulty:** Medium-High
**Performance impact:** high (streaming, draw distance) · **Depends on:** [10 Materials](../10_Materials/),
[08 World Editor](../08_WorldEditor/) · **Vanilla:** `Terrains/` + per-world tiles under `worlds/`.

---

## What it is
A terrain is a large heightfield textured with **surface materials**, streamed as **tiles**, and
populated with clutter/vegetation. It is the base layer a [world](../08_WorldEditor/) is built on.

## Why it exists
- Represent kilometre-scale maps efficiently by **tiling & streaming** (load only nearby tiles).
- Blend many surfaces (grass, dirt, rock, road) across the map via a splat/mask system.
- Decouple heightmap, surfaces and props so each can be authored and streamed independently.

## How it works

### Tiles (the bulk of the data)
- **`.ntile`** (~93k) — terrain normal/detail tiles; **`.ttile`** (~5k) — terrain surface/height
  tiles. They live per-world under `worlds/<Map>/...` and are streamed by distance. These are
  machine-generated from the source heightmap/masks — catalogued, not hand-authored.

### Surfaces & materials
Terrain surfaces are **materials** ([10 Materials](../10_Materials/)) with a **`.gamemat`**
surface-properties resource that defines the *physical* surface (footstep sounds, bullet impacts,
friction). Painting a surface = assigning these across the heightmap via masks.

### Sky, atmosphere, ocean
`Terrains/Common/Sky/` holds atmosphere and cloud materials/textures
(`Atmosphere.emat`, `Clouds_Volumetric.emat`, cloud `.edds`), plus ocean/water setup — the
environmental shell around the terrain.

### Clutter & vegetation
Small ground cover (grass, small rocks) is placed procedurally via **`Configs/Clutter/`** (193
configs) rather than as individual entities; larger vegetation (`Prefabs/Vegetation/`, 626) is
placed as prefab instances, often through [WEGenerators](../08_WorldEditor/).

### Roads & generators
Roads/paths are spline generators ([08 World Editor](../08_WorldEditor/) → `WEGenerators`) that
lay road meshes and blend the surface underneath.

## Typical modding workflow
1. In Workbench's **Terrain Tool**, import a heightmap (or edit one), set world size/resolution.
2. Define surface materials + masks; paint surfaces; the engine bakes the streamed tiles.
3. Add clutter configs and vegetation; lay roads via generators.
4. Place the terrain in a world ([08](../08_WorldEditor/)).

## Engine limitations / notes
- Tiles are **generated output** — you don't edit `.ntile/.ttile` by hand; regenerate from source.
- Streaming budget and draw distance dominate terrain performance; dense clutter/vegetation is costly.
- Surface physics comes from the `.gamemat`, not the visual `.emat` — both must be set for correct
  footsteps/impacts.
- Large custom terrains are heavy to bake and ship (see the tile counts).

## Can it be safely modified? / Inheritance preferred?
Author your **own** terrain; reuse vanilla surface materials/gamemats and clutter configs by reference.

## Real vanilla example
`Terrains/Common/Sky/Clouds/Clouds_Volumetric.emat` + its `Data/*.edds` — the volumetric cloud
setup shared across maps; the Arland/Eden worlds combine such a sky with their per-world height
tiles and painted surfaces.

---
_Sources: `Terrains/` tree; per-world `.ntile/.ttile`; `Configs/Clutter`; `02_INDEX\file_index.db` (1.9.0.42)._
