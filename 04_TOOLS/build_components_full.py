"""
build_components_full.py - which components every prefab really has, with the inherited ones.

Writes one table to catalog.db:

  components_resolved(prefab, comp, inherited, declared_in, child, disabled)
    inherited    0 = the prefab names the component itself, otherwise how many parents up it comes from
    declared_in  the nearest prefab in the chain that names it, so the place where its settings are
    child        1 = not on the prefab itself, only on an entity inside it
    disabled     1 = switched off with "Enabled 0"

A component is what stands directly in a block `components { }`. Everything else that looks the same
(`ClassName "{GUID}"`) is an action, attribute or setting of a component.

Read-only on the extracted tree. Rerunnable (drops+rebuilds its table only).
"""
import os, re, sqlite3, time

import db_paths

EXTRACTED = db_paths.EXTRACTED
DB = db_paths.CATALOG

STRING = re.compile(r'"(?:\\.|[^"\\])*"')
COMPONENT = re.compile(r'([A-Za-z_]\w*)\s+"\{([0-9A-Fa-f]{16})\}"')
ENABLED = re.compile(r'Enabled\s+([01])\b')
COMPONENTS, ENTITIES, OTHER = "components", "entities inside the prefab", ""


def components_in(text):
    """{(class, instance GUID, child): None, or 0/1 if the prefab sets Enabled}"""
    found, blocks, entities = {}, [], 0
    for line in text.splitlines():
        line = line.strip()
        block = OTHER
        if blocks and blocks[-1] == COMPONENTS:
            match = COMPONENT.match(line)
            if match:
                block = (match.group(1), match.group(2).upper(), int(entities > 0))
                found.setdefault(block, None)
        elif blocks and isinstance(blocks[-1], tuple):
            match = ENABLED.match(line)
            if match:
                found[blocks[-1]] = int(match.group(1))
        code = STRING.sub("", line)
        if code.startswith("components") and code[10:].strip() == "{":
            block = COMPONENTS
        elif code == "{":
            block = ENTITIES
        for char in code:
            if char == "{":
                blocks.append(block)
                entities += block == ENTITIES
                block = OTHER
            elif char == "}" and blocks:
                entities -= blocks.pop() == ENTITIES
    return found


def chain_of(path, parent):
    chain = []
    while path and path not in chain:
        chain.append(path)
        path = parent.get(path, "")
    return chain


def resolve(chain, own):
    """{component class: (inherited, declared_in, child, disabled)} for the first prefab of the chain"""
    instances = {}  # an instance keeps its GUID in every prefab that changes it
    for path in reversed(chain):
        for instance, enabled in own.get(path, {}).items():
            before = instances.get(instance, (path, 1))[1]
            instances[instance] = (path, before if enabled is None else enabled)
    by_class = {}
    for (comp, _guid, child), (path, enabled) in instances.items():
        by_class.setdefault(comp, {}).setdefault(child, []).append((chain.index(path), enabled))
    result = {}
    for comp, places in by_class.items():
        child = min(places)  # one on the prefab itself counts more than one on an entity inside
        nearest = min(distance for distance, _enabled in places[child])
        result[comp] = (nearest, chain[nearest], child, int(not any(enabled for _distance, enabled in places[child])))
    return result


def main():
    db_paths.require_catalog()
    con = sqlite3.connect(DB)
    t0 = time.time()
    parent = dict(con.execute("SELECT path, parent_path FROM prefabs"))
    own = {}
    for path in parent:
        with open(os.path.join(EXTRACTED, *path.split("/")), encoding="utf-8", errors="replace") as file:
            own[path] = components_in(file.read())

    con.execute("DROP TABLE IF EXISTS components_all")  # of earlier versions
    con.execute("DROP TABLE IF EXISTS components_resolved")
    con.execute("CREATE TABLE components_resolved(prefab TEXT, comp TEXT, inherited INTEGER, "
                "declared_in TEXT, child INTEGER, disabled INTEGER)")
    con.executemany("INSERT INTO components_resolved VALUES(?,?,?,?,?,?)",
                    ((path, comp, *place) for path in parent for comp, place in resolve(chain_of(path, parent), own).items()))
    con.execute("CREATE INDEX ix_cr_c ON components_resolved(comp)")
    con.execute("CREATE INDEX ix_cr_p ON components_resolved(prefab)")
    con.commit()
    rows, classes = con.execute("SELECT COUNT(*), COUNT(DISTINCT comp) FROM components_resolved").fetchone()
    print("components_resolved: %d rows, %d component classes in %d prefabs (%.1fs)" % (rows, classes, len(parent), time.time() - t0))
    con.close()


if __name__ == "__main__":
    main()
