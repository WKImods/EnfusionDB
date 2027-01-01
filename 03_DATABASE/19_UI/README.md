# 19 — UI

> On-screen interface: **layouts** (`.layout`, widget hierarchies) skinned with **imagesets/fonts/
> styles** and driven by **widget components** (`ScriptedWidgetComponent` subclasses). Covers menus,
> HUD, inventory, map. Vanilla 1.9.0.42 ships 1,253 layouts + 138 imagesets.

> **Deep-dive subpage:** [UI System](UISystem.md) ✅ — layout widget tree (containers/controls/canvas/
> `ItemPreviewWidget`), script menus (`MenuBase <- ScriptedWidgetEventHandler`), **HUD** (`SCR_BaseHUDComponent`
> 708× hosts `SCR_InfoDisplay` 239× in slots via `SCR_InfoDisplaySlotHandler` 691×, signal-driven gauges),
> imagesets/styles/fonts, `#AR-` localization.

> **Practice page:** [Inventory View and Settings](../18_Inventory/InventoryUIAndSettings.md): a tab of your own
> in the game settings and why it can be invisible.

**Importance:** Important · **Modding complexity:** Intermediate→Advanced · **Learning difficulty:** Medium
**Performance impact:** low-medium (draw/updates) · **Depends on:** [06 Scripts](../06_Scripts/),
[11 Textures](../11_Textures/) · **Reads:** [18 Inventory](../18_Inventory/), gameplay state.

---

## What it is
The UI system renders widget trees. A **`.layout`** defines a hierarchy of widgets (frames, text,
images, buttons, lists); **imagesets** provide the atlased icons/art; **fonts/styles** the look; and
**widget components** (script) provide the behaviour that binds widgets to game data.

## Why it exists
- Separate UI **structure** (layout), **art** (imageset), and **logic** (widget component) so each is
  authored independently and reskinned/localised easily.

## How it works

### Layouts (`.layout`)
A widget hierarchy authored in the Workbench **Layout editor**. Widgets are positioned/sized with
anchors/alignment for resolution independence. Layouts are instantiated at runtime and populated by code.

### Imagesets, fonts, styles
- **`.imageset`** (138) — a texture atlas mapping named icons to regions of an `.edds`
  (`UI/Imagesets`, `UI/Textures`). Buttons/controller glyphs, task/loadout/inventory icons.
- **Fonts** and **Styles** (`UI/Fonts`, `UI/Styles`) — typography and shared widget styling.

### Widget components (the logic)
Behaviour comes from **`ScriptedWidgetComponent`** subclasses (the UI branch of
[05 Components](../05_Components/)): e.g. `SCR_HUDMenuComponent`, `SCR_MultiplayerMenuComponent`, the
large `SCR_Inventory…` widget family. They find widgets in the layout by name and wire events/data.

### Menus vs HUD vs in-world
- **Menus** — full-screen (main menu, inventory, map) via a menu/super-menu system.
- **HUD** — persistent in-game overlay (`SCR_HUDMenuComponent`): compass, vitals, nametags, notifications.
- Some UI is world-anchored (map descriptors, markers) via components on entities.

### Localization
UI text uses `#AR-…` keys ([Language](../19_UI/) / `Language/`) resolved per language — the same keys
seen in prefabs (`"#AR-Weapon_Name"`). Runtime EN/DE etc.

## Typical modding workflow
1. Build a **`.layout`** in the Layout editor (widgets + anchors).
2. Create an **imageset** for your icons (atlas an `.edds`); pick fonts/styles.
3. Write a **`ScriptedWidgetComponent`** that loads the layout, finds widgets, binds data/events.
4. Register the menu/HUD element; add `#AR-` localization keys.

## Engine limitations / notes
- Reference widgets by **name**; renaming in the layout breaks the component's lookups.
- Use anchors/alignment for **resolution & aspect** independence — hard-coded pixels break on other displays.
- Icons come from **imagesets**, not raw textures — add regions to an atlas.
- HUD updates run frequently; avoid heavy per-frame work in widget components.

## Can it be safely modified? / Inheritance preferred?
Build your **own** layouts/components; extend vanilla UI via `modded` widget components rather than
editing vanilla layouts.

## Real vanilla example
The HUD (`SCR_HUDMenuComponent`) composes layouts for compass/vitals/notifications from `UI/layouts`
+ `UI/Imagesets`; the inventory screen is a large `SCR_Inventory…` widget set over the
[18 Inventory](../18_Inventory/) model.

---
_Sources: `UI/` tree (layouts/imagesets/fonts/styles); `02_INDEX\catalog.db` (widget component classes);
`#AR-` keys in prefabs._
