# Inventory View and Settings: practice page

> Keeping the soldier in the inventory up to date, what the inspect view expects, and how to give a mod its
> own tab in the game settings.

**Importance:** Useful · **Modding complexity:** Advanced · **Checked with:** game 1.9.0.42 unless a tag says otherwise

> **Evidence tags:** `[game]` seen in a play test, `[measured]` measured on files or screenshots,
> `[vanilla]` read from the extracted vanilla files. The number is the game version.

---

## 1. The picture of the soldier stays old

The inventory shows the soldier through `SetPreviewItem(widget, item, attributes, forceRefresh)`. Only
`RefreshPlayerWidget()` passes `true` for the big picture. `UpdateCharacterPreview()`, which runs after
closing the inspect view, does not. `[vanilla 1.9.0.42]`

So after a change to parts attached to worn clothing the old picture comes back from the cache. Call
`RefreshPlayerWidget()` once yourself, as soon as no item is inspected any more (`m_pInspectedSlot` is empty).
`[game 1.9.0.42]`

## 2. Inspecting clothing

Vanilla only inspects weapons: `CanInspectItemInInventory` returns the `SCR_WeaponAttachmentsStorageComponent`
of the item and nothing else. `[vanilla 1.9.0.42]` If you extend it to clothing with
`modded SCR_InventoryMenuUI`, expect this `[game 1.9.0.42]`:

- **Back view.** Turn the soldier to the front with `RotateItemCamera("0 180 0", "0 180 0", "0 180 0")`. After every
  inventory change the picture jumps back, so call `UpdateGearInspectionPreview()` again.
- **The inspected item disappears.** Vanilla ends the inspection only if the clicked slot is the same object as
  `m_pInspectedSlot`. After undressing anything, all slots are new objects, the view stays open and its
  storage is null. Check at the start of `OnMenuUpdate` whether the item is still worn and call
  `InspectItem(null)` if not.
- **Gamepad focus jumps.** `m_pStorageToFocus` of the inventory callback must not point to a list that is rebuilt
  after the action. The callback comes later and sends the focus somewhere else.

## 3. Saved player settings

A class derived from `ModuleGameSettings` is enough. Nothing has to be registered, the module is found by
its class name. `[game 1.9.0.42]`

```c
class MYMOD_Settings : ModuleGameSettings
{
	[Attribute("1", UIWidgets.CheckBox, "Show my hints")]
	bool m_bShowHints;

	static bool ShowHints()
	{
		bool value = true;
		BaseContainer settings = GetGame().GetGameUserSettings().GetModule("MYMOD_Settings");
		if (settings)
			settings.Get("m_bShowHints", value);

		return value;
	}

	static void SetShowHints(bool value)
	{
		BaseContainer settings = GetGame().GetGameUserSettings().GetModule("MYMOD_Settings");
		if (!settings)
			return;

		settings.Set("m_bShowHints", value);
		GetGame().UserSettingsChanged();
	}
}
```

The game saves on exit. Call `GetGame().SaveUserSettings()` only at important moments, for example when the
settings menu closes. `[vanilla 1.9.0.42]` (comment in `ModuleGameSettings.c`)

## 4. Your own tab in the settings menu

Add a tab instead of replacing the menu layout, then several mods can do it side by side. `[game 1.9.0.42]`

```c
modded class SCR_SettingsSuperMenu
{
	override void OnMenuOpen()
	{
		super.OnMenuOpen();

		if (m_SuperMenuComponent && m_SuperMenuComponent.GetTabView())
			m_SuperMenuComponent.GetTabView().AddTab("{<id>}UI/layouts/MyMod/MySettings.layout", "MY MOD", identifier: "MyModSettings");
	}
}
```

The root widget of that layout carries a script class derived from `SCR_SettingsSubMenuBase`, which fills the
rows in `OnTabCreate`.

**The tab is there but invisible.** `SCR_TabViewComponent` hides every tab that does not fit into the bar. It
counts with a width of 300 per tab (`m_fTabWidth`) and shows hidden ones only when you move to the edge. The PC
menu has eight vanilla tabs in 1.9, one of them for joysticks. `[vanilla 1.9.0.42]` An added ninth tab was not
visible. `[game 1.9.0.42]`

Fix: override `CalculateVisibleTabCount`, lower `m_fTabWidth`, set the same width on every tab button with
`SetWidthOverride`, and only **then** call `super`. Changing the width later in `OnMenuUpdate` had no effect.
`[game 1.9.0.42]`

## 5. Values set by the scenario

- Add attributes to `modded SCR_MissionHeader` and read them on the server from `GetGame().GetMissionHeader()`.
  Use a default such as -1 for "not set", so a player setting can fill in. `[game 1.9.0.42]`
- Clients need the final value from the server, for example through an `[RplProp()]` on the game mode. `[game 1.9.0.42]`

---

**Related:** [Inventory & Storage](InventoryStorage.md) · [UI System](../19_UI/UISystem.md) ·
[Attachment Points on Clothing](../16_Characters/ClothingAttachmentPoints.md)

_Sources: own play tests; vanilla 1.9.0.42 `SCR_InventoryMenuUI.c`, `SCR_TabViewComponent.c`, `SCR_SettingsSuperMenu.c`, `SettingsSuperMenu.layout`, `ModuleGameSettings.c`._
