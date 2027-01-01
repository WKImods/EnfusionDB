# EnfusionDB Index Contract v1

Databases:

- `02_INDEX\file_index.db` — every vanilla file and every GUID, as the Workbench lists them
- `02_INDEX\catalog.db` — semantic relationships and classifications

Paths use forward slashes and are relative to the Enfusion virtual filesystem.
GUIDs are uppercase 16-character hexadecimal strings without braces.

## Stable tables

### `idx.files`

`addon, path PRIMARY KEY, name, ext, size`

If the engine (`core`) and the game (`ArmaReforger`) have a file with the same path, the one of the game counts.

### `idx.resources`

`addon, path, guid`

What the Workbench has registered. A few GUIDs exist in both addons, each with its own path.

### `guids`

`guid PRIMARY KEY, path, registered`

Maps resource GUID to canonical virtual path. `registered` is 1 if the Workbench knows the GUID. 0 means it only
appears in a reference: the path is then the text next to it, and the resource may not exist.

### `refs`

`src, dst_guid, dst_path`

Directed dependency edge: `src` depends on `dst_path`. The path follows the GUID. The text that stands next to the
GUID in the file can be outdated and is not used for registered GUIDs.

### `prefabs`

`path, entity_class, parent_guid, parent_path`

Prefab inheritance edge: `path` inherits `parent_path`.

### `components_resolved`

`prefab, comp, inherited, declared_in, child, disabled`

Every component that a prefab has, own and inherited. Use this table to answer "which prefabs have X".

- `inherited`: 0 = the prefab names it itself, otherwise how many parents up it comes from
- `declared_in`: the nearest prefab in the chain that names it
- `child`: 1 = it only sits on an entity inside the prefab, not on the prefab itself
- `disabled`: 1 = switched off with `Enabled 0`

A component is whatever stands directly in a `components { }` block, whether its name ends in `Component` or not.

### `components`

`prefab, comp`

Older and incomplete: only names that end in `Component`, without inheritance. Only the complexity rating in `tags`, the comparison with the
Experimental branch and the AI index still read it.

### `classes`

`name, parent, file, modifiers`

Script declaration. Class names are not globally unique in the captured source.
Identity is `(name,file)`; APIs returning a single declaration must state their
selection rule.

### `meta`

`key, value`

Written by `update_db.py`: among others `game_version` and `exported_utc`. Missing if the index was built by hand.

### `tags`

`kind, id, importance, complexity, score`

Generated practical classification. Tags are derived metadata, not engine truth.

## Compatibility rules

1. Existing columns retain their meaning within major version 1.
2. New columns and tables may be added without a major-version increase.
3. Destructive schema changes require a migration and contract v2.
4. All module queries are parameterized.
5. A module must never scan community/addon locations as fallback.
6. Inferences are labelled separately from observed Vanilla facts.

