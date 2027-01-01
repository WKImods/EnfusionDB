# 11 — Textures

> The image data materials sample: `.edds` files holding compressed, mipmapped textures, with
> Enfusion's channel-packing conventions (BCR, NMO…). Vanilla 1.9.0.42 ships 29,137 textures.

> **See also:** [Rendering Pipeline deep-dive](../10_Materials/RenderingPipeline.md) — the full
> Models→Materials→Textures→Surfaces flow with channel-packing (BCR/NMO/MCR/MASK/VFX) and BC1–BC7.

**Importance:** Important · **Modding complexity:** Intermediate · **Learning difficulty:** Medium
**Performance impact:** high (VRAM, bandwidth) · **Depends on:** — · **Used by:** [10 Materials](../10_Materials/).

---

## What it is
A **texture** (`.edds`) is a GPU-ready image: block-compressed pixel data plus a **mipmap chain**
(progressively smaller versions for distance). Materials ([10](../10_Materials/)) reference textures
in their map slots.

## Why it exists
- **GPU efficiency:** block compression (BCn) and mipmaps cut VRAM and bandwidth massively vs raw images.
- **Channel packing:** Enfusion packs several logical maps into one texture's RGBA to reduce texture
  count and memory — fewer samples per shader.

## How it works

### `.edds`
The compiled texture format of Enfusion. The Workbench makes it from your image on import and lets you choose the compression. Common
choices are **BC1** (opaque), **BC3** (with alpha), **BC4/BC5** (1/2-channel data like normals) and **BC7** (high-quality color).
To look at a vanilla texture, open it in the Workbench.

### Channel-packing conventions (critical to get right)
Vanilla names encode what's packed where:
- **BCR** = **B**ase **C**olor (RGB) + **R**oughness (A).
- **NMO** = **N**ormal (RG) + **M**etalness + **O**cclusion (B/A) — normals reconstructed from 2 channels.
- **Mask / DetailMask** — blend/detail masks; **Opacity** — alpha; emissive/AO variants exist.
So roughness lives in a BCR's alpha, metalness in an NMO channel — not as separate greyscale maps.
The DB's top dependency hubs are exactly these shared packed maps in `Assets/_SharedData/`
(one `ST_Metal_Rust_…_NMO.edds` referenced by 943 materials).

### Shared tiling library (`Assets/_SharedData/`)
Common surfaces (metal, wood, dirt, rust, paint) ship as tiling BCR/NMO/mask sets reused across
thousands of materials — the reason a few textures dominate the reference graph. Reuse these
instead of shipping new full-res maps.

### Mipmaps & streaming
The mip chain lets the engine stream/select resolution by distance; terrain uses its own tiled
variants (`.ntile/.ttile`, [09 Terrain](../09_Terrain/)).

## Where it lives
`Assets/<domain>/.../Data/*.edds` beside models/materials; shared sets in `Assets/_SharedData/`;
UI textures under `UI/Textures` + `UI/Imagesets` ([19 UI](../19_UI/)); sky/cloud maps in `Terrains/Common`.

## Typical modding workflow
1. Author maps (base color, normal, roughness, metalness…) in your DCC/Substance.
2. **Pack to Enfusion conventions** (BCR/NMO) and import — the toolchain compresses to BCn + builds mips.
3. Assign the resulting `.edds` to the correct material map slots ([10 Materials](../10_Materials/)).
4. Reuse `_SharedData` tiling maps where possible.

## Engine limitations / notes
- Respect the **packing** (roughness in BCR.a, metalness/occlusion in NMO) or the material reads
  wrong channels.
- Pick the right **BCn**: BC7 for color, BC5 for normals, BC4 for single-channel — wrong format
  wastes VRAM or loses quality.
- Always ship **mipmaps**; missing mips cause shimmering and bandwidth spikes.
- `.edds` isn't a normal DDS/PNG — view it in the Workbench.

## Can it be safely modified? / Inheritance preferred?
Ship your **own** `.edds`; reference vanilla `_SharedData` tiling maps rather than duplicating them.
Textures carry no logic to inherit — it's asset reuse, not inheritance.

## Real vanilla example
`Assets/Animals/Apis/Data/Apis_BCR.edds` (base color + roughness) + an opacity map, consumed by
`Apis.emat` ([10 Materials](../10_Materials/)) — a minimal model's packed-map set. Contrast with
`_SharedData/Metal/ST_Metal_Rust_Coarse01_1m_NMO.edds`, one shared tiling map feeding 943 materials.

---
_Sources: `Assets/_SharedData`
reference hubs (`02_INDEX\catalog.db.refs`); `Apis.emat` map references._
