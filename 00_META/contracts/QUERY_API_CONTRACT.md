# EnfusionDB Query API Contract v1

All operations are offline and read-only unless explicitly described as exporting
a user template. Results are JSON-serializable and include `source = "vanilla"`
for observed records or `source = "inferred"` for recommendations.

## Required service operations

- `stats()` — game version, export time, corpus and semantic-table counts
- `search(query, filters, limit, cursor)` — typed global search
- `get_object(type, id)` — normalized detail record
- `resolve_guid(guid)` — GUID to virtual resource path; `registered` is false, with a warning, if the GUID only
  appears in references; `also_registered_as` names a second place in the other addon
- `dependencies(id, direction, transitive, max_depth)` — dependency closure
- `inheritance(type, id, direction, max_depth)` — ancestors or descendants
- `component_usage(component, limit, cursor)` — prefabs that have a component, own or inherited
- `find_similar_prefabs(spec, limit)` — scored Vanilla candidates
- `build_prefab_plan(spec)` — observed/inferred/manual recommendation
- `provenance(id)` — source addon/path and derivation status

## Components and inheritance

Most components of a prefab come from its parents. Every operation counts them and says where they come from:

- `get_object` of a prefab: `components` are all it has. `own_components` are named in the file itself,
  `inherited_components` lists the others by the prefab that names them, nearest first. `disabled_components` are switched
  off. `child_entity_components` only sit on entities inside the prefab and are not part of `components`.
- `component_usage`: `count` = `own_count` + `inherited_count`. Each prefab has `inherited` and, if so, `declared_in`.
  `disabled` and `child_entity` appear only when they are true. Own uses come first.
- `component_cooccurrence` and `search` count inherited components too.
- `build_prefab_plan`: `in_base` says whether the recommended base already has the component.

## Common response envelope

```json
{
  "api_version": "1.0",
  "data_version": "vanilla-1.9.0.42",
  "result": {},
  "warnings": [],
  "provenance": {
    "scope": "official-vanilla",
    "observed": true
  }
}
```

## Error model

- `INVALID_INPUT`
- `NOT_FOUND`
- `AMBIGUOUS_ID`
- `DEPTH_LIMIT`
- `DATA_INTEGRITY`
- `MODULE_UNAVAILABLE`

Ambiguous script classes return all `(name,file)` declarations and never silently
claim one is authoritative.

## Builder confidence

Confidence is an explanation aid, not probability. Every recommendation provides:

- closest observed Vanilla candidates
- scoring factors
- directly observed elements
- inferred combinations
- manually required work
- unresolved dependencies

