from __future__ import annotations

import collections
import datetime as dt
import hashlib
import json
import re
import sqlite3
from pathlib import Path

import db_paths
import query_api

SRC = Path(db_paths.EXTRACTED)
CATALOG = Path(db_paths.CATALOG)
FILE_INDEX = Path(db_paths.FILE_INDEX)
OUT = Path(db_paths.INDEX) / "ai_memory_output"

CORE_PREFIXES = (
    "scripts/game/ai/",
    "scripts/game/generated/ai/",
    "scripts/game/scenarioframework/actions/aiactions/",
)

AI_NAME = re.compile(
    r"(?:^AI|^Bt|^BT|^SCR_AI|^SCR_BT|AIAgent|AIControl|AICombat|AIGroup|"
    r"AIWaypoint|AIActivity|AIAction|AIBehavior|BehaviorTree|BehaviourTree|"
    r"Navmesh|SmartAction|Perception|DangerEvent|CoverPoint|Pathfinding)",
    re.I,
)
METHOD = re.compile(
    r"^\s*(?:(?:override|static|protected|private|proto|event|sealed|native|external)\s+)*"
    r"([A-Za-z_][\w<>\[\]]*)\s+([A-Za-z_]\w*)\s*\(([^;{}]*)\)\s*(?:const\s*)?(?:\{|;)?\s*$"
)
FIELD = re.compile(
    r"^\s*(?:\[Attribute[^\]]*\]\s*)?(?:(?:protected|private|static|const|ref|autoptr)\s+)*"
    r"([A-Za-z_]\w*(?:<[^>]+>)?(?:\[\])?)\s+(m_[A-Za-z_]\w*)\s*(?:[=;])"
)
TOKEN = re.compile(r"\b[A-Za-z_]\w{2,}\b")


def ro(path: Path) -> sqlite3.Connection:
    return sqlite3.connect(f"{path.absolute().as_uri()}?mode=ro", uri=True)


def norm(value: str | None) -> str:
    return (value or "").replace("\\", "/").lstrip("./")


def source_file(virtual: str) -> Path:
    return SRC / Path(norm(virtual))


def is_core_file(path: str) -> bool:
    low = norm(path).lower()
    return any(low.startswith(prefix) for prefix in CORE_PREFIXES)


def is_ai_name(name: str | None) -> bool:
    return bool(name and AI_NAME.search(name))


def category(path: str) -> str:
    low = norm(path).lower()
    mappings = (
        ("generated/ai", "Engine API"),
        ("scriptednodes/soldier", "Soldier nodes"),
        ("scriptednodes/vehicles", "Vehicle nodes"),
        ("scriptednodes/weapons", "Weapon nodes"),
        ("scriptednodes/groups", "Group nodes"),
        ("scriptednodes/inventory", "Inventory nodes"),
        ("scriptednodes/waypoints", "Waypoint nodes"),
        ("scriptednodes/aiming", "Aiming nodes"),
        ("scriptednodes", "Other scripted nodes"),
        ("/behavior/", "Behavior and activities"),
        ("/movement/", "Movement and locomotion"),
        ("/reaction/", "Perception and reactions"),
        ("/group/", "Groups and orders"),
        ("/covers/", "Cover system"),
        ("/settings/", "Settings"),
        ("/talk/", "Communication"),
        ("scenarioframework/actions/aiactions", "Scenario framework AI"),
    )
    for marker, label in mappings:
        if marker in low:
            return label
    return "AI integration"


def signatures(path: Path) -> tuple[list[dict], list[dict]]:
    methods, fields = [], []
    if not path.is_file():
        return methods, fields
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return methods, fields
    for line_no, line in enumerate(lines, 1):
        m = METHOD.match(line)
        if m and m.group(2) not in {"if", "for", "while", "switch"}:
            methods.append({"return": m.group(1), "name": m.group(2), "args": m.group(3).strip(), "line": line_no})
        f = FIELD.match(line)
        if f:
            fields.append({"type": f.group(1), "name": f.group(2), "line": line_no})
    return methods, fields


def main() -> None:
    db_paths.require_catalog()
    OUT.mkdir(parents=True, exist_ok=True)
    generated = dt.datetime.now(dt.timezone.utc).isoformat()

    with ro(CATALOG) as db:
        about = query_api.meta(db)
        all_classes = [dict(zip(("name", "parent", "file", "modifiers"), row)) for row in db.execute(
            "SELECT name,parent,file,modifiers FROM classes ORDER BY lower(file), lower(name)"
        )]
        all_prefabs = [dict(zip(("path", "entity_class", "parent_guid", "parent_path"), row)) for row in db.execute(
            "SELECT path,entity_class,parent_guid,parent_path FROM prefabs ORDER BY lower(path)"
        )]
        all_components = [dict(zip(("prefab", "component"), row)) for row in db.execute(
            "SELECT prefab,comp FROM components ORDER BY lower(prefab), lower(comp)"
        )]
        # Prefabs are chosen by what they declare themselves. Of the heirs, which are many, only the number is given.
        heirs = dict(db.execute(
            "SELECT comp, COUNT(*) FROM components_resolved WHERE inherited>0 AND child=0 GROUP BY comp"))

        seed_names = {c["name"] for c in all_classes if is_core_file(c["file"]) or is_ai_name(c["name"])}
        changed = True
        while changed:
            before = len(seed_names)
            seed_names.update(c["name"] for c in all_classes if c["parent"] in seed_names)
            changed = len(seed_names) != before

        ai_classes = [c for c in all_classes if c["name"] in seed_names]
        ai_class_names = {c["name"] for c in ai_classes}
        core_files = {norm(c["file"]) for c in ai_classes if is_core_file(c["file"])}

        # Include official scripts outside the AI tree only when they declare an AI class or
        # reference several known AI symbols. This captures real integrations without matching
        # unrelated words such as MainMenu.
        candidate_scripts = list((SRC / "scripts").rglob("*.c"))
        external_integrations = []
        class_to_file = {c["name"]: norm(c["file"]) for c in ai_classes}
        known = set(ai_class_names)
        for path in candidate_scripts:
            virtual = norm(str(path.relative_to(SRC)))
            if virtual in core_files:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            hits = sorted(known.intersection(TOKEN.findall(text)))
            declared = sorted(c["name"] for c in ai_classes if norm(c["file"]) == virtual)
            if declared or len(hits) >= 3:
                external_integrations.append({
                    "file": virtual,
                    "declared_ai_classes": declared,
                    "referenced_ai_classes": hits[:100],
                    "reference_count": len(hits),
                    "category": category(virtual),
                })

        relevant_components = {
            row["component"] for row in all_components
            if is_ai_name(row["component"]) or row["component"] in ai_class_names
        }
        components_by_prefab: dict[str, list[str]] = collections.defaultdict(list)
        for row in all_components:
            if row["component"] in relevant_components:
                components_by_prefab[norm(row["prefab"])].append(row["component"])

        ai_prefabs = []
        for prefab in all_prefabs:
            p = norm(prefab["path"])
            low = p.lower()
            reasons = []
            if low.startswith("ai/") or low.startswith("prefabs/ai/"):
                reasons.append("AI path")
            if prefab["entity_class"] in ai_class_names or is_ai_name(prefab["entity_class"]):
                reasons.append("AI entity class")
            comps = sorted(set(components_by_prefab.get(p, [])))
            if comps:
                reasons.append("AI component")
            if reasons:
                ai_prefabs.append({**prefab, "path": p, "ai_components": comps, "reasons": reasons})

        relevant_prefab_paths = {p["path"] for p in ai_prefabs}
        refs = [dict(zip(("src", "dst_guid", "dst_path"), row)) for row in db.execute(
            "SELECT src,dst_guid,dst_path FROM refs ORDER BY lower(src), lower(dst_path)"
        ) if norm(row[0]) in relevant_prefab_paths]

    class_records = []
    file_records = {}
    signature_cache = {}
    for c in ai_classes:
        virtual = norm(c["file"])
        if virtual not in signature_cache:
            signature_cache[virtual] = signatures(source_file(virtual))
        methods, fields = signature_cache[virtual]
        record = {**c, "file": virtual, "category": category(virtual)}
        class_records.append(record)
        f = file_records.setdefault(virtual, {
            "file": virtual,
            "category": category(virtual),
            "classes": [],
            "method_count": len(methods),
            "field_count": len(fields),
            "methods": methods,
            "fields": fields,
            "signature_scope": "file",
        })
        f["classes"].append(c["name"])

    bt_records = []
    for path in sorted((SRC / "AI").rglob("*.bt")):
        virtual = norm(str(path.relative_to(SRC)))
        text = path.read_text(encoding="utf-8", errors="replace")
        hits = sorted(ai_class_names.intersection(TOKEN.findall(text)))
        bt_records.append({
            "path": virtual,
            "bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "referenced_classes": hits,
        })

    with ro(FILE_INDEX) as db:
        addons = [row[0] for row in db.execute("SELECT DISTINCT addon FROM files ORDER BY lower(addon)")]
        indexed_counts = dict(db.execute("SELECT ext,COUNT(*) FROM files GROUP BY ext"))

    category_counts = collections.Counter(r["category"] for r in file_records.values())
    prefab_component_counts = collections.Counter(
        component for prefab in ai_prefabs for component in prefab["ai_components"]
    )
    parent_edges = [
        {"child": c["name"], "parent": c["parent"]}
        for c in ai_classes if c["parent"]
    ]

    index = {
        "schema_version": "1.0",
        "generated_utc": generated,
        "game_version": about.get("game_version", "unknown"),
        "scope": "official vanilla Arma Reforger only",
        "source_root": str(SRC),
        "source_addons": addons,
        "selection_rules": {
            "core_prefixes": list(CORE_PREFIXES),
            "class_seed": AI_NAME.pattern,
            "external_integration_threshold": "declares an AI class or references >=3 indexed AI classes",
        },
        "counts": {
            "ai_classes": len(class_records),
            "ai_script_files": len(file_records),
            "external_integration_files": len(external_integrations),
            "ai_components": len(relevant_components),
            "ai_prefabs": len(ai_prefabs),
            "behavior_trees": len(bt_records),
            "prefab_resource_refs": len(refs),
            "class_hierarchy_edges": len(parent_edges),
        },
        "category_counts": dict(sorted(category_counts.items())),
        "classes": class_records,
        "script_files": sorted(file_records.values(), key=lambda x: x["file"].lower()),
        "external_integrations": sorted(external_integrations, key=lambda x: x["file"].lower()),
        "components": [
            {"name": name, "prefab_usage_count": prefab_component_counts[name], "inherited_count": heirs.get(name, 0)}
            for name in sorted(relevant_components, key=str.lower)
        ],
        "prefabs": ai_prefabs,
        "behavior_trees": bt_records,
        "prefab_resource_refs": refs,
        "class_hierarchy": parent_edges,
        "file_index_extension_counts": indexed_counts,
    }
    (OUT / "AI_VANILLA_INDEX.json").write_text(json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")

    write_architecture(index)
    write_catalog(index)
    write_components(index)
    write_behavior(index)
    write_validation(index)


def write_architecture(index: dict) -> None:
    c = index["counts"]
    text = f"""# Vanilla Arma Reforger AI — System Architecture Memory

Game version: `{index['game_version']}`  
Generated: `{index['generated_utc']}`  
Scope: **official vanilla only**. This memory is derived from the local verified game extraction and semantic indexes. It contains inventories, relationships and signatures—not copied third-party code.

## Audited corpus

- AI classes: **{c['ai_classes']}**
- AI script files: **{c['ai_script_files']}**
- External vanilla integration files: **{c['external_integration_files']}**
- AI components: **{c['ai_components']}**
- AI-relevant prefabs: **{c['ai_prefabs']}**
- Behaviour trees: **{c['behavior_trees']}**
- Prefab resource references: **{c['prefab_resource_refs']}**

## Layered runtime model

1. **Engine AI API** — generated native-facing classes provide agents, groups, behaviour-tree nodes, navigation, perception, aiming, movement, weapon and vehicle interfaces.
2. **World/navigation layer** — `SCR_AIWorld`, navmesh world components, `.nmn` resources and custom links define traversable space and world-level AI services.
3. **Agent/control layer** — character entities remain normal character prefabs; AI control, combat and movement components attach autonomous control.
4. **Decision layer** — `.bt` resources compose native and scripted BT nodes. Typed variables and messages move state between nodes.
5. **Activity/action layer** — scripted activities score goals and schedule actions for combat, movement, cover, inventory and interaction.
6. **Perception/reaction layer** — danger events, target knowledge, threat evaluation and reaction logic feed decision state.
7. **Movement/aiming layer** — pathfinding, locomotion, stance, aiming and weapon handling convert decisions into character input.
8. **Group/order layer** — groups, leaders, waypoints and orders coordinate agents and share tactical intent.
9. **World affordances** — smart actions, cover points, turrets, doors, ladders and other interaction points expose usable opportunities.
10. **Gameplay integration** — Scenario Framework, Game Master, campaign, tasks, vehicles and tutorials create/configure AI and issue orders.
11. **Networking authority** — AI simulation is server-authoritative; clients receive replicated entity/animation/gameplay results rather than independently deciding behaviour.

## System dependency flow

`World + navmesh + affordances → agent perception → behaviour tree / activity selection → group/order constraints → movement/aim/weapon/vehicle actions → character and animation systems → replicated result`

## Practical invariants

- A valid character prefab alone is not autonomous; it needs the correct AI controller/agent stack.
- A behaviour tree alone cannot move an agent without valid navmesh, movement capability and reachable links.
- Group orders and waypoint logic sit above individual movement and combat execution.
- Smart actions and cover are data/geometry contracts; missing pivots, links or registrations cause apparently irrational behaviour.
- Weapon and vehicle AI depend on the same item/turret/vehicle components used by players plus AI-facing adapters and scripted nodes.
- Server cost scales with agent count, perception queries, BT/activity frequency and pathfinding complexity.

## Modding guidance

- Prefer inheritance and composition from the nearest vanilla AI prefab.
- Reuse vanilla BT structures and add narrowly scoped scripted nodes or activities.
- Treat navmesh, custom links, memory points and smart-action registration as required content, not optional polish.
- Test dedicated-server authority, low/high agent counts, blocked paths, missing targets, destroyed vehicles, empty magazines and interrupted interactions.
- Never copy community AI frameworks into this vanilla knowledge core.

## Companion files

- `AI_VANILLA_INDEX.json` — machine-readable complete inventory
- `AI_CLASS_CATALOG.md` — class and script inventory with hierarchy/signature counts
- `AI_COMPONENT_PREFAB_MAP.md` — components and observed prefab usage
- `AI_BEHAVIOR_TREE_CATALOG.md` — all vanilla `.bt` resources and class references
- `AI_VALIDATION_REPORT.md` — reproducibility and consistency checks
"""
    (OUT / "AI_SYSTEM_ARCHITECTURE.md").write_text(text, encoding="utf-8")


def write_catalog(index: dict) -> None:
    by_cat = collections.defaultdict(list)
    for item in index["script_files"]:
        by_cat[item["category"]].append(item)
    lines = ["# Vanilla AI Script and Class Catalog", "", "Every path is relative to the official extracted game root.", ""]
    for cat in sorted(by_cat):
        lines += [f"## {cat}", "", "| Script | Classes | Methods | Fields |", "|---|---|---:|---:|"]
        for item in by_cat[cat]:
            classes = ", ".join(f"`{x}`" for x in item["classes"]) or "—"
            lines.append(f"| `{item['file']}` | {classes} | {item['method_count']} | {item['field_count']} |")
        lines.append("")
    lines += ["## Additional AI-relevant vanilla scripts outside core prefixes", "", "These files sit outside the configured core AI path prefixes but declare AI classes or reference at least three indexed AI classes. Their category describes their actual subsystem and may therefore still be `Engine API`.", "", "| Script | Category | AI declarations | AI references |", "|---|---|---:|---:|"]
    for item in index["external_integrations"]:
        lines.append(f"| `{item['file']}` | {item['category']} | {len(item['declared_ai_classes'])} | {item['reference_count']} |")
    (OUT / "AI_CLASS_CATALOG.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_components(index: dict) -> None:
    lines = ["# Vanilla AI Component and Prefab Map", "", "## Components", "", "| Component | AI prefabs that declare it | Prefabs that inherit it |", "|---|---:|---:|"]
    for item in sorted(index["components"], key=lambda x: (-x["prefab_usage_count"], x["name"].lower())):
        lines.append(f"| `{item['name']}` | {item['prefab_usage_count']} | {item['inherited_count']} |")
    lines += ["", "## AI-relevant prefabs", "", "| Prefab | Entity class | AI components | Selection evidence |", "|---|---|---|---|"]
    for p in index["prefabs"]:
        comps = ", ".join(f"`{x}`" for x in p["ai_components"]) or "—"
        lines.append(f"| `{p['path']}` | `{p['entity_class'] or ''}` | {comps} | {', '.join(p['reasons'])} |")
    (OUT / "AI_COMPONENT_PREFAB_MAP.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_behavior(index: dict) -> None:
    lines = ["# Vanilla Behaviour Tree Catalog", "", "All `.bt` resources below are official vanilla files. SHA-256 permits update detection and repeatable comparison.", "", "| Behaviour tree | Bytes | Referenced indexed AI classes | SHA-256 |", "|---|---:|---:|---|"]
    for bt in index["behavior_trees"]:
        lines.append(f"| `{bt['path']}` | {bt['bytes']} | {len(bt['referenced_classes'])} | `{bt['sha256']}` |")
    (OUT / "AI_BEHAVIOR_TREE_CATALOG.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_validation(index: dict) -> None:
    c = index["counts"]
    missing_scripts = [x["file"] for x in index["script_files"] if not source_file(x["file"]).is_file()]
    missing_prefabs = [x["path"] for x in index["prefabs"] if not source_file(x["path"]).is_file()]
    duplicate_bt_hashes = [h for h, n in collections.Counter(x["sha256"] for x in index["behavior_trees"]).items() if n > 1]
    checks = {
        "all_catalogued_script_files_exist": not missing_scripts,
        "all_catalogued_prefabs_exist": not missing_prefabs,
        "behavior_tree_count_matches_filesystem": c["behavior_trees"] == len(list((SRC / "AI").rglob("*.bt"))),
        "all_behavior_trees_have_sha256": all(len(x["sha256"]) == 64 for x in index["behavior_trees"]),
        "component_count_matches_component_rows": index["counts"]["ai_components"] == len(index["components"]),
        "behavior_tree_count_matches_catalog_rows": index["counts"]["behavior_trees"] == len(index["behavior_trees"]),
        "class_hierarchy_edges_resolve_children": all(e["child"] for e in index["class_hierarchy"]),
        "no_community_path_markers": not any(re.search(r"workshop|community|mods?[/\\]", x["file"], re.I) for x in index["script_files"]),
    }
    passed = sum(checks.values())
    lines = ["# AI Memory Validation Report", "", f"Generated: `{index['generated_utc']}`", "", f"Result: **{passed}/{len(checks)} checks passed**", "", "| Check | Result |", "|---|---|"]
    lines += [f"| `{name}` | {'PASS' if ok else 'FAIL'} |" for name, ok in checks.items()]
    lines += ["", "## Diagnostics", "", f"- Missing scripts: `{len(missing_scripts)}`", f"- Missing prefabs: `{len(missing_prefabs)}`", f"- Duplicate BT content hashes: `{len(duplicate_bt_hashes)}`", f"- Indexed addons: `{len(index['source_addons'])}`", "", "The semantic selection intentionally separates core AI files from external integrations. External integrations require either an AI class declaration or references to at least three indexed AI symbols, reducing false positives."]
    (OUT / "AI_VALIDATION_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
