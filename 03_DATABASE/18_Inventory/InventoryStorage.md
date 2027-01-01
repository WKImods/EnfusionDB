# Inventory & Storage System — deep-dive

> The connective backbone of the game: **items** (anything carriable) live in **storages** (grid
> volumes / slots), moved by a **storage manager**, attached at **slots**. Characters, vehicles,
> weapons, arsenals and containers all reuse it — `SCR_UniversalInventoryStorageComponent` is
> part of **836 prefabs**.

**Importance:** Critical · **Modding complexity:** Advanced · **Status:** ✅ complete
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `SCR_UniversalInventoryStorageComponent` **836**,
`SlotManagerComponent` **549**, `SCR_EquipmentStorageComponent` **491**, `InventoryItemComponent` **403**,
`EquipedWeaponStorageComponent` **381**, `SCR_InventoryStorageManagerComponent` **379**.
**Verified from:** extracted `Backpack_Base.et`, `Magazine_Base.et`, class hierarchy.

---

## 1. The core idea: item ↔ storage ↔ manager ↔ slot

- **Item** — an entity with `InventoryItemComponent (<- GameComponent)` + an
  **`SCR_ItemAttributeCollection`** (name, weight, size, slot type). Anything you can pick up.
- **Storage** — a `*StorageComponent`. Crucially, `BaseInventoryStorageComponent <- InventoryItemComponent`
  → **a storage IS itself an item**, so containers nest and are carriable (a backpack is an item you wear
  *and* a storage that holds items).
- **Manager** — `SCR_InventoryStorageManagerComponent (379×)` orchestrates moves/transfers between
  storages (validation, weight, space). Variants: vehicle / arsenal (below).
- **Slot** — `InventoryStorageSlot <- EntitySlotInfo`, placed at a `PivotID` (e.g. a character's
  `RightShoulderBlade`, `Spine5`; see [CharacterCore](../16_Characters/CharacterCore.md)).
  `SlotManagerComponent (549×)` manages slots.

## 2. Item attributes (real, from `Backpack_Base.et`)

`SCR_ItemAttributeCollection`:
- `ItemDisplayName UIInfo { Name "#AR-Backpack_Name" }` — localized display name.
- `ItemPhysAttributes { Weight 1.5 }` — physical **weight** (kg).
- `m_Size SLOT_2x2` — **grid footprint** (occupies a 2×2 grid area).
- `m_SlotType SLOT_BACKPACK` — which equipment slot the item fits.
- `CustomAttributes { PreviewRenderAttributes { CameraPreset Back; CameraDistanceToItem 4; FOV 10 } }` —
  how the item renders in the inventory preview.

**Slot types (enum, real values):** `SLOT_ANY`, `SLOT_BACKPACK`, `SLOT_GADGETS_STORAGE`,
`SLOT_LOADOUT_STORAGE`, `SLOT_WEAPONS_STORAGE` (and weapon/grenade slot types on characters).

## 3. Storage types (verified usage)

| Storage component | Used by | Purpose |
|---|---|---|
| `SCR_UniversalInventoryStorageComponent` | 836 | general grid container (backpacks, boxes, vehicle bays) |
| `SCR_EquipmentStorageComponent` | 491 | worn-equipment slots |
| `EquipedWeaponStorageComponent` | 381 | equipped/worn weapons |
| `SCR_HandSlotStorageComponent` | 352 | in-hand item |
| `SCR_IdentityItemStorageComponent` | 352 | ID/dog-tag slot |
| `SCR_SalineStorageComponent` / `SCR_TourniquetStorageComponent` | 375 each | medical item slots on characters |
| `SCR_WeaponAttachmentsStorageComponent` | 171 | weapon attachment slots |
| `ClothNodeStorageComponent` | 28 | clothing nodes |
| `SCR_CharacterInventoryStorageComponent` | 375 | a character's loadout storage |
| `SCR_VehicleInventoryStorageManagerComponent` | 240 | vehicle inventory |
| `SCR_ArsenalInventoryStorageManagerComponent` | 193 | arsenal (spawn/select gear) |
| `SCR_FilteredInventoryStorageComponent` | 5 | filtered (accepts only certain items) |

## 4. Container config (real, backpack)

`SCR_UniversalInventoryStorageComponent { Priority 8; m_fMaxWeight 20; Attributes {...Weight 1.5,
m_Size SLOT_2x2, m_SlotType SLOT_BACKPACK...} }` — the backpack weighs 1.5 kg, occupies a 2×2 slot, fits
the backpack slot, and can hold up to 20 kg. It is also worn via `BaseLoadoutClothComponent`
(`LoadoutBackpackArea`) and opened via `SCR_OpenStorageAction` (sound `SOUND_CONTAINER_CLOSE`).

## 5. Actions & interactions

`SCR_OpenStorageAction` (420×), `SCR_OpenVehicleStorageAction` (279×),
`SCR_AttachItemFromInventoryAction` (180×), `SCR_OpenTurretStorageAction`,
`SCR_ResupplyTurretBeltSupportStationAction`. These surface as radial/user actions.

## 6. How other systems plug in

- **Character** ([CharacterCore](../16_Characters/CharacterCore.md)): loadout storages + weapon/grenade
  slots on skeleton bones; medical (saline/tourniquet), identity, hand.
- **Weapons** ([WeaponCore](../15_Weapons/WeaponCore.md)): magazines and attachments are items in
  weapon storages; `SLOT_WEAPONS_STORAGE`.
- **Vehicles / turrets:** vehicle inventory + turret ammo storages.
- **Arsenal:** `SCR_ArsenalInventoryStorageManagerComponent` for gear selection.

## 7. Not to confuse: composition slots

`SCR_SlotCompositionComponent` (1,500×) is the **most-referenced slot component overall**, but it is the
**world-composition placement** system (slotted prefab compositions in the editor), **not** inventory.
Different "slot" concept — kept separate here to avoid mislabeling.

## 8. Typical modding workflow

- **New item:** inherit an item base, add `InventoryItemComponent` + `SCR_ItemAttributeCollection`
  (weight, `m_Size`, `m_SlotType`, display name, preview).
- **New container:** add `SCR_UniversalInventoryStorageComponent` (`m_fMaxWeight`, grid), `SCR_OpenStorageAction`,
  and (if worn) `BaseLoadoutClothComponent`.
- Grid size + slot type decide where it fits and how much space it costs.

## 9. Relationships & sources

- **Cross-refs:** [18_Inventory](README.md), [16_Characters](../16_Characters/CharacterCore.md),
  [15_Weapons](../15_Weapons/WeaponCore.md), [14_Vehicles](../14_Vehicles/README.md),
  [23_GameplayFramework](../23_GameplayFramework/README.md) (arsenal), [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** extracted `Backpack_Base.et`, `Magazine_Base.et` (local reference); public Script API
  `InventoryItemComponent`/`SCR_UniversalInventoryStorageComponent`/`InventoryStorageManagerComponent`.
