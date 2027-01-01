# Intelligent Prefab Builder & Assistant

Offline assistant that turns a plain description ("bolt-action sniper rifle", "APC",
"warehouse") into a **recommended, compile-ready vanilla-based prefab template**. 100%
offline — every decision comes from the local `catalog.db`; no internet, no external models.

- Engine: `04_TOOLS\prefab_builder.py` (importable + CLI)
- In the app: **🔧 Builder** button → form → generated report (`/api/build` endpoint)

## What it produces
For any request:
- **Confidence %** + band (95 identical / 80 strong / 60 combined / 30 mostly inferred).
- **Closest vanilla base** to inherit (with its full inheritance chain, importance/complexity).
- **Required components** — *derived from what real vanilla prefabs of that family actually use*
  (e.g. rifles → WeaponComponent, AttachmentSlotComponent, MuzzleComponent…), inherited ones included. Each one says
  whether the recommended base already brings it. What is missing comes first.
- **Optional components**, **referenced resources** (model/particles/configs/sounds — as
  placeholders to replace), **suggested class name + folder structure**.
- **Vanilla / Inferred / Manual** breakdown — exactly which parts are real vanilla, which are
  combined from similar systems, and which must be coded/animated by hand.
- A **compile-ready `.et` skeleton** that inherits the real base by its real GUID (Workbench
  assigns the child a new GUID); adding it compiles immediately. It lists only components that the base does not have.

## How it decides (data-driven, not hardcoded)
1. **Route** the request to a vanilla family via a keyword taxonomy (weapon/vehicle/building/
   item/clothing/prop/gameplay and their subtypes).
2. **Pick the closest base** among that family's prefabs (prefer-hints + token overlap, favouring
   `_Base` prefabs).
3. **Derive the component signature** from the family's real prefabs (frequency ≥45%, or the
   family's top components for broad categories) — so recommendations reflect actual vanilla usage.
4. **List real referenced resources** from the chosen base (turned into placeholders).
5. **Score confidence** from the family match quality minus any manual/inferred flags.

## Beyond-vanilla concepts
Objects not in the base game (shotgun, revolver, bolt-action, anti-material rifle, flamethrower,
UAV, boat…) are **not invented** — the assistant routes to the nearest real family and explicitly
flags the missing mechanics as INFERRED or MANUAL. Confidence drops accordingly. With the data of 1.9.0.42: APC 90%,
bolt-action sniper rifle 39%, pump shotgun 15%.

## Usage
CLI: `python 04_TOOLS\prefab_builder.py "12 gauge pump shotgun"`  (`--json` for raw data)
App: open the app → **🔧 Builder** → type a description (+ optional class name) → Generate.

## Related tools in the app
Dependency Resolver, Inheritance Explorer, Component Wizard and Script Builder work with the same data, see
[`05_APP/README.md`](../05_APP/README.md).
