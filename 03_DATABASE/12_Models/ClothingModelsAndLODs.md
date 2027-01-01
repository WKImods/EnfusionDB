# Clothing Models and LODs: practice page

> A piece of clothing has up to three models: worn, on the ground, and a tighter worn one. They follow
> different rules for LODs and colliders.

**Importance:** Important · **Modding complexity:** Advanced · **Checked with:** game 1.9.0.42 unless a tag says otherwise

> **Evidence tags:** `[game]` seen in a play test, `[measured]` measured on files or screenshots,
> `[vanilla]` read from the extracted vanilla files. The number is the game version.

---

## 1. Which model is used when

| Property | Where | Shown |
|---|---|---|
| `WornModel` | `BaseLoadoutClothComponent` | on the body |
| `DeflatedModel` | `BaseLoadoutClothComponent` | on the body when something from `AreaTypeWhenModelChange` is worn above it |
| `ItemModel` | `BaseLoadoutClothComponent` | on the ground |
| `Object` | `MeshObject` | the prefab itself: ground and preview |

Vanilla example for all of them: `Suit_KLMK_base.et`, which switches to its deflated model under vests and
backpacks. `[vanilla 1.9.0.42]`

## 2. LOD factors do nothing for worn clothing

`MeshObject > LODFactors` only changes the item, ground and preview model. `WornModel` has no such setting.
Values from 0.25 to 200 made no difference on the body. `[game, tested before 1.9]`

What works instead: change the LOD meshes themselves.

- Name meshes with `_LOD0`, `_LOD1` and so on.
- Switching follows the **size on screen**, not metres. Through binoculars or a scope the detailed model stays longer.
- If clothing gets holes at distance, a part was reduced too far. Put more of it back into the higher LODs.
- Distances seen in the Workbench do not match the game. Judge LODs in the running game.

`[game, seen before 1.9]`

## 3. Loose skinned vertices can crash the game

Deleting only the **faces** of a skinned LOD leaves vertices with weights and no face. The model compiles
without an error, and the game crashed when the item was put on. Delete the vertices too. `[game, seen before 1.9]`

## 4. The ground model needs a collider

Wearable bases such as `Uniform_Base.et` carry a `RigidBody` with `ModelGeometry 1`, which takes the shape
from the model. `[vanilla 1.9.0.42]` Without a collider in the ground model the log shows
`RigidBodyComponent ... without geometry` and the item floats. A simple `UCX_` hull with a fabric game
material fixes it. `[game 1.9.0.42]`

## 5. Trousers and the body below

The vanilla trousers slot hides `Leg_L`, `Leg_R`, `Groin`, `Calf_L` and `Calf_R`. `[vanilla 1.9.0.42]`
What stays is the torso, which ends at a height of about 1.009 m in front and 1.035 m at the back.
`[measured 1.9.0.42]`

Trousers that end lower leave a gap you can see through when no jacket is worn. Let the waistband overlap
by at least 15 mm. `[game 1.9.0.42]`

## 6. Quirks of vanilla gear

- **Helmets are several meshes.** The goggles on the PASGT, the net on the SSh-68 and the cover on the M1
  are separate submeshes with their own material. A fit check that reads only the first one misses half
  the helmet. `[measured 1.9.0.42]`
- **`CombatBoots_US_01` has no toe bone from LOD2 on.** When a soldier kneels far away, the toe stays stiff
  and can poke through clothing worn over the boot. That is vanilla, not your weights. `[measured 1.9.0.42]`
- Clothing worn over vanilla boots or gloves bends correctly if it takes over the vanilla weights. `[game 1.9.0.42]`

---

**Related:** [Clothing Materials](../10_Materials/ClothingMaterials.md) ·
[Clothing Slots](../16_Characters/ClothingSlots.md) · [Bone and Memory Points](BoneMemorySystem.md)

_Sources: own play tests and measurements; vanilla 1.9.0.42 `Character_Base.et`, `Uniform_Base.et`, `Suit_KLMK_base.et`._
