# Bone & Memory Points

Scope: official Arma Reforger Vanilla resources only.

Prefabs name the bones and memory points that their components use, for example `PivotID "socket_entry_01"`. The index collects these names
from the text of every vanilla `.et` file, together with the model that the same prefab links. It covers weapons, vehicles, buildings
and everything else that is a prefab.

This answers "which vanilla systems use this point?" and "which points does this kind of prefab need?".

Each result has the prefab, the linked model, the property, the component or block around it, the line and the kind of point
(bone, memory point, slot, pivot; derived from the name). Parent/child edges exist only where a prefab states both.

**Limit:** no tool here opens a model (`.xob`), because it is a compiled file of the engine. So the index does not know whether a model
really has the point, and nothing about position, orientation or the skeleton. Open the model in the Workbench to check that.

Rebuild: `python 04_TOOLS/build_rig_index.py`, database: `02_INDEX/rig_index.db`.

API:

- `rig_search` — search a name, category or prefab.
- `rig_hierarchy` — all points that one prefab names, and its explicit edges.
