"""
prefab_builder.py - Intelligent, 100% offline Prefab Builder & Assistant.

Given a described object (category + type + params), it searches the LOCAL vanilla catalog
for the closest vanilla implementations and assembles a recommended prefab template:
best base prefab to inherit, required/optional components (derived from what real vanilla
prefabs of that family actually use), referenced-resource placeholders, folder/naming,
a compile-ready inheritance skeleton, a confidence rating, and a vanilla/inferred/manual
breakdown. No internet, no external models - pure catalog.db.

CLI:  python prefab_builder.py "bolt-action sniper rifle"
      python prefab_builder.py --json "APC"
Importable: build(text, params=None) -> dict
"""
import sqlite3, re, json, sys, os

import db_paths

DB = db_paths.CATALOG
RIG_DB = db_paths.RIG_INDEX

# Intent -> observed implementation signals. A signal only scores a candidate when the
# component/name is actually present in the Vanilla catalog; it is never emitted as fact
# merely because the user asked for it.
CAPABILITIES = {
    "inventory": (["inventory", "cargo", "storage", "capacity"], ["Inventory", "Storage", "Cargo"]),
    "crew": (["crew", "seat", "seats", "passenger", "compartment"], ["Compartment", "Occupant"]),
    "turret": (["turret", "cannon", "mounted gun", "weapon station"], ["Turret", "Weapon", "Muzzle"]),
    "tracked": (["track", "tracked", "tank"], ["Track", "Tank", "VehicleController"]),
    "wheeled": (["wheel", "wheeled", "car", "truck", "apc"], ["Wheel", "Wheeled", "VehicleController"]),
    "flight": (["helicopter", "rotor", "aircraft", "uav", "drone"], ["Helicopter", "Rotor", "Flight"]),
    "water": (["boat", "ship", "watercraft", "naval"], ["Boat", "Water", "Buoy"]),
    "damage": (["damage", "destructible", "armored", "armoured"], ["Damage", "HitZone", "Destruction"]),
    "doors": (["door", "doors", "enterable"], ["Door", "Animation", "ActionsManager"]),
    "optic": (["optic", "scope", "sight", "sniper"], ["Sights", "AttachmentSlot"]),
    "magazine": (["magazine", "capacity", "tube", "belt"], ["Magazine", "Muzzle", "Weapon"]),
    "manual_cycle": (["pump", "bolt-action", "bolt action", "lever action"], ["Pump", "Bolt", "Cycle"]),
    "continuous_effect": (["flamethrower", "continuous", "beam"], ["Particle", "Effect", "Damage"]),
    "interaction": (["interactive", "usable", "switch", "trigger"], ["ActionsManager", "UserAction"]),
    "navigation": (["ai navigation", "navmesh", "enterable", "interior"], ["Navmesh", "NavLink", "Navigation"]),
}
CAP_MIN_EVIDENCE = {"manual_cycle": 1, "water": 2, "continuous_effect": 2, "tracked": 2}

UNSUPPORTED = {
    "water": "No matching Vanilla watercraft simulation evidence was found; buoyancy and propulsion need manual engineering.",
    "continuous_effect": "Continuous projected damage is not a standard Vanilla firearm behavior.",
    "manual_cycle": "A requested manual weapon cycle is only safe when a matching Vanilla animation/config chain is found.",
}

# --- routing taxonomy: keyword -> vanilla family. Data-driven derivation does the rest. ---
# anchor = base confidence; notes flag inferred (I=combined) / manual (M=code needed).
ROUTES = [
 # weapons
 dict(k=["assault rifle","rifle","carbine","ak","m16","battle rifle"], cat="weapon",
      pat=["Prefabs/Weapons/Rifles/"], prefer=["Rifle_M16A2_base","Rifle_AK74_base"], anchor=0.90, notes=[]),
 dict(k=["marksman","dmr","sniper","precision","bolt-action","bolt action"], cat="weapon",
      pat=["Prefabs/Weapons/Rifles/"], prefer=["Rifle_SVD_base","Rifle_M21_base"], anchor=0.75,
      notes=[("Vanilla marksman rifles (SVD, M21) are semi-auto; a true bolt-action cycle is not modelled - use a single-shot fire mode and script/animate the manual bolt cycle.","manual")]),
 dict(k=["pistol","handgun","sidearm"], cat="weapon",
      pat=["Prefabs/Weapons/Handguns/"], prefer=["Handgun_M9_base","Handgun_PM_base"], anchor=0.85, notes=[]),
 dict(k=["revolver"], cat="weapon", pat=["Prefabs/Weapons/Handguns/"], prefer=["Handgun_M9_base"], anchor=0.55,
      notes=[("No revolver in vanilla - base on a handgun; the cylinder/per-round reload must be scripted & animated.","manual")]),
 dict(k=["shotgun","pump action","pump-action"], cat="weapon", pat=["Prefabs/Weapons/Rifles/"], prefer=["Rifle_M16A2_base"], anchor=0.55,
      notes=[("No shotgun in vanilla - nearest is a rifle. Pump-action cycling and a tube magazine (per-shell reload) are not modelled and must be scripted.","manual"),
             ("Pellet spread: use a shotshell ammo config with multiple projectiles / spread (infer from Ammo_Bullet_Base).","inferred")]),
 dict(k=["smg","submachine"], cat="weapon", pat=["Prefabs/Weapons/Rifles/"], prefer=["Rifle_AKS74U_base"], anchor=0.65,
      notes=[("No dedicated SMG base - a compact carbine (AKS74U) is the closest; adjust caliber/fire-rate configs.","inferred")]),
 dict(k=["machine gun","machinegun","lmg","mg"], cat="weapon", pat=["Prefabs/Weapons/"], prefer=["Rifle_AK74_long_base"], anchor=0.6,
      notes=[("Belt-fed MG behaviour (box/belt, sustained fire) may need config tuning; base on a long rifle or launcher family.","inferred")]),
 dict(k=["launcher","rocket","rpg","at weapon","anti-tank"], cat="weapon",
      pat=["Prefabs/Weapons/Launchers/"], prefer=["Launcher_RPG7_base","Launcher_M72A3_base"], anchor=0.85, notes=[]),
 dict(k=["anti-material","anti materiel","amr",".50 rifle"], cat="weapon", pat=["Prefabs/Weapons/Rifles/"], prefer=["Rifle_SVD_base"], anchor=0.4,
      notes=[("No AMR in vanilla - base on a marksman rifle; heavy caliber, penetration and recoil configs are inferred.","inferred")]),
 dict(k=["flamethrower"], cat="weapon", pat=["Prefabs/Weapons/"], prefer=["Launcher_RPG7_base"], anchor=0.3,
      notes=[("No flamethrower in vanilla. Structure is heavily inferred: weapon shell + a continuous particle stream (Particles) + custom damage-over-time script. Most work is manual.","manual")]),
 # vehicles
 dict(k=["car","civilian vehicle","sedan","jeep","light vehicle","quad"], cat="vehicle",
      pat=["Prefabs/Vehicles/"], prefer=[], anchor=0.8, notes=[]),
 dict(k=["truck","transport","lorry"], cat="vehicle", pat=["Prefabs/Vehicles/"], prefer=[], anchor=0.8, notes=[]),
 dict(k=["apc","ifv","armored","armoured","tank","btr","tracked"], cat="vehicle", pat=["Prefabs/Vehicles/"], prefer=["Wheeled_APC_Base"], anchor=0.7,
      notes=[("Heavy armour: reuse the wheeled/compartment systems; a fully tracked drivetrain needs the tracked simulation setup (infer from vehicle sim configs).","inferred")]),
 dict(k=["helicopter","heli","rotor","aircraft","plane"], cat="vehicle", pat=["Prefabs/Vehicles/"], prefer=["Helicopter_Base"], anchor=0.8, notes=[]),
 dict(k=["boat","ship","watercraft","naval"], cat="vehicle", pat=["Prefabs/Vehicles/"], prefer=[], anchor=0.4,
      notes=[("Limited/again no true boat sim in vanilla - buoyancy & water handling are largely inferred/manual.","manual")]),
 dict(k=["uav","drone"], cat="vehicle", pat=["Prefabs/Vehicles/"], prefer=[], anchor=0.4,
      notes=[("No UAV in vanilla - combine an air vehicle base with remote-control scripting (manual).","manual")]),
 dict(k=["static weapon","emplacement","cannon","turret gun"], cat="weapon", pat=["Prefabs/Weapons/"], prefer=["Cannon_base"], anchor=0.6, notes=[]),
 # structures / buildings
 dict(k=["house","building","warehouse","factory","hangar","office","hospital","barn","shed"], cat="building",
      pat=["Prefabs/Structures/"], prefer=["Building_Base"], anchor=0.75, notes=[]),
 dict(k=["bunker","fortification","military building"], cat="building", pat=["Prefabs/Structures/"], prefer=["Building_Base"], anchor=0.65,
      notes=[("Interior/enterable fortifications: confirm firegeometry, navmesh links and door/window setup.","inferred")]),
 dict(k=["ruin","destroyed building"], cat="building", pat=["Prefabs/Structures/"], prefer=["BuildingRuin_base"], anchor=0.75, notes=[]),
 # items / equipment
 dict(k=["magazine","mag","clip"], cat="item", pat=["Prefabs/Weapons/"], prefer=[], anchor=0.85,
      notes=[("Base on an existing magazine prefab of matching caliber; set capacity & ammo type in its config.","vanilla")]),
 dict(k=["ammo","ammunition","cartridge","round","shell"], cat="item", pat=["Prefabs/Weapons/Core/"], prefer=["Ammo_Bullet_Base"], anchor=0.85, notes=[]),
 dict(k=["backpack","rucksack"], cat="clothing", pat=["Prefabs/Items/","Prefabs/Characters/"], prefer=["Backpack_Base"], anchor=0.85, notes=[]),
 dict(k=["vest","plate carrier","chest rig"], cat="clothing", pat=["Prefabs/Characters/"], prefer=["Vest_Base","VestArmored_Base"], anchor=0.85, notes=[]),
 dict(k=["helmet","headgear","cap","hat"], cat="clothing", pat=["Prefabs/Characters/"], prefer=["Headgear_Helmet_Base","Headgear_Base"], anchor=0.85, notes=[]),
 dict(k=["uniform","clothing","jacket","shirt","fatigues"], cat="clothing", pat=["Prefabs/Characters/"], prefer=["Uniform_Base"], anchor=0.85, notes=[]),
 dict(k=["medical","bandage","medkit","first aid","tourniquet","morphine"], cat="item", pat=["Prefabs/Items/"], prefer=["Item_Base"], anchor=0.7,
      notes=[("Base on a consumable item; wire the medical effect via the consumable/health system configs.","inferred")]),
 dict(k=["explosive","mine","charge","grenade","c4","ied"], cat="item", pat=["Prefabs/Weapons/Core/"], prefer=["Explosives_base","ExplosiveCharge_base"], anchor=0.8, notes=[]),
 dict(k=["furniture","decoration","prop","clutter","barrel","crate"], cat="prop", pat=["Prefabs/Props/"], prefer=["Destructible_Props_Base"], anchor=0.8, notes=[]),
 dict(k=["trigger","gameplay object","interactive","usable","switch","button"], cat="gameplay", pat=["Prefabs/Systems/","Prefabs/Props/"], prefer=[], anchor=0.5,
      notes=[("Interactive/gameplay objects: base on a prop and drive behaviour via ActionsManagerComponent + a custom ScriptComponent (mostly manual).","manual")]),
]

GENERIC = dict(k=[], cat="prop", pat=["Prefabs/Props/"], prefer=["Destructible_Props_Base"], anchor=0.4,
               notes=[("No close family matched - defaulting to a generic prop. Refine the request or pick a base manually.","inferred")])

STOP = set("a an the with for of to and or bolt action pump gauge mm cal caliber round rounds capacity".split())


def _con():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; return c


def _tokens(s):
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", s)
    return [w for w in re.split(r"[^a-z0-9]+", s.lower()) if w and w not in STOP]


def resolve_route(text):
    tl = text.lower()
    best, score = None, 0
    for r in ROUTES:
        s = sum(len(k) for k in r["k"] if k in tl)          # longer keyword match wins
        if s > score:
            best, score = r, s
    return best or GENERIC


def candidates(con, patterns, limit=25000):
    rows = []
    for p in patterns:
        rows += con.execute(
            "SELECT path, entity_class, parent_path FROM prefabs WHERE path LIKE ? LIMIT ?",
            (p + "%", limit)).fetchall()
    return rows


def requested_capabilities(text, params):
    hay = (text + " " + " ".join("%s %s" % item for item in params.items())).lower()
    return [name for name, (words, _) in CAPABILITIES.items() if any(w in hay for w in words)]


def component_set(con, prefab):
    """What the prefab really has: own and inherited components, without the ones that are switched off."""
    return {r["comp"] for r in con.execute(
        "SELECT comp FROM components_resolved WHERE prefab=? AND child=0 AND disabled=0", (prefab,))}


def capability_evidence(components, capability):
    hints = CAPABILITIES[capability][1]
    return sorted(c for c in components if any(h.lower() in c.lower() for h in hints))


def rank_candidates(con, cands, tokens, capabilities, prefer, category="", limit=8):
    prefer_l = [p.lower() for p in prefer]
    wanted = set(tokens)
    def cheap(row):
        path = row["path"].lower()
        overlap = len(set(_tokens(path)) & wanted)
        preferred = any(os.path.basename(path).lower().startswith(p) for p in prefer_l)
        penalty = (8 if category == "building" and "/buildingparts/" in path else 0)
        if category == "building" and ("/furniture/" in path or "/dst/" in path or
                                       re.search(r"_(wall|pillar|window|door|stairs?)(_|\.et)", path)):
            penalty += 8
        penalty += (8 if category == "vehicle" and "/vehparts/" in path else 0)
        penalty += (8 if category == "weapon" and "/attachments/" in path else 0)
        return overlap * 6 + (4 if preferred else 0) + (1 if "_base.et" in path else 0) - penalty
    # Expensive component evidence is evaluated only for the strongest lexical Vanilla
    # candidates, while the broad scan still covers the complete family.
    cands = sorted(cands, key=cheap, reverse=True)[:600]
    ranked = []
    for row in cands:
        path = row["path"]
        name_tokens = set(_tokens(os.path.basename(path)))
        comps = component_set(con, path)
        cap_hits = {cap: capability_evidence(comps, cap) for cap in capabilities}
        token_hits = sorted(name_tokens & set(tokens))
        preferred = any(os.path.basename(path).lower().startswith(p) for p in prefer_l)
        base_bonus = 1.5 if re.search(r"_base\.et$", path, re.I) else 0
        score = len(token_hits) * 6 + sum(2 + min(len(v), 2) for v in cap_hits.values() if v)
        score += 4 if preferred else 0
        score += base_bonus
        # Requests describe whole objects. Do not promote a door, wheel, cargo section or
        # attachment to the primary inheritance base merely because its filename matches
        # one requested feature.
        pl = path.lower()
        if category == "building" and "/buildingparts/" in pl:
            score -= 8
        if category == "building" and ("/furniture/" in pl or "/dst/" in pl or
                                       re.search(r"_(wall|pillar|window|door|stairs?)(_|\.et)", pl)):
            score -= 8
        if category == "vehicle" and "/vehparts/" in pl:
            score -= 8
        if category == "weapon" and "/attachments/" in pl:
            score -= 8
        ranked.append({
            "path": path, "entity_class": row["entity_class"], "parent_path": row["parent_path"],
            "score": round(score, 2), "token_hits": token_hits,
            "capability_hits": {k: v for k, v in cap_hits.items() if v},
            "components": comps, "preferred": preferred,
        })
    ranked.sort(key=lambda x: (-x["score"], len(x["path"]), x["path"]))
    return ranked[:limit]


def analog_strategies(ranked, capabilities):
    """Select evidence-bearing analogs for different roles instead of one magical base."""
    roles = []
    if ranked:
        roles.append({"role": "structural_base", **{k: ranked[0][k] for k in
                     ("path", "score", "token_hits", "capability_hits")}})
    used = {ranked[0]["path"]} if ranked else set()
    for cap in capabilities:
        best = next((r for r in ranked if cap in r["capability_hits"] and r["path"] not in used), None)
        if best:
            roles.append({"role": cap, "path": best["path"], "score": best["score"],
                          "token_hits": best["token_hits"],
                          "capability_hits": {cap: best["capability_hits"][cap]}})
            used.add(best["path"])
    return roles


def lexical_analog(con, cands, tokens, capabilities, category):
    wanted = set(tokens)
    def score(row):
        path = row["path"].lower()
        value = len(set(_tokens(path)) & wanted) * 6
        if re.search(r"_base\.et$", path, re.I):
            value += 1
        if "/core/" in path:
            value -= 4
        if category == "building" and "/buildingparts/" in path:
            value -= 10
        if category == "building" and ("/furniture/" in path or "/dst/" in path or
                                       re.search(r"_(wall|pillar|window|door|stairs?)(_|\.et)", path)):
            value -= 8
        if category == "vehicle" and "/vehparts/" in path:
            value -= 10
        if category == "weapon" and "/attachments/" in path:
            value -= 10
        return value
    if not cands:
        return None
    row = max(cands, key=score)
    comps = component_set(con, row["path"])
    return {
        "path": row["path"], "entity_class": row["entity_class"],
        "parent_path": row["parent_path"], "score": score(row),
        "token_hits": sorted(set(_tokens(row["path"])) & wanted),
        "capability_hits": {cap: hits for cap in capabilities
                            if (hits := capability_evidence(comps, cap))},
    }


def bone_memory_plan(prefab, category, limit=80):
    if not prefab or not os.path.exists(RIG_DB):
        return {"available": False, "points": [], "edges": [],
                "note": "Rig index not built yet"}
    con = sqlite3.connect(RIG_DB); con.row_factory = sqlite3.Row
    points = [dict(r) for r in con.execute(
        "SELECT name,point_type,field,context,model,evidence,line "
        "FROM usages WHERE prefab=? ORDER BY point_type,name LIMIT ?",
        (prefab, limit))]
    edges = [dict(r) for r in con.execute(
        "SELECT parent_name,child_name,relation,context,evidence FROM edges WHERE prefab=? LIMIT ?",
        (prefab, limit))]
    # If the chosen child has no local points, inherited Vanilla ancestors remain useful.
    origin = prefab
    if not points:
        cat = _con()
        cur, seen = prefab, set()
        while cur and cur not in seen and not points:
            seen.add(cur)
            row = cat.execute("SELECT parent_path FROM prefabs WHERE path=?", (cur,)).fetchone()
            cur = row["parent_path"] if row else ""
            if cur:
                points = [dict(r) for r in con.execute(
                    "SELECT name,point_type,field,context,model,evidence,line "
                    "FROM usages WHERE prefab=? ORDER BY point_type,name LIMIT ?",
                    (cur, limit))]
                if points:
                    origin = cur
        cat.close()
    con.close()
    return {
        "available": bool(points), "origin_prefab": origin, "category": category,
        "points": points, "edges": edges,
        "hierarchy_policy": "Only explicit ET parent/child fields are hierarchy.",
    }


def pick_base(con, cands, prefer, tokens):
    # 1) explicit prefer hints
    byname = {os.path.basename(r["path"]): r for r in cands}
    for pref in prefer:
        for name, r in byname.items():
            if name.lower().startswith(pref.lower()):
                return r, "prefer"
    # 2) a "_base"/"_Base" prefab scored by token overlap with request
    def score(r):
        toks = set(_tokens(os.path.basename(r["path"])))
        return len(toks & set(tokens)) + (1 if re.search(r"_base\.et$", r["path"], re.I) else 0)
    scored = sorted(cands, key=score, reverse=True)
    return (scored[0], "closest") if scored else (None, None)


def common_components(con, patterns):
    cnt, total = {}, 0
    seen = set()
    for p in patterns:
        for r in con.execute(
            "SELECT comp, prefab FROM components_resolved WHERE prefab LIKE ? AND child=0 AND disabled=0", (p + "%",)):
            key = (r["prefab"], r["comp"])
            if key in seen:
                continue
            seen.add(key); cnt[r["comp"]] = cnt.get(r["comp"], 0) + 1
    prefabs = set(k[0] for k in seen)
    total = len(prefabs) or 1
    ranked = sorted(cnt.items(), key=lambda x: -x[1])
    req = [(c, n) for c, n in ranked if n / total >= 0.45]
    if len(req) < 4:                       # broad/diverse category: use its top components as the signature
        req = ranked[:6]
    reqset = set(c for c, _ in req)
    opt = [(c, n) for c, n in ranked if c not in reqset and n / total >= 0.10][:12]
    return req, opt, total


def resources_of(con, path):
    out = {}
    for r in con.execute("SELECT DISTINCT dst_path FROM refs WHERE src=? AND dst_path!=''", (path,)):
        ext = os.path.splitext(r["dst_path"])[1].lower()
        out.setdefault(ext, []).append(r["dst_path"])
    return out


def guid_of(con, path):
    r = con.execute("SELECT guid FROM guids WHERE path=? LIMIT 1", (path,)).fetchone()
    return r["guid"] if r else None


def importance_of(con, kind, ident):
    r = con.execute("SELECT importance,complexity FROM tags WHERE kind=? AND id=? LIMIT 1", (kind, ident)).fetchone()
    return (r["importance"], r["complexity"]) if r else (None, None)


RES_LABEL = {".xob": "model", ".edds": "texture", ".emat": "material", ".ptc": "particle/effect",
             ".conf": "config", ".wav": "sound", ".acp": "audio config", ".asi": "animation",
             ".anm": "animation", ".agr": "animation graph", ".ct": "component template",
             ".layout": "UI layout", ".et": "prefab"}


def build(text, params=None):
    params = params or {}
    con = _con()
    route = resolve_route(text)
    toks = _tokens(text) + _tokens(" ".join(str(v) for v in params.values()))
    caps = requested_capabilities(text, params)
    cands = candidates(con, route["pat"])
    ranked = rank_candidates(con, cands, toks, caps, route["prefer"], route["cat"], limit=12)
    base_rank = ranked[0] if ranked else None
    analog_rank = lexical_analog(con, cands, toks, caps, route["cat"])
    base = ({"path": base_rank["path"], "entity_class": base_rank["entity_class"],
             "parent_path": base_rank["parent_path"]} if base_rank else None)
    how = "evidence-ranked" if base else None
    # Component signatures are derived from the best analog cohort, not an entire broad
    # folder such as all 522 vehicle prefabs.
    cohort_paths = [r["path"] for r in ranked[:8]]
    if cohort_paths:
        marks = ",".join("?" for _ in cohort_paths)
        counts = con.execute(
            "SELECT comp,COUNT(*) n FROM components_resolved WHERE prefab IN (%s) AND child=0 AND disabled=0 "
            "GROUP BY comp ORDER BY n DESC,comp" % marks, cohort_paths).fetchall()
        total = len(cohort_paths)
        req = [(r["comp"], r["n"]) for r in counts if r["n"] / total >= .50]
        opt = [(r["comp"], r["n"]) for r in counts if .20 <= r["n"] / total < .50][:16]
    else:
        req, opt, total = common_components(con, route["pat"])
    base_guid = guid_of(con, base["path"]) if base else None
    in_base = component_set(con, base["path"]) if base else set()
    req.sort(key=lambda c: c[0] in in_base)  # what is still missing comes first
    opt.sort(key=lambda c: c[0] in in_base)
    # inheritance chain root
    chain, seen = [], set()
    p = base["path"] if base else ""
    while p and p not in seen:
        seen.add(p); chain.append(p)
        row = con.execute("SELECT parent_path FROM prefabs WHERE path=?", (p,)).fetchone()
        p = row["parent_path"] if row else ""
    root_base = chain[-1] if chain else None
    resources = resources_of(con, base["path"]) if base else {}
    imp, cx = importance_of(con, "prefab", base["path"]) if base else (None, None)

    # Confidence is evidence-decomposed. Unsupported requested behavior is a hard penalty.
    supported_caps = sorted({
        cap for cap in caps
        if any(len(r["capability_hits"].get(cap, [])) >= CAP_MIN_EVIDENCE.get(cap, 1)
               for r in ranked[:5])
    })
    missing_caps = [cap for cap in caps if cap not in supported_caps]
    token_coverage = (len(set(analog_rank["token_hits"])) / max(1, len(set(toks)))) if analog_rank else 0
    capability_coverage = ((len(caps) - len(missing_caps)) / len(caps)) if caps else 1.0
    conf = route["anchor"] * .35 + token_coverage * .25 + capability_coverage * .40
    manual = sum(1 for _, k in route["notes"] if k == "manual")
    conf = max(0.15, conf - 0.08 * manual - 0.12 * len(missing_caps))
    if not base:
        conf = min(conf, 0.35)
    conf = min(conf, .96)
    notes = list(route["notes"])
    for cap in missing_caps:
        notes.append((UNSUPPORTED.get(
            cap, "No Vanilla component evidence was found for requested capability '%s'." % cap),
            "manual"))
    contradictions = []
    tl = text.lower()
    if "tube" in tl and base and "rifle" in base["path"].lower():
        contradictions.append("Selected rifle analog uses detachable-magazine architecture; tube feeding/per-shell reload must replace that behavior.")
    if "ship" in tl and base and "/core/" in base["path"].lower():
        contradictions.append("The structural base is only a generic vehicle-part analog, not a navigable ship implementation.")

    # naming suggestion
    cls = params.get("class_name") or ("SCR_" + re.sub(r"[^A-Za-z0-9]", "", text.title())[:24] or "SCR_NewPrefab")
    cat_dir = {"weapon": "Weapons", "vehicle": "Vehicles", "building": "Structures",
               "item": "Items", "clothing": "Characters/Equipment", "prop": "Props",
               "gameplay": "Systems"}.get(route["cat"], "Custom")

    result = {
        "request": text, "params": params, "category": route["cat"],
        "confidence": round(conf, 2),
        "closest_prefab": base["path"] if base else None,
        "closest_vanilla_analog": analog_rank["path"] if analog_rank else None,
        "match_method": how,
        "base_class": base["entity_class"] if base else "GenericEntity",
        "inherit_from": {"path": base["path"], "guid": base_guid} if base else None,
        "root_base": root_base,
        "inheritance_chain": chain,
        "base_importance": imp, "base_complexity": cx,
        "required_components": [{"name": c, "used_by": n, "pct": round(100 * n / total), "in_base": c in in_base} for c, n in req],
        "optional_components": [{"name": c, "used_by": n, "pct": round(100 * n / total), "in_base": c in in_base} for c, n in opt],
        "family_size": total,
        "referenced_resources": {RES_LABEL.get(k, k[1:] or "file"): v[:6] for k, v in sorted(resources.items())},
        "notes": [{"text": t, "kind": k} for t, k in notes],
        "requested_capabilities": caps,
        "supported_capabilities": supported_caps,
        "missing_capabilities": missing_caps,
        "contradictions": contradictions,
        "confidence_breakdown": {
            "route_prior": round(route["anchor"], 2),
            "token_coverage": round(token_coverage, 2),
            "capability_coverage": round(capability_coverage, 2),
            "manual_penalties": manual + len(missing_caps),
        },
        "candidate_strategies": analog_strategies(ranked, caps),
        "candidate_rankings": [
            {k: r[k] for k in ("path", "score", "token_hits", "capability_hits")}
            for r in ranked
        ],
        "suggested_class_name": cls,
        "suggested_path": "Prefabs/%s/%s.et" % (cat_dir, cls),
        "folder_structure": [
            "MyMod/Prefabs/%s/          # the .et prefab" % cat_dir,
            "MyMod/Assets/%s/           # your model (.xob), materials, textures" % cat_dir,
            "MyMod/scripts/Game/%s/     # any custom ScriptComponent (.c)" % cat_dir,
        ],
    }
    if (analog_rank and base and analog_rank["path"] != base["path"]):
        result["candidate_strategies"].insert(1, {
            "role": "closest_object_analog", "path": analog_rank["path"],
            "score": analog_rank["score"], "token_hits": analog_rank["token_hits"],
            "capability_hits": analog_rank["capability_hits"],
        })
    result["bone_memory_plan"] = bone_memory_plan(
        base["path"] if base else None, route["cat"])
    result["template_et"] = render_skeleton(result)
    result["report_md"] = render_report(result)
    con.close()
    return result


def render_skeleton(r):
    b = r.get("inherit_from")
    lines = []
    if b and b["guid"]:
        lines.append("// Compile-ready: inherits the vanilla base below (Workbench assigns this child a NEW GUID).")
        missing = [c for c in r["required_components"] if not c["in_base"]]
        lines.append("// The base already brings %d of the %d required components. Override one only to change it."
                     % (len(r["required_components"]) - len(missing), len(r["required_components"])))
        lines.append('%s : "{%s}%s" {' % (r["base_class"], b["guid"], b["path"]))
        lines.append("  components {")
        for c in missing:
            lines.append('    // add %s   // in %d%% of similar prefabs' % (c["name"], c["pct"]))
        lines.append("  }")
        lines.append("}")
    else:
        lines.append("// No vanilla base resolved - start from a GenericEntity and add components manually.")
        lines.append("GenericEntity { components {")
        for c in r["required_components"]:
            lines.append("    // " + c["name"])
        lines.append("} }")
    return "\n".join(lines)


def render_report(r):
    L = []
    conf = int(r["confidence"] * 100)
    band = ("Nearly identical vanilla implementation" if conf >= 90 else
            "Strong vanilla similarities" if conf >= 75 else
            "Combination of vanilla systems" if conf >= 55 else
            "Mostly inferred - significant manual work")
    L.append("# Prefab Builder - %s" % r["request"])
    L.append("\n**Confidence: %d%%** - %s" % (conf, band))
    L.append("**Category:** %s  |  **Base class:** %s" % (r["category"], r["base_class"]))
    if r["closest_prefab"]:
        L.append("\n## Closest vanilla prefab (inherit this)")
        L.append("`%s`  (importance: %s, complexity: %s)" % (r["closest_prefab"], r["base_importance"], r["base_complexity"]))
        L.append("Inheritance chain: " + " -> ".join(os.path.basename(x) for x in r["inheritance_chain"]))
    L.append("\n## Required components (present in >=45%% of the %d-prefab %s family)" % (r["family_size"], r["category"]))
    for c in r["required_components"]:
        L.append("- **%s** - %d%% of family%s" % (c["name"], c["pct"], ", comes with the base" if c["in_base"] else ""))
    if r["optional_components"]:
        L.append("\n## Optional components")
        for c in r["optional_components"][:12]:
            L.append("- %s (%d%%)" % (c["name"], c["pct"]))
    if r["referenced_resources"]:
        L.append("\n## Referenced resources (replace with your own - PLACEHOLDERS)")
        for kind, items in r["referenced_resources"].items():
            L.append("- %s: %s" % (kind, ", ".join(os.path.basename(i) for i in items)))
    if r["notes"]:
        L.append("\n## Vanilla / Inferred / Manual")
        for n in r["notes"]:
            tag = {"vanilla": "VANILLA", "inferred": "INFERRED", "manual": "MANUAL"}[n["kind"]]
            L.append("- [%s] %s" % (tag, n["text"]))
    L.append("\n## Suggested naming & folders")
    L.append("- class/prefab: `%s` -> `%s`" % (r["suggested_class_name"], r["suggested_path"]))
    for f in r["folder_structure"]:
        L.append("  - `%s`" % f)
    L.append("\n## Compile-ready skeleton (.et)")
    L.append("```\n%s\n```" % r["template_et"])
    return "\n".join(L)


def main():
    args = sys.argv[1:]
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    text = " ".join(args) or "assault rifle"
    r = build(text)
    print(json.dumps(r, indent=2) if as_json else r["report_md"])


if __name__ == "__main__":
    main()
