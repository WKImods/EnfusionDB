# Terrain System — deep-dive

> The world's ground: a `GenericTerrainEntity` backed by **streamed tiles** (`.ntile` height/normal,
> `.ttile` texture), painted with **surface materials** (`.gamemat`), shaped by **line generators**
> (roads/rivers), and populated by **procedural forests** — authored in the World Editor Terrain tools.

**Importance:** Important · **Modding complexity:** Expert · **Status:** ✅ complete
**Scale in 1.9.0.42:** `.ntile` **93,337** (the single most numerous file type in the game) · `.ttile`
**5,282** · `.gamemat` **192** surfaces · `.ent` **103** worlds. **Verified from:** class hierarchy, file
index; BIKI *Terrain Tutorial* / *Terrain Creation Tool*.

---

## 1. Architecture

```
World (.ent, 103)
   └─ GenericTerrainEntity (<- GenericEntity)
        ├─ heightfield  ←  .ntile tiles (93,337: height + normal, streamed by distance)
        ├─ surface layers ← .ttile texture tiles (5,282) + .gamemat surfaces (192, painted by masks)
        ├─ roads         ←  RoadNetworkBridgeComponent + SCR_LineTerrainShaperGeneratorEntity
        ├─ forests       ←  ForestGeneratorTopLevel / TreeShort / TreeTall (procedural)
        └─ water / ocean
```

## 2. Terrain entity & config

`GenericTerrainEntity <- GenericEntity` is the terrain in the world; `SCR_TerrainDef` /
`SCR_TerrainDefConfig` define it; `SCR_CacheTerrainConfig` handles caching. `GenericWorldEntity` is the
world root. `ContactSurface` links terrain to physics contact.

## 3. Tiles & streaming

Terrain is **tiled and streamed** for large, high-detail maps:
- **`.ntile` (93,337)** — height + normal tiles (the heightfield). The huge count reflects fine tiling
  across large worlds streamed in/out by camera distance.
- **`.ttile` (5,282)** — texture/layer tiles (the painted surface layers).

## 4. Surface materials (`.gamemat`)

Surfaces (grass, pebbles, sand, sea bed, …) live in `Terrains/Common/Surfaces` and are
`GameMaterial <- SurfaceProperties` (see [Rendering Pipeline](../10_Materials/RenderingPipeline.md)).
Painted onto the terrain via **layer/mask maps**; each surface drives footstep/impact **sound**
([Audio](../21_Audio/AudioSystem.md)), decals, and vehicle friction. R-channel-only masks suffice for the
multi-layer terrain shaders (BIKI *Textures*).

## 5. Roads & terrain shaping

- `RoadNetworkBridgeComponent` (40×) — connects the road network across the terrain/bridges.
- **`SCR_LineTerrainShaperGeneratorEntity` (`<- SCR_LineGeneratorBaseEntity`)** — spline/line generators
  that **shape the terrain** along a path (carve road cuts, riverbeds, embankments). This is how roads
  and rivers deform the heightfield procedurally.

## 6. Procedural forests

`ForestGeneratorTopLevel` + `ForestGeneratorTreeShort` / `ForestGeneratorTreeTall` place trees
procedurally over an area, so forests aren't hand-placed prop-by-prop.

## 7. Editor workflow (World Editor Terrain tools)

1. **Import heightmap** (Terrain Creation Tool): height + normal generation → `.ntile`.
2. **Texture / layer maps**: paint surface layers (`.gamemat`) via masks → `.ttile`.
3. **Roads/rivers**: draw with line/terrain-shaper generators.
4. **Forests / objects**: procedural generators + manual placement; **snap-to-terrain** tools
   (`SCR_SnapToTerrainContextAction`, `SCR_OrientToTerrainContextAction`) align placed entities.
5. Save into a world `.ent`.

> Custom-map generation is commonly done externally (QGIS/GDAL heightmaps + masks) then imported.

## 8. Relationships & sources

- **Cross-refs:** [09_Terrain](README.md), [08_WorldEditor](../08_WorldEditor/README.md),
  [10_Materials](../10_Materials/RenderingPipeline.md) (surfaces), [21_Audio](../21_Audio/AudioSystem.md)
  (surface sounds), [17_AI](../17_AI/AISystem.md) (navmesh over terrain),
  [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** class hierarchy + pak index (local reference); BIKI *Terrain Tutorial*, *World Editor:
  Terrain Creation Tool*, *World Editor: Terrain Preparation Tutorial*, *Terrain Tutorial* (official).
