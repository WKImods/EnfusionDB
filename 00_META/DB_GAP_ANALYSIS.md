# Database Gap Analysis: what is missing or incomplete

(A) limits of the index, (B) vanilla content that the engine supports but that is empty, (C) what the docs do not cover.
Checked against the database of game version 1.9.0.42. Updated 2027-01-01.

## A. Index / catalog limitations

1. **Only text files are copied.** By default the export contains `.et`, `.c`, `.conf`, `.emat`, `.layout`, `.ct`, `.bt` and the
   models for the bone index. All other files are known by name, size and GUID, not by their contents. `--full` copies them.

2. **The contents of some formats are not read at all.** This concerns animation graphs (`.agr`, `.agf`, `.asi`), sound projects
   (`.acp`), particles (`.ptc`), surfaces (`.gamemat`) and worlds (`.ent`). Where the docs describe the inside of such files, it
   was read in an older game version (July 2026).

3. **References and script classes are found by text patterns.** `refs` contains every `"{GUID}path"` in a text file, without
   the property it belongs to. `classes` reads only the first line of a declaration. Components are read block by block and
   are complete.

4. **The path next to a parent GUID can be outdated.** The GUID decides, and the database follows it: all 18,830 prefabs with a
   parent lead to an existing prefab. In 4 of them the written path is an old one. See
   [`02_ResourceSystem`](../03_DATABASE/02_ResourceSystem/README.md).

5. **172 GUIDs only appear in references.** The Workbench has not registered them, for example folders and resources that are
   not shipped. `enfusion_resolve_guid` answers `registered: false` for them. All other 99,729 GUIDs are registered.

6. **The addon `RallyDLC` is missing.** The base project does not load it, so the Workbench does not list it.

7. **The comparison with the Experimental branch uses an older component list**, without inheritance, and was not tested with
   1.9.

To check it again: [`04_TOOLS/db_integrity_check.py`](../04_TOOLS/db_integrity_check.py). Result for 1.9.0.42: all checks passed.

## B. Content that is engine-supported but WIP / empty in vanilla

| Area | Engine support | Vanilla content | Status |
|---|---|---|---|
| **Tracked vehicles** | `VehicleTrackedSimulation`, controller, network, base prefab | base and template only; **no finished vehicle, no model** | ⚠ WIP, see [`TrackedVehicles.md`](../03_DATABASE/14_Vehicles/TrackedVehicles.md) |
| **Fixed-wing aircraft** | `VehicleFixedWingSimulation`, `AirplaneControllerComponent` | **no prefab, no template, no assets** | ⚠ empty, see [`FixedWingVehicles.md`](../03_DATABASE/14_Vehicles/FixedWingVehicles.md) |
| **Helicopter** | `VehicleHelicopterSimulation` | 30 prefabs (Mi-8, UH-1H) | ✅ complete |
| **Wheeled** | `VehicleWheeledSimulation` | 208 prefabs (BTR-70, LAV-25, UAZ, Ural, M998, …) | ✅ complete |

## C. Documentation

- `11_Textures` and `12_Models` have no general deep-dive on purpose. Their READMEs cover the topic, and the way from the model
  to the surface is in [`RenderingPipeline.md`](../03_DATABASE/10_Materials/RenderingPipeline.md).
- Worth a look next: systems with a class but hardly any prefab that uses it. `components_resolved` finds them.
