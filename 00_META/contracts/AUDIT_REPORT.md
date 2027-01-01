# Enfusion Vanilla Database — Foundation Audit

> **Historic, state of 31 July 2026.** The open point of this audit, the origin of the extraction tools, is settled: the
> `.pak` tools listed below were removed, and `update_db.py` now lets the official Workbench copy the files. Current
> checks: `04_TOOLS/db_integrity_check.py` and `04_TOOLS/compliance_check.py`. Current tables:
> [`INDEX_SCHEMA.md`](INDEX_SCHEMA.md).

Audit date: 2026-07-31  
Scope: `D:\EnfusionDB`  
Policy: official Arma Reforger, Arma Reforger Tools, Experimental Tools and
Enfusion Workbench content only.

## Result

The indexed data corpus is derived from exactly 16 PAK files below the official
Steam installation:

- `Arma Reforger\addons\core\`
- `Arma Reforger\addons\data\`

No indexed PAK originates from the user addon, Workshop or community directories.

## Verified counts

| Dataset | Rows |
|---|---:|
| PAK file records | 222,536 |
| GUID mappings | 47,926 |
| Dependency edges | 206,153 |
| Prefabs | 19,422 |
| Component-use edges | 21,609 |
| Parsed script-class declarations | 9,004 |
| Classification tags | 28,974 |

Integrity checks:

- duplicate `(pak,path)` records: 0
- duplicate prefab paths: 0
- unresolved prefab parents: 0
- unresolved resource-reference paths: 0
- orphan prefab/class tags: 0
- `RHS` path matches: 0
- `Noctura` path matches: 0

The 18 repeated script-class names are declarations/examples present in official
Vanilla scripts and generated API material. Consumers must treat `(name,file)` as
the declaration identity and expose ambiguity instead of silently selecting one.

Names containing `Workshop`, `Community` or `Modded` occur inside the official
Vanilla PAKs. They describe built-in engine/UI functionality and do not prove
community-source contamination.

## Provenance exception

The original `04_TOOLS` PAK reader chain contains explicit attribution to the
third-party PakInspector Kaitai specification. The old rebuild command also
includes the user's installed-addon directory. These tools are not acceptable as
part of the strict Vanilla core and must be quarantined:

- `pak.ksy`
- `PAK-FORMAT.md`
- `pak_reader.py`
- `pak_index.py`
- `extract_all.py`
- `build_index.cmd`
- `data\README.md`

The indexed payload remains official Vanilla data because every recorded source
PAK is under the official Steam install. Reproducibility nevertheless remains
provisional until extraction is replaced by an official-tools-only pipeline.

## Status

**Data purity: PASS**  
**Referential integrity: PASS with class-name ambiguity warning**  
**Tool provenance: FAIL until quarantine/replacement is complete**  
**Overall foundation gate: CONDITIONAL PASS**

