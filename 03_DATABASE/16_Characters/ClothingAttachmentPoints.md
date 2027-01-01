# Attachment Points on Clothing: practice page

> Clothing can carry other clothing items: pouches on a vest, patches on a jacket. The engine supports it,
> the usual "equip" functions do not.

**Importance:** Useful · **Modding complexity:** Advanced · **Checked with:** game 1.9.0.42

> **Evidence tags:** `[game]` seen in a play test, `[measured]` measured on files or screenshots,
> `[vanilla]` read from the extracted vanilla files. The number is the game version.

---

## 1. How vanilla does it

`ClothNodeStorageComponent` turns a piece of clothing into a holder. The points are `LoadoutSlotInfo`
entries in `BaseLoadoutClothComponent > Slots`. Only 26 vanilla prefabs have it: the ALICE vest and
backpack and the Soviet harness. The model to read is `Vest_ALICE_assembled_base.et`:

```
ClothNodeStorageComponent "{6478F237506572A8}" {
 StoragePurpose 0x40 0x1
}
...
LoadoutSlotInfo MagPouch {
 PivotID "spine3"
 Offset -0.105 0.04 0.068
 Angles 0 -44.8 0
}
```

`EnableDeflatedOffset`, `DeflatedOffset` and `DeflatedAngles` move the point when the garment switches to its
tighter model. `[vanilla 1.9.0.42]`

For your own points give each kind of point its own `LoadoutAreaType` class, and never derive these
classes from each other. Then only the matching part fits. `[game 1.9.0.42]`

## 2. Equipping and swapping need their own code

- `EquipAny` asks the storage for a place with `FindSuitableSlotForItem` and gives up when there is none.
  `[vanilla 1.9.0.42]` On a `ClothNodeStorageComponent` the answer was always empty. `[game 1.9.0.42]`
- Find the point yourself and pass its number:

```c
class MYMOD_Points
{
	//! Number of the free point for this item, -1 if there is none
	static int FindFreePoint(notnull BaseInventoryStorageComponent points, notnull IEntity item)
	{
		BaseLoadoutClothComponent cloth = BaseLoadoutClothComponent.Cast(item.FindComponent(BaseLoadoutClothComponent));
		if (!cloth || !cloth.GetAreaType())
			return -1;

		for (int i, count = points.GetSlotsCount(); i < count; i++)
		{
			LoadoutSlotInfo slot = LoadoutSlotInfo.Cast(points.GetSlot(i));
			if (slot && slot.GetAreaType() && slot.GetAreaType().Type() == cloth.GetAreaType().Type() && !points.Get(i))
				return i;
		}

		return -1;
	}
}
```

- Item on the ground: `TryInsertItemInStorage(item, points, number)`.
  Item already in the inventory: `TryMoveItemToStorage(item, points, number)`. `[game 1.9.0.42]`
- **Swapping** does not work directly, `CanSwapItemStorages` and `CanReplaceItem` return false. Put the old part
  away first and insert the new one in the callback of that operation. `[game 1.9.0.42]`
- `TryInsertItem` without a storage puts a fitting part straight on a free point, not into a pocket. `[game 1.9.0.42]`

## 3. Pockets and points on one garment

Use `Uniform_Base.et` as the base and put the `ClothNodeStorageComponent` **inside** the `components` block of
the `SCR_UniversalInventoryStorageComponent`. `[game 1.9.0.42]`

If both sit next to each other, the point storage becomes the first item component of the entity. The garment
then gets no row and no window in the inventory, and items land in the hand. `[game 1.9.0.42]`

Other findings `[game 1.9.0.42]`:

- Attached parts also show up in the pocket list. Filter them in `modded SCR_InventoryStorageBackpackUI`
  (`GetAllItems`). The same override on `SCR_InventoryStorageBaseUI` does not compile.
- Headgear with points needs `Uniform_Base.et` with the head area type. On `Headgear_Base.et` it gets no row.
- Points need `IsDynamicObject 1`, otherwise the picture in the inventory is wrong.

## 4. Parts on a garment that lies on the ground

`Offset` in the `LoadoutSlotInfo` also moves the part on the body, so it cannot be used to fix the position on
the ground. What works `[game 1.9.0.42]`:

1. Build the ground model of each part with the **same origin** as the ground model of the garment.
2. Move the pick-up point back to the middle of the part with `ActionsManagerComponent > UserActionContext > PointInfo > Offset`.

## 5. Arsenal

- Arsenal slots hold preview entities only. Request the real item with `RpcAsk_ArsenalRequestItem`. `[game 1.9.0.42]`
- Ordered parts arrive without a callback. Refresh the picture when the item is added, see
  [Inventory View and Settings](../18_Inventory/InventoryUIAndSettings.md). `[game 1.9.0.42]`
- Returning a garment to the arsenal also deletes what is in its pockets. `[game 1.9.0.42]`

## 6. Other mods

Vanilla checks for exactly this class in the menus (`Type() == ClothNodeStorageComponent` in
`SCR_InventoryMenuUI.c` and `SCR_InventoryStoragesListUI.c`), so a class derived from it is not treated the
same way. `[vanilla 1.9.0.42]` Mods that add their own view for these points may replace yours, so test
together with large gear mods.

---

**Related:** [Clothing Slots](ClothingSlots.md) · [Inventory & Storage](../18_Inventory/InventoryStorage.md) ·
[Saved Loadouts](../18_Inventory/SavedLoadouts.md)

_Sources: own play tests; vanilla 1.9.0.42 `Vest_ALICE_assembled_base.et`, `SCR_InventoryStorageManagerComponent.c`, `SCR_InventoryMenuUI.c`, `SCR_InventoryStoragesListUI.c`._
