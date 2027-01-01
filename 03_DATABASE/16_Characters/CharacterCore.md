# Character Core System — deep-dive

> How a playable/AI human works in Enfusion: a `ChimeraCharacter` entity assembled from 60 components
> — controller, animation/aiming, weapon & grenade slots on skeleton bones, inventory, loadout/clothing,
> damage, stamina, identity/faction, camera, and AI. The most component-dense entity in the game.

**Importance:** Critical · **Modding complexity:** Advanced→Expert · **Status:** ✅ complete
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `SCR_CharacterControllerComponent` **375**,
`CharacterWeaponManagerComponent` **375**, `SCR_CharacterDamageManagerComponent` **375**,
`SCR_UniversalInventoryStorageComponent` **836** (with containers, vehicles and clothing),
`BaseLoadoutManagerComponent` **375**. **Verified from:** extracted `Character_Base.et`, class hierarchy.

---

## 1. Entity & base

`ChimeraCharacter <- GameEntity`; scripted `SCR_ChimeraCharacter <- ChimeraCharacter`. Base prefab:
**`Prefabs/Characters/Core/Character_Base.et`** (1266 lines — everything below inherits from it).
Controller: `SCR_CharacterControllerComponent <- CharacterControllerComponent <- PrimaryControllerComponent`.

## 2. Skeleton bones & slot bindings (real, from `Character_Base.et`)

The character binds gameplay to standard Enfusion **skeleton bones**:

| Purpose | Bone / PivotID |
|---|---|
| Weapon in hands | `lefthandprop` (+ weapon child `snap_weapon`), `RightHandProp` / `RightHand` |
| Primary weapon holster (back) | `RightShoulderBlade` (index 0), `LeftShoulderBlade` (index 1) |
| Grenade / throwable | `LeftArmVolume` (grenade index 3, throwable index 4) |
| Inventory storage volumes | `Spine5`, `RightArm` |
| Head / neck aiming | `Neck1`, `Head` |
| Torso heading | `stomach3` |
| Shoulder | `RightShoulder` |

- **Holding a weapon:** `SCR_CharacterControllerComponent.LeftHandPosition { PivotID "lefthandprop";
  ChildPivotID "snap_weapon" }` — the weapon's `snap_weapon` point snaps to the hand bone;
  `RightHandPosition → "RightHandProp"`.
- **Slots** (`CharacterWeaponSlotComponent`/`CharacterHandWeaponSlotComponent`/`CharacterGrenadeSlotComponent`)
  use `WeaponSlotType` ("primary"/"grenade"/"throwable") + `WeaponSlotIndex` and attach at the bones above.

## 3. Component families (what makes a character)

- **Control & animation:** `SCR_CharacterControllerComponent`, `SCR_CharacterCommandHandlerComponent`,
  `CharacterAnimationComponent`/`SCR_CharacterAnimationComponent`, `CharacterHeadingAnimComponent`.
- **Aiming:** `CharacterAimingComponent`, `CharacterHeadAimingComponent` (+ AI variants
  `AICharacterAimingComponent`, `AICharacterHeadAimingComponent`).
- **Weapons:** `CharacterWeaponManagerComponent`, `CharacterHandWeaponSlotComponent`,
  `CharacterWeaponSlotComponent` (×2 back), `CharacterGrenadeSlotComponent` (×2).
- **Inventory:** `SCR_CharacterInventoryStorageComponent`, `SCR_InventoryStorageManagerComponent`,
  `SCR_UniversalInventoryStorageComponent` (storage volumes on Spine5/RightArm).
- **Loadout / clothing:** `BaseLoadoutManagerComponent` + `BaseLoadoutClothComponent`; clothing bases in
  `Prefabs/Characters/Core/`: `Uniform_Base`, `Vest_Base`, `VestArmored_Base`, `Footwear_Base`,
  `Handwear_Base`, `Headgear_Base` (+ `Headgear_Helmet_Base`), `Eyewear_base`, `CharacterHead_Base`,
  `EquipmentPart_Base`.
- **Damage:** `SCR_CharacterDamageManagerComponent <- SCR_ExtendedDamageManagerComponent`, inheriting
  `DamageManager_Character_Base.ct` (hit zones per body part; uses the data-oriented DamageEffects — see
  [24_Misc](../24_Misc/README.md)).
- **Stamina:** `SCR_CharacterStaminaComponent` — real values `StaminaDrainRun -0.008`,
  `StaminaDrainSprint -0.016`, `StaminaThresholdMinimum 0.05`. Stamina feeds weapon **sway** (see
  [WeaponCore §4](../15_Weapons/WeaponCore.md)).
- **Identity / faction:** `SCR_CharacterIdentityComponent`, `SCR_CharacterFactionAffiliationComponent`,
  `SCR_CharacterRankComponent`, `SCR_CallsignCharacterComponent`.
- **Camera / perception:** `SCR_CharacterCameraHandlerComponent`, `SCR_CharacterPerceivableComponent`,
  `SCR_CharacterVicinityComponent`, `CharacterHeadAimingComponent`.
- **Physics / misc:** `SCR_CharacterBuoyancyComponent` (water), `CharacterSoundComponent`,
  ragdoll (`RagdollCharacter`, `Mass 80`), `SCR_EditableCharacterComponent` (Game Master).
- **AI:** `AICharacterMovementComponent`, `AICharacterAimingComponent`, `AICharacterHeadAimingComponent`
  (an AI character is the same entity + an AI agent — `ChimeraAIAgentFull.et`; see [17_AI](../17_AI/README.md)).

## 4. Clothing / loadout model

Clothing is worn via the **loadout** system: each garment (uniform/vest/headgear/…) is its own prefab
inheriting the matching `*_Base`, and `BaseLoadoutManagerComponent` + `BaseLoadoutClothComponent` place
it on the body. Armor (`VestArmored_Base`) adds protection to hit zones. Heads are separate
(`CharacterHead_Base`, `Head_BaseBody_01`).

## 5. Typical modding workflow

Inherit `Character_Base.et` (or a faction character), set the body/head model + skeleton, assign a
faction/identity/rank, and build a loadout by referencing clothing prefabs. New clothing = inherit the
right `*_Base` and assign the model/material. Weapon/grenade slot bones come from the base; keep the
standard skeleton bone names so animation and slots line up.

## 6. Relationships & sources

- **Cross-refs:** [16_Characters](README.md), [18_Inventory](../18_Inventory/README.md) (storage),
  [15_Weapons](../15_Weapons/README.md) (weapon/grenade slots, sway), [17_AI](../17_AI/README.md),
  [13_Animation](../13_Animation/README.md) (skeleton), [24_Misc](../24_Misc/README.md) (damage/stamina),
  [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** extracted `Character_Base.et`, `DamageManager_Character_Base.ct` (local reference); public
  Script API `ChimeraCharacter`/`CharacterControllerComponent`; BIKI character/animation pages.
