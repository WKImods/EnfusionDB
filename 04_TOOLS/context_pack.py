"""
context_pack.py - Context-Pack Generator (offline).

Turns a task description ("build a bolt-action sniper rifle") into ONE compact, curated
Markdown bundle an AI (Claude/Codex) can ingest in a single shot: the closest vanilla base
to inherit, the real component signature, resource placeholders, the vanilla/inferred/manual
split, condensed system-doc context, code patterns and next steps.

100% offline, Vanilla-only. Reuses prefab_builder (routing + observed evidence) and the
24 system docs under 03_DATABASE. Importable + CLI.

CLI:  python context_pack.py "APC with turret"  [--size short|medium|full]
"""
import os, re, sys
import db_paths
import prefab_builder

DOCS = db_paths.DOCS

# category -> most relevant system docs (folder names under 03_DATABASE)
DOC_MAP = {
    "weapon":   ["15_Weapons", "05_Components", "03_Prefabs"],
    "vehicle":  ["14_Vehicles", "05_Components", "03_Prefabs"],
    "building": ["03_Prefabs", "05_Components", "24_Misc"],
    "item":     ["18_Inventory", "03_Prefabs", "05_Components"],
    "clothing": ["16_Characters", "18_Inventory"],
    "prop":     ["03_Prefabs", "24_Misc"],
    "gameplay": ["23_GameplayFramework", "06_Scripts"],
}
DEFAULT_DOCS = ["03_Prefabs", "05_Components", "06_Scripts"]

SIZE_CHARS = {"short": 0, "medium": 1100, "full": 3200}

TWO_CLASS = """// two-class ScriptComponent pattern (see 05_Components)
class SCR_MyThingComponentClass : ScriptComponentClass {}

class SCR_MyThingComponent : ScriptComponent
{
    [Attribute("1", UIWidgets.Auto, "example")]
    float m_fValue;

    override void OnPostInit(IEntity owner)
    {
        super.OnPostInit(owner);
        SetEventMask(owner, EntityEvent.INIT);
    }
}"""


def _read(docname):
    p = os.path.join(DOCS, docname, "README.md")
    try:
        return open(p, "r", encoding="utf-8").read()
    except OSError:
        return ""


def _doc_excerpt(docname, size):
    text = _read(docname)
    if not text:
        return ""
    title = re.search(r"^#\s+(.+)", text, re.M)
    title = title.group(1).strip() if title else docname
    summ = re.search(r"^>\s?(.+(?:\n>.*)*)", text, re.M)
    summary = re.sub(r"\n>\s?", " ", summ.group(1)).strip() if summ else ""
    out = ["### %s\n%s" % (title, summary)]
    climit = SIZE_CHARS.get(size, 1100)
    if climit:
        how = re.search(r"##\s+How it works(.*?)(?:\n##\s|\Z)", text, re.S)
        if how:
            body = how.group(1).strip()
            if len(body) > climit:
                body = body[:climit].rsplit("\n", 1)[0] + "\n…"
            out.append("**How it works**\n" + body)
    return "\n\n".join(out)


def build_context_pack(task, size="medium"):
    plan = prefab_builder.build(task)
    cat = plan["category"]
    conf = int(plan["confidence"] * 100)
    band = ("nearly identical vanilla" if conf >= 90 else "strong vanilla similarities" if conf >= 75
            else "combination of vanilla systems" if conf >= 55 else "mostly inferred - manual work")
    L = []
    L.append("# Context Pack - %s" % task)
    L.append("\n**Category:** %s · **Confidence:** %d%% (%s) · source: 100%% official Vanilla"
             % (cat, conf, band))

    if plan.get("inherit_from"):
        chain = " ← ".join(os.path.basename(x) for x in plan["inheritance_chain"])
        L.append("\n## Start from (inherit this vanilla base)")
        L.append("`%s`  \nchain: %s  \nbase class: `%s`"
                 % (plan["closest_prefab"], chain, plan["base_class"]))

    if plan.get("required_components"):
        L.append("\n## Required components (from real vanilla usage in this family)")
        for c in plan["required_components"]:
            if not c["in_base"]:
                L.append("- Add **%s**, in %d%% of similar %s prefabs" % (c["name"], c["pct"], cat))
        L.append("- Comes with the base: " + (", ".join(c["name"] for c in plan["required_components"] if c["in_base"]) or "none"))
    if plan.get("optional_components"):
        L.append("\n_Optional:_ " + ", ".join("%s (%d%%)" % (c["name"], c["pct"])
                                               for c in plan["optional_components"][:8]))

    if plan.get("referenced_resources"):
        L.append("\n## Resources to supply (replace these vanilla examples with your own)")
        for kind, items in plan["referenced_resources"].items():
            L.append("- %s: %s" % (kind, ", ".join(os.path.basename(i) for i in items)))

    if plan.get("notes"):
        L.append("\n## Vanilla / Inferred / Manual")
        for n in plan["notes"]:
            L.append("- **%s** — %s" % (n["kind"].upper(), n["text"]))

    docs = DOC_MAP.get(cat, DEFAULT_DOCS)
    excerpts = [e for e in (_doc_excerpt(d, size) for d in docs) if e]
    if excerpts:
        L.append("\n## How it works (condensed from the vanilla system docs)")
        L.append("\n\n".join(excerpts))

    L.append("\n## Code patterns")
    L.append("```c\n%s\n```" % TWO_CLASS)
    L.append("\n**Compile-ready inheritance skeleton (Workbench assigns a new GUID):**")
    L.append("```\n%s\n```" % plan["template_et"])

    L.append("\n## Suggested next steps")
    L.append("1. In Workbench, **inherit** the base above (new GUID) — never edit vanilla.")
    L.append("2. Set your model (`.xob`) + the referenced configs/particles/animations.")
    L.append("3. Add the required components the base does not have; wire component `PivotID`s to the model's memory points.")
    L.append("4. Address the MANUAL/INFERRED items yourself (script/animate what vanilla doesn't model).")
    L.append("5. Add `RplComponent` for multiplayer; add to arsenal/loadouts as needed.")
    L.append("\n_Provenance: observed vanilla facts + labelled inferences. No mods, no network._")
    return "\n".join(L)


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # a German Windows console would stop at the first arrow
    args = sys.argv[1:]
    size = "medium"
    if "--size" in args:
        i = args.index("--size"); size = args[i + 1]; del args[i:i + 2]
    task = " ".join(args) or "assault rifle"
    print(build_context_pack(task, size))


if __name__ == "__main__":
    main()
