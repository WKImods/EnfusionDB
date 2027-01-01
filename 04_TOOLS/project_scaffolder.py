"""Offline Vanilla-derived Arma Reforger mod project scaffolder.

Writes only below 06_GENERATED_PROJECTS in the database folder. It never modifies game data,
Workbench installations, Workshop content, or existing projects.
"""
from __future__ import annotations

import json
import os
import re
import secrets
from pathlib import Path

import db_paths
import prefab_builder

ROOT = Path(db_paths.ROOT)
OUTPUT = Path(os.environ.get("ENFUSION_GENERATED_ROOT", str(ROOT / "06_GENERATED_PROJECTS")))
ARMA_REFORGER_GUID = "58D0FB3206B6F859"


def _ident(value: str, fallback="MyMod") -> str:
    value = re.sub(r"[^A-Za-z0-9_]", "", value or "")
    if not value or not value[0].isalpha():
        value = fallback + value
    return value[:48]


def scaffold(name: str, idea: str, prefix: str = "MOD_", category: str = "") -> dict:
    project = _ident(name)
    prefix = _ident(prefix, "MOD_").upper()
    if not prefix.endswith("_"):
        prefix += "_"
    feature = _ident(idea.title().replace(" ", ""), "Feature")[:32]
    out = (OUTPUT / project).resolve()
    if OUTPUT.resolve() not in out.parents:
        raise ValueError("unsafe project path")
    if out.exists():
        raise FileExistsError("project already exists: %s" % out)

    plan = prefab_builder.build(idea, {"class_name": prefix + feature})
    folders = [
        out / "Prefabs" / plan["category"].title(),
        out / "Configs" / plan["category"].title(),
        out / "Scripts" / "Game" / "Components",
        out / "Scripts" / "Game" / "Configs",
        out / "Assets" / plan["category"].title(),
        out / "UI", out / "Sounds", out / "Particles",
    ]
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)

    guid = secrets.token_hex(8).upper()
    component = prefix + feature + "Component"
    config = prefix + feature + "Config"
    gproj = (
        'GameProject {\n'
        f' ID "{project}"\n GUID "{guid}"\n TITLE "{name}"\n'
        ' Dependencies {\n'
        f'  "{ARMA_REFORGER_GUID}"\n'
        ' }\n}\n'
    )
    component_c = (
        f"class {component}Class : ScriptComponentClass\n{{\n}}\n\n"
        f"class {component} : ScriptComponent\n{{\n"
        '\t[Attribute("1", UIWidgets.CheckBox, "Enabled")]\n\tbool m_bEnabled;\n\n'
        "\toverride void OnPostInit(IEntity owner)\n\t{\n"
        "\t\tsuper.OnPostInit(owner);\n\t\tSetEventMask(owner, EntityEvent.INIT);\n\t}\n\n"
        "\toverride void EOnInit(IEntity owner)\n\t{\n"
        "\t\t// TODO: feature setup. Keep runtime logic server-authoritative where required.\n\t}\n"
        "}\n"
    )
    config_c = (
        "[BaseContainerProps(configRoot: true)]\n"
        f"class {config}\n{{\n"
        '\t[Attribute("1", UIWidgets.Auto, "Example value")]\n\tfloat m_fValue;\n'
        "}\n"
    )
    config_conf = f"{config} {{\n m_fValue 1\n}}\n"
    prefab_path = folders[0] / (prefix + feature + ".et")
    config_path = folders[1] / (prefix + feature + ".conf")
    files = {
        out / "addon.gproj": gproj,
        folders[2] / (component + ".c"): component_c,
        folders[3] / (config + ".c"): config_c,
        config_path: config_conf,
        prefab_path: plan["template_et"] + "\n",
    }
    manifest = {
        "scope": "generated-project; vanilla-derived",
        "project": project, "guid": guid, "idea": idea, "prefix": prefix,
        "dependency": {"name": "ArmaReforger", "guid": ARMA_REFORGER_GUID},
        "prefab_plan": plan,
        "wiring": {
            "prefab": str(prefab_path.relative_to(out)).replace("\\", "/"),
            "component_class": component,
            "config_class": config,
            "config": str(config_path.relative_to(out)).replace("\\", "/"),
            "status": "Scaffolded; register resources in Workbench so it assigns resource GUIDs.",
        },
    }
    readme = (
        f"# {name}\n\nGenerated offline from official Vanilla evidence.\n\n"
        "1. Add `addon.gproj` through the Workbench launcher.\n"
        "2. Open Resource Manager and register/rebuild this project.\n"
        "3. Open the generated prefab and assign custom assets/placeholders.\n"
        "4. Add the generated ScriptComponent in Prefab Editor if the selected Vanilla "
        "base does not already contain a suitable custom component slot.\n\n"
        "The scaffolder never edits the Arma Reforger installation.\n"
    )
    files[out / "README.md"] = readme
    files[out / "scaffold_manifest.json"] = json.dumps(manifest, indent=2)
    for path, content in files.items():
        path.write_text(content, encoding="utf-8")
    return {
        "ok": True, "project": project, "path": str(out), "guid": guid,
        "files": [str(p.relative_to(out)).replace("\\", "/") for p in files],
        "plan": plan, "manifest": manifest,
    }
