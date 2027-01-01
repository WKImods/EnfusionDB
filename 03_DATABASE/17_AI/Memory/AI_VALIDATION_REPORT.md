# AI Memory Validation Report

Generated: `2027-01-01T06:59:48.697431+00:00`

Result: **8/8 checks passed**

| Check | Result |
|---|---|
| `all_catalogued_script_files_exist` | PASS |
| `all_catalogued_prefabs_exist` | PASS |
| `behavior_tree_count_matches_filesystem` | PASS |
| `all_behavior_trees_have_sha256` | PASS |
| `component_count_matches_component_rows` | PASS |
| `behavior_tree_count_matches_catalog_rows` | PASS |
| `class_hierarchy_edges_resolve_children` | PASS |
| `no_community_path_markers` | PASS |

## Diagnostics

- Missing scripts: `0`
- Missing prefabs: `0`
- Duplicate BT content hashes: `0`
- Indexed addons: `2`

The semantic selection intentionally separates core AI files from external integrations. External integrations require either an AI class declaration or references to at least three indexed AI symbols, reducing false positives.
