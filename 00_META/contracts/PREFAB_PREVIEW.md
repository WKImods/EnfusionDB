# Prefab / `.et` Preview

The app shows a structural preview of every prefab, built directly from the text of its vanilla `.et` file. It shows no
pictures: textures are compiled files in a format of Bohemia Interactive, and no tool here opens them. To see a prefab, open it in the
Workbench.

## Displayed information

- root entity type
- inherited parent prefab
- components that the prefab names itself, and how many it has in total
- referenced resource types and counts
- property, block, line and nesting-depth statistics
- syntax-preserving source excerpt (up to 160 lines)
- explicit `official-vanilla-extracted` provenance

The right panel shows a compact preview. The Prefab detail view contains a full
**Preview** tab with the component structure and source excerpt.

## Safety

The backend accepts only normalized `.et` paths below
`01_RAW\extracted`. Absolute paths and `..` traversal are rejected. Preview data
is read-only and cached in memory.
