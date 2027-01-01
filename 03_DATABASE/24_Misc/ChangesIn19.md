# What Changed in 1.9 for Modders: practice page

> Differences in the vanilla scripts between 1.8.0.13 and 1.9.0.42 that can break a mod or make it count wrong.

**Importance:** Very Important when updating a mod · **Modding complexity:** Intermediate · **Compared:** 1.8.0.13, 1.9.0.37, 1.9.0.42

> **Evidence tags:** `[game]` seen in a play test, `[measured]` measured on files or screenshots,
> `[vanilla]` read from the extracted vanilla files. The number is the game version.

This page covers the script part `scripts/Game` and a few data files. It is a selection, not the official changelog.

---

## 1. Healing is part of the damage history (1.9.0.42)

Healing now goes through the damage system as its own effect, `SCR_HealingDamageEffect`, in the damage manager
and at heal support stations. In 1.9.0.37 the class did not exist yet. `[vanilla 1.9.0.42]`

The entries carry the **medic as instigator** and a **negative** damage value. `[measured 1.9.0.42]` A script that
goes through `GetDamageHistory` to find kills or assists now meets the medic. Skip these entries:

```c
// damageManager is the SCR_CharacterDamageManagerComponent of the soldier
array<ref BaseDamageEffect> history = {};
damageManager.GetDamageHistory(history);
foreach (BaseDamageEffect effect : history)
{
	EDamageType type = effect.GetDamageType();
	if (type == EDamageType.HEALING || type == EDamageType.REGENERATION)
		continue;

	// count effect.GetTotalDamage() for effect.GetInstigator()
}
```

Do not copy the check from `SCR_BaseGameMode.c`. It asks for `HEALING && REGENERATION` on the same value, which can
never be true. The line is the same in 1.8.0.13. `[vanilla 1.9.0.42]`

## 2. DLC check when equipping (1.9.0.37)

`SCR_InventoryStorageManagerComponent` asks `DlcManager.Get().CanUseEntity(owner, item)` in three places, one of them
`EquipAny`. If the answer is no, the item is not equipped and `SCR_DLCOwnershipSystem` is told about it.
`[vanilla 1.9.0.42]` A mod that replaces these functions without `super` also removes the check.

## 3. Access to other players' inventory (1.9.0.37)

`ShouldForbidRemoveByInstigator` is gone. Its job is now done by
`HandleAccessValidation(instigatorManager, item, operation)`, which knows the kind of operation
(`EInventoryManagerOperation`) and returns **true when access is allowed**, the other way round than the old
name suggests. `[vanilla 1.9.0.42]`

## 4. Settings menu has one more tab

The joystick tab (`SCR_JoystickBindSettingsSubMenu`) is new since 1.8.0.13. Tabs that do not fit the bar are hidden.
That rule is older than 1.9, but with eight vanilla tabs an added one is now affected. Solution:
[Inventory View and Settings](../18_Inventory/InventoryUIAndSettings.md). `[vanilla 1.9.0.42]` `[game 1.9.0.42]`

## 5. Smaller breaks (1.9.0.37)

- `SCR_ConfigurableDialogUiButtonPreset.m_sLabel` is protected. Read it with `GetLabel()`. `[vanilla 1.9.0.42]`
- New XP reasons `SQUAD_KILL_ASSIST` (1.9.0.37) and `FRIENDLY_DAMAGED` (1.9.0.42) at the end of `SCR_EXPRewards`. A mod that adds
  its own values there should not rely on fixed numbers. `[vanilla 1.9.0.42]`

## 6. Vehicles and magazines in the data files

- `Magazine_Base.et` carries `SCR_MagazineComponent` instead of `MagazineComponent`. Check your own magazines
  that inherit from it and override `MagazineComponent`. Launcher rounds, rockets and mortar shells keep
  `MagazineComponent`. `[vanilla 1.9.0.42]`
- Wheeled vehicles use a new tyre model (`TyreModel Pacejka2002`, configs in `Prefabs/Vehicles/Core/Configs/Pacejka`) and
  a `Steering` object per axle (`Prefabs/Vehicles/Core/Configs/Steering`). `[vanilla 1.9.0.42]`
- `VehicleWheeledSimulation` has `UpdateEngineConfiguration`, `UpdateWheelConfiguration` and similar functions that change
  float values at run time. The change is not replicated. `[vanilla 1.9.0.42]`
- `SCR_AIGoalReaction_UnflipVehicle` is a new reaction in the AI agent. `[vanilla 1.9.0.42]`

## 7. Removed classes

A mod that still uses one of these does not compile any more. `[vanilla 1.9.0.42]`

| Removed since 1.8.0.13 | Now |
|---|---|
| `VehiclesDustSystem`, `VehicleDust` | `VehicleDustSystem`, `VehicleWheelEffectComponent` |
| `SCR_ChangeBallisticPageAction` | `SCR_ChangeDataPageAction` |
| `EParticleEffectInfoType`, `SCR_ELoiterItemID`, `SCR_ProfaneFilter` | no class of the same name |

The right column names new classes for the same topic. It does not promise that they work the same way.

## 8. New classes worth knowing

About 80 classes are new in `scripts/Game`. A selection `[vanilla 1.9.0.42]`:

| Topic | Classes |
|---|---|
| Magazines | `SCR_MagazineComponent`, `SCR_MagazineRepackingSystem`, `SCR_EMagazineRepackingRules` |
| Water and drinking | `SCR_WaterContainerComponent`, `SCR_ConsumableFlaskEffect`, `SCR_EHydrationRules` |
| Foliage | `SCR_FoliageDestructionComponent`, `SCR_FoliageDestructionSystem`, `SCR_CutFoliageAction` |
| DLC | `DlcManager`, `EDlc`, `SCR_DLCOwnershipSystem` |
| Vehicles | `SCR_AIUnflipVehicleActivity`, `SCR_VehicleWeaponROFSwitchAction`, `WheelSlotInfo` |
| Optics and input | `SCR_NV2DSightsComponent`, `SCR_JoystickBindSettingsSubMenu` |

## 9. Coming straight from before 1.8

- Clothing and weapon materials need the far hiding flag, see [Clothing Materials](../10_Materials/ClothingMaterials.md).
- The `Boots` slot in `Character_Base.et` has the class `SCR_FeetLoadoutSlotInfo`. An override that still says
  `LoadoutSlotInfo Boots` no longer matches. `[vanilla 1.9.0.42]`

---

**Related:** [Damage & Destruction](DamageDestruction.md) · [Saved Loadouts](../18_Inventory/SavedLoadouts.md) ·
[Clothing Slots](../16_Characters/ClothingSlots.md)

_Sources: comparison of the extracted vanilla scripts 1.8.0.13, 1.9.0.37 and 1.9.0.42; own play tests._
