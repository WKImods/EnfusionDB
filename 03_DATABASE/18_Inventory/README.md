# 18 — Inventory

> How entities hold and move items: storage components on containers/characters, item components on
> the things stored, and a storage manager that arbitrates transfers. Underpins loot, loadouts,
> weapons, magazines and vehicle cargo.

> **Deep-dive subpage:** [Inventory & Storage](InventoryStorage.md) ✅ — item↔storage↔manager↔slot model
> (**storage IS an item** → containers nest), `SCR_ItemAttributeCollection` (Weight/`m_Size SLOT_2x2`/
> `m_SlotType`), storage types (Universal 836×, Equipment 491×, Weapon/Hand/medical/Arsenal/Vehicle),
> slot-type enum, actions.

> **Practice pages:** [Saved Loadouts](SavedLoadouts.md): why the game deletes a whole loadout and where to
> hook in. [Inventory View and Settings](InventoryUIAndSettings.md): refreshing the picture, inspecting
> clothing, saved settings, a tab of your own.

**Importance:** Very Important · **Modding complexity:** Advanced · **Learning difficulty:** Medium-High
**Performance impact:** medium (replication of contents) · **Depends on:** [05 Components](../05_Components/),
[20 Networking](../20_Networking/) · **Used by:** [15 Weapons](../15_Weapons/), [16 Characters](../16_Characters/), [14 Vehicles](../14_Vehicles/).

---

## What it is
The inventory system is a set of components: **storages** (what holds items), **items** (what can be
held), and a **manager** that moves items between storages with rules (size, slots, weight).

## Why it exists
- One system serves character gear, weapon magazines/attachments, vehicle cargo, deployables and world loot.
- Data-driven capacity/slots so containers and items are configured, not coded.

## How it works — the components (this DB, by usage)
Number: prefabs in 1.9.0.42 that name the component themselves.
- **`SCR_UniversalInventoryStorageComponent`** (279) — general container storage (crates, vehicle cargo, backpacks).
- **`SCR_InventoryStorageManagerComponent`** (233) — the manager on a character/actor that executes
  transfers across storages and enforces rules.
- **`InventoryItemComponent`** (208) — marks an entity as a storable item (size, weight, stack).
- **`InventoryMagazineComponent`** (77) — a magazine item (ammo type, count) for weapons.
- **`SCR_EquipmentStorageComponent`** (100) / **`SCR_CharacterInventoryStorageComponent`** (57) —
  worn equipment & character body storage; **`SCR_HeadgearInventoryItemComponent`** (74) — headgear items.
- **`SCR_WeaponAttachmentsStorageComponent`** (96) — a weapon's attachment slots as a storage.

### Storages, slots & items
A **storage** exposes space (grid/volume or **slots** with type filters). An **item** declares its
size/weight and which slots it fits. **Weapons** use attachment storages (optics/muzzle/underbarrel
slots); **characters** combine equipment + body + backpack storages; **vehicles** expose cargo storages.

### Manager & transfers
`SCR_InventoryStorageManagerComponent` validates and performs moves (pick up, equip, load magazine,
drop), raising events other systems react to. The inventory **UI** ([19 UI](../19_UI/)) is a large set
of `SCR_Inventory…` widget classes over this model.

### Magazines & reload
`InventoryMagazineComponent` items feed a weapon's `MuzzleComponent`; reload moves a magazine from a
storage into the weapon — the gameplay bridge between inventory and [15 Weapons](../15_Weapons/).

## Typical modding workflow
- **New item:** add `InventoryItemComponent` (size/weight); for a magazine add `InventoryMagazineComponent`
  (ammo type/count); for headgear/wearables the relevant equipment item component.
- **New container:** add `SCR_UniversalInventoryStorageComponent` with the desired slots/capacity.
- Ensure the actor has an `SCR_InventoryStorageManagerComponent`; add to arsenal/loadouts.

## Engine limitations / notes
- Contents are **replicated** — transfers must go through the manager, never mutate storages directly on clients.
- Slot **type filters** must match item slot types or items won't fit.
- Weight/size limits are data — configure them; the UI reflects the model automatically.
- Attachment storages on weapons must line up with model slot memory points ([12 Models](../12_Models/)).

## Can it be safely modified? / Inheritance preferred?
Compose with the existing components; extend behaviour via `modded`/new components. Don't fork vanilla
storage internals.

## Real vanilla example
`Rifle_Base.et`'s `SCR_WeaponAttachmentsStorageComponent` (optics/muzzle slots) + a
`Magazine_762x54_…` (`InventoryMagazineComponent`) loaded via the character's
`SCR_InventoryStorageManagerComponent` — inventory tying weapon, ammo and character together.

---
_Sources: `02_INDEX\catalog.db` (inventory component usage); `Rifle_Base.et` attachment storage; character stack ([16 Characters](../16_Characters/))._
