# Resource System — deep-dive

> How everything finds everything else: every resource has a **GUID + path**, references are stored as
> **`ResourceName`** strings (`"{16-hex}path"`), and the **Resource Manager** resolves them. The whole
> game is a graph of GUID references.

**Importance:** Critical · **Modding complexity:** Beginner → Intermediate · **Status:** ✅ complete
**Scale in 1.9.0.42:** **224,481** files; **99,729** registered GUIDs; **208,749** resource reference edges.
**Verified from:** `catalog.db` + `file_index.db`.

---

## 1. GUID + path identity

- Every resource (prefab, config, material, texture, model, sound project, layout, world…) has a
  **16-hex GUID** and a **virtual path** (e.g. `Prefabs/Weapons/Core/Rifle_Base.et`).
- A reference is a **`ResourceName` (`<- string`)** written `"{911D6C8DC7BA2D63}Prefabs/Weapons/Core/Rifle_Base.et"`
  — GUID first, path second. The GUID keeps references stable if a display name/path changes.

## 2. No `.meta` in the pack — where the GUID map comes from

Vanilla paks contain **no separate `.meta`** files. The Workbench knows the GUID of every registered resource, and the
export of this DB asks it for each file: 99,729 GUIDs. 172 more only appear in references (folders and resources that
are not shipped). The 208,749 dependency edges come from the `"{GUID}path"` texts in the text resources. Where the
written path is outdated, the GUID decides.

## 3. The Resource Manager

`ResourceManager` (`<- WBModuleDef`) is the Workbench's crossroads: browse resources (Resource Browser),
resolve a GUID to its resource, open it in the right editor. Point it at `ArmaReforger.gproj` to load the
game data. At runtime the engine resolves `ResourceName`s to load the referenced resource on demand
(streaming for terrain/models).

## 4. Resource types (extensions)

`.et`/`.ct` (prefabs/component templates) · `.conf` (configs) · `.emat` (materials) · `.edds` (textures)
· `.xob` (models) · `.anm`/`.agr`/`.asi` (animation) · `.acp`/`.wav` (audio) · `.ptc` (particles) ·
`.layout`/`.imageset` (UI) · `.ent` (worlds) · `.ntile`/`.ttile` (terrain) · `.gamemat` (surfaces) ·
`.bt` (behavior trees). Each is a resource with a GUID, referenced by others.

## 5. The dependency graph (what this DB indexes)

The 208,749 reference edges form the game's dependency graph — the basis for the Dependency Resolver and
Inheritance Explorer tools. Use it to answer "what does X depend on / what references X".

## 6. Compliance

The DB stores **references and derived metadata** about resources — never the resource **content** (heavy
assets like `.xob`/`.edds` are protected BI content; local reference only, never redistributed). See
[00_META/LEGAL](../../00_META/LEGAL/BI_TERMS.md).

## 7. Relationships & sources

- **Cross-refs:** [02_ResourceSystem](README.md), [03_Prefabs](../03_Prefabs/PrefabSystem.md),
  [01_ProjectStructure](../01_ProjectStructure/README.md), [08_WorldEditor](../08_WorldEditor/WorldEditorSystem.md),
  [ARCHITECTURE_OVERVIEW](../ARCHITECTURE_OVERVIEW.md).
- **Sources:** `catalog.db`/`file_index.db` (verified counts); BIKI *Resource Manager*, *Data Modding
  Basics*; public Script API `ResourceName`/`ResourceManager`.
