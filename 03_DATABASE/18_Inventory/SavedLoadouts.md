# Saved Loadouts: practice page

> A loadout saved at the arsenal is all or nothing. One item that no longer fits, and the game deletes the
> whole loadout.

**Importance:** Very Important for gear mods · **Modding complexity:** Advanced · **Checked with:** game 1.9.0.42

> **Evidence tags:** `[game]` seen in a play test, `[measured]` measured on files or screenshots,
> `[vanilla]` read from the extracted vanilla files. The number is the game version.

---

## 1. What is saved

`SCR_PlayerArsenalLoadout` writes the worn items as JSON text. Every item is stored with the **number** of its
slot (`GetParentSlot().GetID()`), not with the slot name. `[vanilla 1.9.0.42]`

On spawn `OnLoadoutSpawned` reads the text and goes through the slots. For each one it deletes the item the soldier
is wearing and spawns the saved prefab into the slot with the same number. If a single step fails, the
function reports a failure and the manager sets the saved loadout to `null`. `[vanilla 1.9.0.42]`

## 2. What makes it fail

| Cause | Why |
|---|---|
| Mod added, removed or loaded in another order | slots added to `Character_Base.et` start at number 8 and shift, so an item is spawned into the wrong slot |
| Item moved to another area type in an update | the old number points to a slot that does not accept it any more |
| Suit with `BlockedSlots` for trousers | the freshly spawned soldier still wears trousers, so the suit cannot be put on |
| Faction changed | vanilla checks the faction key and deletes on purpose `[vanilla 1.9.0.42]` |

The first three were reproduced in the game. The suit case also happens with the vanilla pilot suit. `[game 1.9.0.42]`

## 3. Where to hook in

Order on spawn, from `SCR_BaseGameMode.OnPlayerSpawnFinalize_S` `[vanilla 1.9.0.42]`:

1. `OnPlayerSpawnFinalize_S` of every `SCR_BaseGameModeComponent`
2. `OnLoadoutSpawned` of the chosen loadout

So a game mode component can repair the text or the soldier **before** the loadout is applied.
`SCR_ArsenalManagerComponent` is such a component and already knows the saved text:

```c
modded class SCR_ArsenalManagerComponent
{
	override void OnPlayerSpawnFinalize_S(SCR_SpawnRequestComponent requestComponent, SCR_SpawnHandlerComponent handlerComponent, SCR_SpawnData data, IEntity entity)
	{
		SCR_ArsenalPlayerLoadout saved;
		if (entity && requestComponent && GetPlayerArsenalLoadout(SCR_PlayerIdentityUtils.GetPlayerIdentityId(requestComponent.GetPlayerId()), saved) && saved)
		{
			// saved.loadout is the JSON text: correct slot numbers here, or take off what blocks the saved suit
		}

		super.OnPlayerSpawnFinalize_S(requestComponent, handlerComponent, data, entity);
	}
}
```

Repairing the text here kept old loadouts alive, the same test without the repair lost them. `[game 1.9.0.42]`

Places that are worse:

- `SCR_PlayerArsenalLoadout.OnLoadoutSpawned` works alone, but other mods may replace it without calling
  `super`, and then your step never runs. `[game 1.9.0.42]`
- `ApplyEntityLoadoutString` is **static**. Overriding it in a modded class had no effect, the game keeps calling the
  original. `[game 1.9.0.42]`
- `ReadEntityCustomDataString` and `ApplyEntityCustomDataString` carry a vanilla comment that invites mods to add their
  own data. They are static as well, and whether overriding them works is **not tested** here.

## 4. Rules for a gear mod

- Never write slot numbers into code. Look the slot up at runtime by its area type.
- If an update moves an item to another slot, ship the repair step in the same update.
- Test with an **old** saved loadout, not only with a new one.

## 5. Testing without a game mode

`ReadLoadoutString(soldier, new JsonSaveContext())` and `ApplyLoadoutString(otherSoldier, context)` can be called
directly. In a world without a game mode fill the component list first, otherwise nothing is saved `[game 1.9.0.42]`:

```c
SCR_ArsenalManagerComponent.GetArsenalLoadoutComponentsToCheck(SCR_PlayerArsenalLoadout.ARSENALLOADOUT_COMPONENTS_TO_CHECK);
```

---

**Related:** [Clothing Slots](../16_Characters/ClothingSlots.md) · [Inventory & Storage](InventoryStorage.md) ·
[Testing without Manual Work](../06_Scripts/AutomatedTesting.md)

_Sources: own play tests; vanilla 1.9.0.42 `SCR_PlayerArsenalLoadout.c`, `SCR_ArsenalManagerComponent.c`, `SCR_BaseGameMode.c`._
