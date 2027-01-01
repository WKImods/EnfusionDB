# UI System — deep-dive

> On-screen interface: **layouts** (`.layout`) build a **widget tree**, driven by **script** menu/widget
> handlers; the **HUD** is in-world UI hosting **info displays** in slots; icons come from **imagesets**,
> text from **localized string keys**.

**Importance:** Important · **Modding complexity:** Advanced · **Status:** ✅ complete
**Scale in 1.9.0.42:** `.layout` **1,253** · `.imageset` **138** · `.styles` **4** · `.fnt` **13**.
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `SCR_BaseHUDComponent` **708**, `SCR_InfoDisplaySlotHandler`
**691**, `SCR_InfoDisplay` **239**. **Verified from:** class hierarchy, extracted HUD wiring, BIKI UI pages.

---

## 1. Architecture

```
.layout (1,253)  =  a WIDGET TREE  ──driven by──►  ScriptedWidgetComponent / MenuBase (script handlers)
   ├─ containers: GridLayoutWidget, HorizontalLayoutWidget, FrameWidget, ContentWidget
   ├─ controls:   ButtonWidget, CheckBoxWidget, EditBoxWidget, ImageWidget, listboxes
   ├─ canvas:     CanvasWidget → GraphWidget, MapWidget
   └─ special:    ItemPreviewWidget (RenderTargetWidget — renders a 3D item into the UI), BlurWidget

Icons  ← .imageset (138)   Styles ← .styles (4)   Fonts ← .fnt (13)   Text ← #AR-… localized keys
```

## 2. Widgets

`Widget` (base) → `UIWidget` → concrete widgets. Notables: layout containers
(`GridLayoutWidget`/`HorizontalLayoutWidget`/`LayoutWidgetBase`), controls
(`ButtonWidget`/`CheckBoxWidget`/`EditBoxWidget`/`ImageWidget`/listboxes), `CanvasWidget` (custom draw →
`MapWidget`, `GraphWidget`), and **`ItemPreviewWidget` (`<- RenderTargetWidget`)** which renders a live 3D
model into the UI (the inventory item preview). `AnimateWidget` animates widget properties.

## 3. Menus (script-driven)

`MenuBase <- ScriptedWidgetEventHandler` — a menu is a **script event handler** bound to a layout;
`ChimeraMenuBase <- MenuBase` (game menus), `EditorMenuBase <- MenuRootBase` (editor). Widgets are wired
to logic via `ScriptedWidgetComponent` on the layout. Menus are opened/closed through the menu manager.

## 4. HUD (in-world UI)

The HUD is a special composition:
- `SCR_BaseHUDComponent` (708×) hosts one or more **`SCR_InfoDisplay`** (239×) info displays.
- **`SCR_InfoDisplaySlotHandler`** (691×) places each display into a **named slot** (e.g. `Slot_Vehicle`,
  `Slot_WeaponInfo`, gauge slots). Each display renders a `.layout`.
- `SCR_HUDManagerComponent` / `SCR_HUDLayout` manage the overall HUD; `SCR_InfoDisplayExtended` for
  richer displays. Examples: `VehicleHUD_wheeled.layout`, `WeaponInfo.layout`, `SCR_ChatHud`,
  `SCR_HintInfoDisplay`, task UI, `SCR_InspectCasualtyWidget`.
- Gauges (RPM/fuel/speed) are info displays bound to **signals** (`engineRPM`, `fuel1`) — see the
  vehicle HUD in `TrackedVehicle_Base.et`.

## 5. Localization

Displayed text is **not hard-coded**: it uses string keys like `#AR-Backpack_Name`,
`#AR-VehiclePosition_Driver`, managed in the **String Editor**, so the game/mods translate. Layouts and
configs reference the keys; the localizer resolves them per language.

## 6. Assets

- **Imagesets** (`.imageset`, 138) — icon atlases (weapon icons, HUD symbols).
- **Styles** (`.styles`, 4) — shared visual styles.
- **Fonts** (`.fnt`, 13).

## 7. Authoring workflow

Build a `.layout` in the **Layout/GUI editor** (nest widgets, set anchors/slots/styles), attach a
`ScriptedWidgetComponent`/menu class for behavior, reference imageset icons and `#AR-` string keys, and
(for HUD) register the display in a `SCR_BaseHUDComponent` slot.

## 8. Relationships & sources

- **Cross-refs:** [19_UI](README.md), [23_GameplayFramework](../23_GameplayFramework/GameplayFramework.md)
  (HUD in game modes), [18_Inventory](../18_Inventory/InventoryStorage.md) (item preview), [14_Vehicles](../14_Vehicles/README.md)
  / [15_Weapons](../15_Weapons/WeaponCore.md) (vehicle/weapon HUD), [21_Audio](../21_Audio/AudioSystem.md)
  (signal-driven gauges share the signal bus), [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** class hierarchy + extracted HUD wiring (local reference); BIKI UI / String Editor / Layout
  pages; public Script API widget/menu classes.
