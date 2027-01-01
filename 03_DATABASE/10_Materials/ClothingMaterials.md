# Clothing Materials: practice page

> What a material needs so worn clothing looks right at every distance, and why colour variants on one
> shared model sometimes show up in the wrong colour.

**Importance:** Important · **Modding complexity:** Intermediate · **Checked with:** game 1.9.0.42 unless a tag says otherwise

> **Evidence tags:** `[game]` seen in a play test, `[measured]` measured on files or screenshots,
> `[vanilla]` read from the extracted vanilla files. The number is the game version.

---

## 1. Far hiding (since 1.8)

Grass is not drawn far away, so a prone soldier used to stand out on a bare surface. Since 1.8 the
engine hides distant characters in the vegetation map. It is a flag on the **material**, not a component:

```
MatPBRBasic {
 EnableFarHiding 1
}
```

- Vanilla sets it in 14 base materials in `Assets/_BaseMaterials/` (`Characters_*`, `Equipment_*`,
  `Weapons_*`) and lets everything else inherit. Of 455 materials under `Assets/Characters/`, 445 inherit
  directly from a base material and 7 through another material. The other 3 are subsurface profiles.
  `[vanilla 1.9.0.42]`
- Writing the flag straight into your own material is enough, no parent needed. `[game 1.8]`
- There is no `Characters_MatPBRCamo` base `[vanilla 1.9.0.42]`, but `MatPBRCamo` with the flag works on
  skinned clothing too. `[game 1.8]`
- Clothing made before 1.8 does not have the flag. Check **every** material of the item, also straps and buckles.

Inheriting is the vanilla way `[vanilla 1.9.0.42]` and would also pick up later changes to the base. With an own
material this was **not tested** here:

```
MatPBRBasic : "{5CDDE2709BA9A5EE}Assets/_BaseMaterials/Characters_MatPBRBasic.emat" {
 BCRMap "{...}MyMod/Assets/Jacket_BCR.edds"
}
```

`FarHide` (0 to 1) in the `Assets/Clutter/Procedural/cp_*.emat` grass materials is the counterpart on the
grass side, a different parameter. `[vanilla 1.9.0.42]`

## 2. Material overrides go by position

`WornMaterialsOverride` and `ItemMaterialsOverride` on `BaseLoadoutClothComponent` are plain lists. Entry N
replaces material slot N of the model.

- The slot order is the submesh order of LOD0 in the **compiled** `.xob`. The order of the
  `MaterialAssignClass` blocks in the `.xob.meta` text can be a different one. `[measured 1.9.0.42]`
- The order can change when the model is built again. `[measured 1.9.0.42]`
- Read the real order from the numbered material list in the Workbench inspector of the prefab, or assign
  single-colour test materials and look at the result.

Vanilla uses overrides widely (111 prefabs for worn, 84 for item models `[vanilla 1.9.0.42]`).

## 3. Mixed-up colours on a shared model

With many colour variants on **one** model through overrides, the game sometimes drew an item in the
colour of another variant, for every wearer at once.

| Setup | Wrong colour |
|---|---|
| shared model, many variants loaded together | 7 of 51 pictures |
| shared model, only the colour changed | 1 of 34 pictures |
| one `.xob` per colour, material set in its `.xob.meta`, no overrides | 0 of 34 pictures |

`[measured 1.9.0.42]`

If colours must be reliable, build one `.xob` per colour. It costs size: a packed addon holds every `.xob`
in full, compression does not help. `[measured 1.9.0.42]` Starting the ground model at LOD1 saves some of it.

## 4. AlphaTest decides how dense leaves look far away

Smaller mip levels average opaque and transparent pixels into grey. `AlphaTest` decides which of them survive:

| `AlphaTest` | At distance |
|---|---|
| about 0.22 | stays dense |
| about 0.5 | thins out moderately |
| about 1.2 | falls apart, visible from about 50 m |

`[game, seen before 1.9]`

If one variant of a family dissolves earlier than the others, compare the `AlphaTest` values first.

`Color` on `MatPBRBasic` multiplies the texture, and values above 1 are valid. `[game, seen before 1.9]`

## 5. Dark fringe around leaves, nets and fur

The soft edge pixels of a cutout texture are often already blended with a black background, and mip levels
mix in even more black. Edges measured 55 to 99 % darker than the leaf itself. `[measured on textures]`

1. Take the colour of the fully opaque pixels and extend it outwards under the transparent area.
2. Count a pixel as opaque from mask value **250**. Values from 11 to 240 are already darkened, so 200 drags dark colour outwards.
3. Leave the mask alone. The outline stays the same, only the colour below it changes.
4. Read the mask from the **R channel**. Some masks have data only there.
5. If several materials use one texture with different masks, use the union of those masks.
6. Judge the whole transparent area, not a few pixels next to the edge.

Result: 0 to 20 % deviation instead of 55 to 99 %. `[measured on textures]` Check normal maps one by one.
With two very different masks one of them got worse.

## 6. Cloth that looks like metal

Check the blue channel (metalness) of the NMO texture before touching the colour. `[game 1.9.0.42]`

---

**Related:** [Rendering Pipeline](RenderingPipeline.md) ·
[Clothing Models and LODs](../12_Models/ClothingModelsAndLODs.md) ·
[Clothing Slots](../16_Characters/ClothingSlots.md)

_Sources: own play tests and measurements; vanilla 1.9.0.42 `Assets/_BaseMaterials/`, `Assets/Characters/`, `Assets/Clutter/Procedural/`._
