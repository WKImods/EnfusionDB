# Rendering Pipeline — Models → Materials → Textures (deep-dive)

> How a thing looks: a compiled **model** (`.xob`) is drawn with **materials** (`.emat`, a shader +
> parameters) that reference channel-packed **textures** (`.edds`); physical **surfaces** (`.gamemat`)
> add friction/sound. This is the visual bulk of the game — and the most sensitive to the
> **no-redistribution** rule (textures/models are heavy BI assets; local reference only).

**Importance:** Very Important · **Modding complexity:** Advanced · **Status:** ✅ complete
**Scale in 1.9.0.42:** `.xob` **15,903** models · `.emat` **10,402** materials · `.edds` **29,137** textures.
**Verified from:** extracted `m260.emat`, class hierarchy; BIKI *Textures* / *FBX Import*.

---

## 1. Models (`.xob`, 15,903)

Compiled geometry (from FBX via the **Enfusion Blender Tool** / import; orientation **+Y** Blender/3ds,
**+Z** Maya). A model carries:
- **LODs** (`_LODx`) — detail levels by distance.
- **FireGeo** — hit-detection geometry (projectile collisions + inventory actions).
- **Colliders** — `UBX_`(box) `UCX_`(convex) `USP_`(sphere) `UCL_`(cylinder) `UCS_`/`UTM_`; `OCC_` occluders.
- **Skeleton + memory points** (bones/PivotIDs, e.g. `v_wheel_L01`, `barrel_muzzle`, `eye`) — see the
  weapon/vehicle/character docs.
- Referenced by a `MeshObject` component on the prefab (`Object "{GUID}….xob"`).

## 2. Materials (`.emat`, 10,402)

An `.emat`'s **root class is the shader**; parameters + texture references follow. Common shaders:
`MatPBRMulti` (multi-layer, 4,244 materials in `Assets/`), `MatPBRBasic` (3,447), `MatPBRDecal` (640),
`MatPBRTreeCrown` (468), `MatPBRSkinProfile` (213), `MatPBR2Layers` (193).

**Real example (`m260.emat`, `MatPBRMulti`):**
- Base maps (channel-packed): `GlobalMCRMap`, `MaskMap`, `VFXMap`, **`GlobalNMOMap`** (each an `.edds`).
- **Layered weathering** blended by masks, each with its own maps and UV tiling:
  - Mud layer: `MudOpacity 0.958`, `MudColor`, `MudBCRMap`, `MudNMOMap`, `MudMaskMap`, `MudUVTransform {TilingU 6 TilingV 6}`.
  - Dirt layer: `DirtOpacity 0.107`, `DirtColor`, `DirtBCRMap`, `DirtUVTransform {TilingU 8 TilingV 8}`.
- `UVSrcGlobNormal "UV set 2"` (secondary UV for detail), `AOTexcoordsFromBCR 1`.

**Runtime parameter overrides:** `MaterialParamsComponent`, `ParametricMaterialInstanceComponent`,
`HierarchicalParametricMaterialInstanceComponent` — change material params live (faction camo, damage
state, emissive) without new files.

## 3. Textures (`.edds`, 29,137)

**Channel-packed PBR** — instead of one map per property, properties are packed into RGBA channels of a
few maps (saves memory):
- **BCR** = BaseColor + Roughness.
- **NMO** = Normal + Metalness + Occlusion.
- **MCR / MASK / VFX** — additional packed masks (metal/cavity/roughness, blend masks, effect maks).
- Compression **BC1–BC7** (+ uncompressed BGRA); mip chain; some masks need only the **R channel** (BIKI
  *Textures*). `_SharedData` holds tiling/detail textures reused across assets.

## 4. Surfaces (`.gamemat`)

`GameMaterial <- GameLibMaterial <- SurfaceProperties` — the **physical** surface (friction, footstep and
impact sounds, decals, penetration) linked from a visual material. Terrain surfaces live in
`Terrains/Common/Surfaces` (see [09_Terrain](../09_Terrain/README.md)); surfaces tie rendering to
[audio](../21_Audio/AudioSystem.md) and [effects](../22_Effects/EffectsParticles.md).

## 5. Assignment & workflow

1. Import the FBX → `.xob` (LODs, FireGeo, colliders, skeleton, memory points).
2. Create/assign `.emat` materials on the `MeshObject` (or per-material-slot).
3. Author/pack `.edds` textures (BCR/NMO/…); reference them in the material.
4. Assign a `.gamemat` surface for physical behavior.
5. Use parametric material components for runtime variants (faction, damage).

## 6. Compliance note (important here)

Models and textures are **large, protected BI assets**. This DB stores only **metadata + references +
our explanations** — never the `.xob`/`.edds`/`.emat` content itself, and never redistributes them (see
[00_META/LEGAL](../../00_META/LEGAL/BI_TERMS.md)). Build new visuals from your **own** art.

## 7. Relationships & sources

- **Cross-refs:** [10_Materials](README.md), [11_Textures](../11_Textures/README.md),
  [12_Models](../12_Models/README.md), [09_Terrain](../09_Terrain/README.md) (surfaces),
  [21_Audio](../21_Audio/AudioSystem.md) / [22_Effects](../22_Effects/EffectsParticles.md) (surface FX),
  [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** extracted `m260.emat`, class hierarchy (local reference); BIKI *Textures*, *FBX Import*,
  *Asset Preparation*; public Script API material classes.
