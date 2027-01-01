# Clothing Slots: practice page

> How a soldier knows where a piece of clothing goes, and how to add a slot of your own without an
> inventory script.

**Importance:** Very Important · **Modding complexity:** Intermediate · **Checked with:** game 1.9.0.42

> **Evidence tags:** `[game]` seen in a play test, `[measured]` measured on files or screenshots,
> `[vanilla]` read from the extracted vanilla files. The number is the game version.

---

## 1. The vanilla slots

`Character_Base.et` lists them in `BaseLoadoutManagerComponent > Slots`. `[vanilla 1.9.0.42]`

| No. | Slot | Note |
|---|---|---|
| 0 | `Hat` | `LoadoutHeadCoverArea` |
| 1 | `Jacket` | `LoadoutJacketArea`, hides torso and arms |
| 2 | `ArmoredVest` | |
| 3 | `Pants` | `LoadoutPantsArea`, hides legs, groin and calves |
| 4 | `Boots` | its class is `SCR_FeetLoadoutSlotInfo` since 1.8, before that `LoadoutSlotInfo` |
| 5 | `Back` | |
| 6 | `Vest` | |
| 7 | `HandWear` | |

A slot takes an item when the area types match, and the check follows **class inheritance**. Never derive
one of your own area classes from another one, or items fit where they should not.
`[vanilla 1.9.0.42]` (`EquipedLoadoutStorageComponent`)

## 2. Your own slot in three parts

All three parts are additive. Vanilla slots and rows stay as they are. `[game 1.9.0.42]`

**The class:**

```c
class MYMOD_ScarfArea : LoadoutAreaType
{
}
```

**The slot on the soldier**, an override of `Prefabs/Characters/Core/Character_Base.et` with only the new entry:

```
BaseLoadoutManagerComponent "{520EA1D2DB11821E}" {
 Slots {
  LoadoutSlotInfo MyMod_Scarf {
   AreaType MYMOD_ScarfArea "{<new id>}" {
   }
  }
 }
}
```

**The row in the inventory**, an override of `Configs/Inventory/InventoryUI.conf` with only the new entry:

```
SCR_InventoryConfig {
 m_aLoadoutAreas {
  SCR_LoadoutArea "{<new id>}" {
   m_sName "Scarf"
   m_LoadoutArea MYMOD_ScarfArea "{<new id>}" {
   }
   m_sIcon "{0E8DECDCEBD37EFD}UI/Textures/InventoryIcons/InventorySlot_helmet.edds"
  }
 }
}
```

Then set `AreaType MYMOD_ScarfArea` on the `BaseLoadoutClothComponent` of the item. Create the overrides in
the Workbench so the ids are right.

## 3. What goes wrong

- **Slot on the soldier missing:** putting the item on fails without any message. `[game 1.9.0.42]`
- **More than 12 rows:** the thirteenth row moves into a second column. `[game 1.9.0.42]`
- **`modded SCR_InventoryConfig`:** repeat `[BaseContainerProps(configRoot: true)]` on the modded class,
  otherwise loading the config fails with "Unknown class". With the config override above you do not need
  the script. `[game, seen before 1.9]`
- **Saved loadouts break when slots move.** Mod slots start at number 8, and the number depends on the loaded
  addons. See [Saved Loadouts](../18_Inventory/SavedLoadouts.md).

## 4. Clothing that blocks or covers others

- `BlockedSlots` keeps other areas empty while the item is worn. Vanilla uses it for one-piece suits that sit
  in `LoadoutJacketArea` and block `LoadoutPantsArea` (`Suit_Pilot_US_01_base.et`, `Suit_KLMK_base.et`). `[vanilla 1.9.0.42]`
- `OverrideMeshesToHide` gives the item its own list of body parts to hide. The same suits use it to hide the
  legs as well, which the jacket slot alone does not do. `[vanilla 1.9.0.42]`
- Such a suit has a side effect on saved loadouts, see the page above.

## 5. Hiding an item in vehicles

`VisibleInVehicle 0` on `BaseLoadoutClothComponent` hides the item while its wearer sits in a vehicle.
Vanilla uses it on `Backpack_Base.et` and the large radios. `[vanilla 1.9.0.42]`
It also hides the item at a tripod machine gun or a mortar. `[game 1.9.0.42]`

---

**Related:** [Character Core](CharacterCore.md) · [Attachment Points on Clothing](ClothingAttachmentPoints.md) ·
[Saved Loadouts](../18_Inventory/SavedLoadouts.md) · [Clothing Models and LODs](../12_Models/ClothingModelsAndLODs.md)

_Sources: own play tests; vanilla 1.9.0.42 `Character_Base.et`, `InventoryUI.conf`, `SCR_InventoryConfig.c`, `EquipedLoadoutStorageComponent.c`._
