"""Build the index of bones, memory points and pivots that vanilla prefabs name.

It reads only the text of the prefabs. Models (.xob) are compiled files of the engine, no tool opens them.
Explicit parent-like properties become edges; all other associations are labelled as usage/context edges.
"""
from __future__ import annotations

import argparse
import os
import re
import sqlite3
from collections import defaultdict

import db_paths

EXTRACTED = db_paths.EXTRACTED
CATALOG = db_paths.CATALOG
OUT = db_paths.RIG_INDEX

POINT_FIELDS = {
    "PivotID", "ChildPivotID", "ParentPivotID", "BoneName", "ParentBoneName",
    "NodeName", "SlotName", "SelectionName", "JointName", "MuzzleBoneName",
    "AnimationNode", "AnimationNodeName", "TargetBoneName", "SourceBoneName",
}
FIELD_RE = re.compile(
    r'^\s*(' + "|".join(sorted(POINT_FIELDS, key=len, reverse=True)) +
    r')\s+"([^"\r\n]*)"', re.M
)
RESOURCE_RE = re.compile(r'"\{[0-9A-Fa-f]{16}\}([^"]+\.xob)"', re.I)
BLOCK_RE = re.compile(r'^\s*([A-Za-z_]\w*)\s*(?:"\{[0-9A-Fa-f]{16}\}")?\s*\{', re.M)


def classify_prefab(path: str) -> str:
    p = path.lower()
    if "/weapons/" in p:
        return "weapon"
    if "/vehicles/" in p:
        return "vehicle"
    if "/structures/" in p:
        return "building"
    return "other"


def classify_point(name: str, field: str) -> str:
    n = name.lower()
    if field in {"BoneName", "ParentBoneName", "TargetBoneName", "SourceBoneName",
                 "MuzzleBoneName", "AnimationNode", "AnimationNodeName", "JointName"}:
        return "bone"
    if n.startswith(("w_", "b_", "ik_", "door_", "wheel_", "turret_", "rotor_")):
        return "bone"
    if n.startswith(("snap_", "slot_")):
        return "snap_or_slot"
    if any(k in n for k in ("muzzle", "chamber", "eye", "light", "exhaust",
                            "seat", "cargo", "entry", "exit", "door", "window")):
        return "memory_point"
    return "pivot"


def containing_block(text: str, offset: int) -> str:
    # Nearest preceding block is useful context, not a claimed transform parent.
    block = ""
    for match in BLOCK_RE.finditer(text, 0, offset):
        block = match.group(1)
    return block


def build(out_path: str = OUT) -> dict:
    db_paths.require_catalog()
    if os.path.exists(out_path):
        os.remove(out_path)
    out = sqlite3.connect(out_path)
    out.executescript("""
    PRAGMA journal_mode=WAL;
    CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
    CREATE TABLE usages(
      prefab TEXT, category TEXT, model TEXT, name TEXT, point_type TEXT,
      field TEXT, context TEXT, line INTEGER,
      evidence TEXT, PRIMARY KEY(prefab,model,name,field,line)
    );
    CREATE TABLE edges(
      prefab TEXT, model TEXT, parent_name TEXT, child_name TEXT,
      relation TEXT, context TEXT, evidence TEXT
    );
    CREATE INDEX ix_usage_name ON usages(name);
    CREATE INDEX ix_usage_prefab ON usages(prefab);
    CREATE INDEX ix_usage_model ON usages(model);
    CREATE INDEX ix_usage_category ON usages(category);
    CREATE INDEX ix_edges_prefab ON edges(prefab);
    """)

    cat = sqlite3.connect(CATALOG)
    rows = cat.execute("SELECT path FROM prefabs ORDER BY path").fetchall()
    stats = defaultdict(int)

    for (prefab,) in rows:
        source = os.path.join(EXTRACTED, *prefab.split("/"))
        try:
            text = open(source, "r", encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        models = list(dict.fromkeys(m.group(1).replace("\\", "/") for m in RESOURCE_RE.finditer(text)))
        if not models:
            models = [""]
        points = []
        for match in FIELD_RE.finditer(text):
            name = match.group(2).strip()
            if not name:
                continue
            points.append({
                "field": match.group(1), "name": name,
                "line": text.count("\n", 0, match.start()) + 1,
                "context": containing_block(text, match.start()),
            })
        if not points:
            continue

        for model in models:
            by_context = defaultdict(dict)
            for point in points:
                out.execute(
                    "INSERT OR IGNORE INTO usages VALUES(?,?,?,?,?,?,?,?,?)",
                    (prefab, classify_prefab(prefab), model, point["name"],
                     classify_point(point["name"], point["field"]), point["field"],
                     point["context"], point["line"], "et-reference")
                )
                by_context[point["context"]][point["field"]] = point["name"]
                stats["usages"] += 1

            # Only explicit paired properties produce hierarchy/direction edges.
            pairs = (
                ("ParentPivotID", "ChildPivotID", "pivot-parent"),
                ("ParentBoneName", "BoneName", "bone-parent"),
                ("SourceBoneName", "TargetBoneName", "constraint"),
            )
            for context, fields in by_context.items():
                for parent_field, child_field, relation in pairs:
                    if fields.get(parent_field) and fields.get(child_field):
                        out.execute("INSERT INTO edges VALUES(?,?,?,?,?,?,?)",
                                    (prefab, model, fields[parent_field], fields[child_field],
                                     relation, context, "explicit-et-fields"))
                        stats["edges"] += 1

    out.execute("INSERT INTO meta VALUES('scope','official-vanilla')")
    out.execute("INSERT INTO meta VALUES('hierarchy_policy','explicit ET edges only')")
    out.execute("INSERT INTO meta VALUES('prefabs_scanned',?)", (str(len(rows)),))
    out.commit()
    stats["prefabs_with_rig_data"] = out.execute("SELECT COUNT(DISTINCT prefab) FROM usages").fetchone()[0]
    out.close()
    cat.close()
    return dict(stats)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=OUT)
    args = parser.parse_args()
    print(build(args.out))
