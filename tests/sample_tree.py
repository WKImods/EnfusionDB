"""Writes a tiny invented game tree. Nothing in here comes from Arma Reforger."""
from pathlib import Path

BASE = "Prefabs/Weapons/Rifles/TST_Rifle_base.et"
CHILD = "Prefabs/Weapons/Rifles/TST_Rifle_long.et"
MODEL = "Assets/TST/TST_Rifle.xob"
GRAPH = "anims/TST/TST_Rifle.agr"
SCRIPT = "scripts/Game/TST_MuzzleComponent.c"
MUZZLE_CLASS = "TST_MuzzleComponent"
BASE_GUID = "A000000000000001"
CHILD_GUID = "A000000000000002"
SPARE = "Prefabs/Weapons/Rifles/TST_Rifle_spare.et"
SPARE_GUID = "A000000000000005"
RACK = "Prefabs/Props/TST_Rack.et"
RACK_GUID = "A000000000000006"
GHOST_GUID = "A0000000000000FF"
CORE_COPY = "Configs/TST/Engine/TST_Copy.conf"
GAME_COPY = "Configs/TST/System/TST_Copy.conf"
COPY_GUID = "A000000000000007"
BONE = "w_tst_barrel"

FILES = {
    BASE: """GenericEntity {
 ID "5000000000000001"
 components {
  TST_MuzzleComponent "{5000000000000002}" {
   m_fTestSpeed 1
  }
  RplComponent "{5000000000000003}" {
  }
  RigidBody "{5000000000000004}" {
   ModelGeometry 1
  }
  TST_AIControlComponent "{5000000000000010}" {
  }
 }
}
""",
    CHILD: f"""GenericEntity : "{{{BASE_GUID}}}{BASE}" {{
 ID "5000000000000005"
 components {{
  MeshObject "{{5000000000000006}}" {{
   Object "{{A000000000000003}}{MODEL}"
  }}
  TST_SlotComponent "{{5000000000000007}}" {{
   PivotID "{BONE}"
   AnimGraph "{{A000000000000004}}{GRAPH}"
  }}
 }}
}}
""",
    # The path next to the GUID is from before a move, and the first line also names the prefab itself
    SPARE: f"""GenericEntity "{{{SPARE_GUID}}}{SPARE}" : "{{{CHILD_GUID}}}Prefabs/Old/TST_Rifle_moved.et" {{
 ID "5000000000000008"
 components {{
  RplComponent "{{5000000000000003}}" {{
   Enabled 0
  }}
 }}
}}
""",
    # No parent, but entities inside
    RACK: f"""GenericEntity {{
 ID "5000000000000009"
 components {{
  MeshObject "{{500000000000000A}}" {{
  }}
  ActionsManagerComponent "{{500000000000000B}}" {{
   additionalActions {{
    TST_TakeAction "{{500000000000000C}}" {{
     Icon "{{{GHOST_GUID}}}UI/TST/not_registered.edds"
    }}
   }}
  }}
 }}
 {{
  GenericEntity : "{{{BASE_GUID}}}{BASE}" {{
   ID "500000000000000D"
   components {{
    Hierarchy "{{500000000000000E}}" {{
    }}
    MeshObject "{{500000000000000F}}" {{
    }}
   }}
  }}
 }}
}}
""",
    SCRIPT: """class TST_MuzzleComponentClass : ScriptComponentClass
{
}

class TST_MuzzleComponent : ScriptComponent
{
	protected float m_fTestSpeed;

	void SetTestSpeed(float speed)
	{
		m_fTestSpeed = speed;
	}
}
""",
    "scripts/Game/AI/TST_AITestAgent.c": """class TST_AITestAgent : AIAgent
{
	void Think()
	{
	}
}
""",
    "AI/BehaviorTrees/TST_Idle.bt": "BehaviorTree {\n Root TST_AITestAgent {\n }\n}\n",
    "Configs/TST/TST_Rifle.conf": f'TST_RifleConfig {{\n Prefab "{{{BASE_GUID}}}{BASE}"\n}}\n',
    "Assets/TST/Data/TST_Rifle.emat": "MatPBRBasic {\n RoughnessScale 0.5\n}\n",
    "UI/layouts/TST/TST_Hud.layout": "FrameWidgetClass {\n Name \"TST_Root\"\n}\n",
}
WINDOWS_LINE_ENDINGS = {CHILD, SCRIPT, "Configs/TST/TST_Rifle.conf"}


# {path: GUID} as the Workbench has them registered
REGISTERED = {
    BASE: BASE_GUID, CHILD: CHILD_GUID, SPARE: SPARE_GUID, RACK: RACK_GUID, MODEL: "A000000000000003", GRAPH: "A000000000000004",
}
ENGINE_AND_GAME = (("core", CORE_COPY, COPY_GUID), ("ArmaReforger", GAME_COPY, COPY_GUID))


def game_files() -> dict:
    """{(addon, path): bytes} of the invented game, as the Workbench would list it."""
    files = {}
    for name, text in FILES.items():
        if name in WINDOWS_LINE_ENDINGS:
            text = text.replace("\n", "\r\n")
        files["ArmaReforger", name] = text.encode("utf-8")
    files["ArmaReforger", MODEL] = b"FORM\x00\x01" + BONE.encode() + b"\x00\x02tst_sight\x00"
    return files


def write(root: Path) -> None:
    """Only the text files, as update_db.py copies them."""
    for (_addon, name), data in game_files().items():
        if name == MODEL:
            continue
        target = root / "01_RAW" / "extracted" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def write_lists(folder: Path, files: dict) -> None:
    """The two lists the export addon writes."""
    (folder / "edb_files.tsv").write_text(
        "".join(f"{addon}\t{name}\t{len(data)}\n" for (addon, name), data in files.items()), "utf-8")
    registered = [*ENGINE_AND_GAME, *(("ArmaReforger", path, guid) for path, guid in REGISTERED.items())]
    (folder / "edb_resources.tsv").write_text(
        "".join(f"{addon}\t{path}\t{{{guid}}}{path}\n" for addon, path, guid in registered)
        + f"ArmaReforger\t{SCRIPT}\t\n", "utf-8")
