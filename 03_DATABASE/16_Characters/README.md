# 16 — Characters

> Soldiers and NPCs: a `SCR_ChimeraCharacter` entity wired with loadout (clothing/equipment),
> inventory, a weapon slot, damage and animation — plus the clothing/gear prefabs that dress them.
> Vanilla 1.9.0.42 ships 703 character/equipment prefabs.

> **Deep-dive subpage:** [Character Core](CharacterCore.md) ✅ — entity with 60 components: controller,
> skeleton bones (`lefthandprop`/`snap_weapon`, holster `RightShoulderBlade`/`LeftShoulderBlade`, grenades
> `LeftArmVolume`, storage `Spine5`/`RightArm`, aim `Neck1`/`Head`), weapon/grenade slots, inventory
> (`SCR_UniversalInventoryStorageComponent`), loadout/clothing, damage,
> stamina (real drain values), identity/faction/rank, AI. Verified: `SCR_CharacterControllerComponent` on 375 prefabs.

> **Practice pages:** [Clothing Slots](ClothingSlots.md): vanilla slots, a slot of your own, blocked slots,
> hiding in vehicles. [Attachment Points on Clothing](ClothingAttachmentPoints.md): `ClothNodeStorageComponent`,
> equipping and swapping parts, pockets and points on one garment.

**Importance:** Very Important · **Modding complexity:** Advanced→Expert · **Learning difficulty:** High
**Performance impact:** high (skeleton, inventory, AI, replication) · **Depends on:** [04 Entities](../04_Entities/),
[13 Animation](../13_Animation/), [17 AI](../17_AI/), [18 Inventory](../18_Inventory/).

---

## What it is
A **character** is a `SCR_ChimeraCharacter` (→ `ChimeraCharacter` → `GameEntity`) — a skeletal biped
that can be player- or AI-controlled, wearing a **loadout** of clothing/armor prefabs, carrying
weapons and items in **inventory**, taking damage per bodypart, and driven by the character animation
graph.

## Why it exists
- One character framework serves players and AI, all factions, via composed components + loadout data.
- Clothing/gear are **separate prefabs** slotted onto the body, so appearance and protection are modular.

## How it works — the character component signature (this DB)
Number: prefabs in `Prefabs/Characters` that name the component themselves.
- **`BaseLoadoutManagerComponent`** (244) — manages what's worn (uniform, vest, headgear…).
- **`SCR_EditableCharacterComponent`** (220) — editor registration.
- **`BaseLoadoutClothComponent`** (217) — a wearable's cloth/attach behaviour (also on gear prefabs).
- **`SCR_InventoryStorageManagerComponent`** (226) — the character's inventory ([18 Inventory](../18_Inventory/)).
- **`CharacterWeaponSlotComponent`** (131) — held/slung weapon slots.
- **`SCR_CommunicationSoundComponent`**, **`SCR_EquipmentStorageComponent`**,
  **`SCR_UniversalInventoryStorageComponent`**, **`SCR_HeadgearInventoryItemComponent`** — voice,
  equipment, storage, headgear.
- Plus damage/health, character controller/animation, faction affiliation.

### Bases (`Prefabs/Characters/…`)
- Character bases: `Character_Base.et`, faction bases `Character_US_Base`, `Campaign_US/USSR/FIA_Base`.
- Wearables (each its own prefab family, using `BaseLoadoutClothComponent`): `Uniform_Base`,
  `Vest_Base`/`VestArmored_Base`, `Headgear_Base`/`Headgear_Helmet_Base`, `Footwear_Base`,
  `Handwear_Base`, `Eyewear_base`, `Backpack_Base`, `EquipmentPart_Base`, `CharacterHead_Base`.

### Loadout & slots
The loadout manager places wearable prefabs into body **slots** (head, torso, legs, feet, hands…).
Armored vests define protection per bodypart feeding the damage system. Loadouts themselves are
configs (`Configs/Loadouts/`, [07 Configs](../07_Configs/)) assigning gear to a faction/role.

### Animation & control
The character runs the full-body animation graph ([13 Animation](../13_Animation/)); weapon anims are
injected under `"Weapon"`. Control comes from the player or the [17 AI](../17_AI/) system
(`SCR_ChimeraCharacter` + AI components).

## Typical modding workflow
- **New clothing/armor:** inherit the matching wearable base (`Vest_Base`, `Headgear_Helmet_Base`…),
  set the model + material, protection (for armor), and slot; add to loadouts/arsenal.
- **New character/faction:** inherit `Character_Base`/a faction base, assign a loadout config, set
  faction affiliation; for AI, add the AI components ([17 AI](../17_AI/)).

## Engine limitations / notes
- Characters are the most system-dense prefabs (loadout + inventory + damage + anim + AI + replication)
  — expect Expert-level integration.
- Wearables must fit the character skeleton/slots and the shared body model conventions.
- Server-authoritative; inventory/loadout changes replicate — never mutate directly on clients.
- Protection/damage is per-bodypart data — configure it, don't hard-code.

## Can it be safely modified? / Inheritance preferred?
**Inherit** the relevant base (character or wearable); never fork vanilla character prefabs. Loadouts
are data — compose via configs.

## Real vanilla example
`Prefabs/Characters/Core/Headgear_Helmet_Base.et` (the Prefab Builder's pick for "combat helmet")
uses `BaseLoadoutClothComponent` + headgear inventory-item components — inherit it, swap the model,
set protection, done. Faction characters (`Campaign_US_Base`) show the full loadout+inventory+AI stack.

---
_Sources: `02_INDEX\catalog.db` (character family component frequencies, `Characters/…` bases);
`SCR_ChimeraCharacter` hierarchy._
