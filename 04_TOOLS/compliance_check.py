"""
compliance_check.py - automated Bohemia Interactive compliance self-check.

Verifies the red lines from 00_META/LEGAL/COMPLIANCE.md so a regression can't silently ship
vanilla content or a redistribution path. Read-only; exits non-zero if any check fails.

Run:  python 04_TOOLS/compliance_check.py
"""
import os, re, sys, json

ROOT = os.environ.get("ENFUSION_DB_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POLICY = os.path.join(ROOT, "00_META", "source_policy.json")
LEGAL_DIR = os.path.join(ROOT, "00_META", "LEGAL")
SERVER = os.path.join(ROOT, "05_APP", "server.py")
QUERY_API = os.path.join(ROOT, "04_TOOLS", "query_api.py")
BUILD_CMD = os.path.join(ROOT, "05_APP", "build_exe.cmd")
EXE = os.path.join(ROOT, "05_APP", "EnfusionDB.exe")

results = []  # (ok, label, detail)


def check(ok, label, detail=""):
    results.append((bool(ok), label, detail))


def read(path):
    try:
        return open(path, "r", encoding="utf-8", errors="replace").read()
    except OSError:
        return ""


# 1) policy present + correct scope (activates the app's vanilla-only guard)
pol = {}
if os.path.isfile(POLICY):
    try:
        pol = json.loads(read(POLICY))
    except ValueError:
        pol = {}
check(pol.get("scope") == "official-vanilla-only", "source_policy.json scope == official-vanilla-only",
      "found: %r" % pol.get("scope"))
rules = pol.get("rules", {})
check(rules.get("non_commercial") is True and rules.get("no_redistribution_of_extracted_content") is True
      and rules.get("no_public_hosting") is True, "policy enforces non-commercial + no-redistribution + no-hosting")

# 2) legal docs present
check(os.path.isfile(os.path.join(LEGAL_DIR, "BI_TERMS.md")), "00_META/LEGAL/BI_TERMS.md present")
check(os.path.isfile(os.path.join(LEGAL_DIR, "COMPLIANCE.md")), "00_META/LEGAL/COMPLIANCE.md present")

# 3) terms reachable via the API (single source of truth for UI + AI)
check('"terms": op_terms' in read(QUERY_API) or "'terms': op_terms" in read(QUERY_API)
      or "op_terms" in read(QUERY_API), "query_api exposes the 'terms' op")

# 4) distributable stays content-free: build bundles only index.html + code, never game content
build = read(BUILD_CMD)
add_data = re.findall(r'--add-data\s+"([^"]+)"', build)
bad_bundles = [a for a in add_data if not a.lower().split(";")[0].rstrip('"').endswith("index.html")]
check(not bad_bundles, "EXE build bundles only index.html (no vanilla content)", "extra: %s" % bad_bundles)

# 5) EXE must not embed vanilla source/content: scan bytes for a known vanilla signature
if os.path.isfile(EXE):
    try:
        blob = open(EXE, "rb").read()
    except OSError:
        blob = b""
    # signatures that only appear inside vanilla EnforceScript / prefab content, not in app code
    sigs = [b"ScriptComponentClass\n{\n}", b'"{911D6C8DC7BA2D63}', b"SCR_AICombatComponent"]
    hits = [s.decode("latin-1") for s in sigs if s in blob]
    check(not hits, "EXE contains no embedded vanilla content signatures", "hits: %s" % hits)
else:
    check(True, "EXE not built yet (skip embedded-content scan)", "no EnfusionDB.exe")

# 6) no bulk-export / archive / upload path in the server
srv = read(SERVER)
danger = []
for pat in (r"make_archive", r"zipfile", r"shutil\.copytree", r"upload", r"requests\.post", r"urllib\.request\.urlopen"):
    if re.search(pat, srv):
        danger.append(pat)
check(not danger, "server has no bulk-export / upload / outbound-network path", "matches: %s" % danger)

# 7) server binds localhost only (no public hosting)
check('"127.0.0.1"' in srv or "'127.0.0.1'" in srv, "server binds 127.0.0.1 only (no public hosting)")

# 8) read_source is size-capped (no unbounded dump)
qa = read(QUERY_API)
check("SOURCE_MAX_BYTES" in qa and "min(max_bytes, SOURCE_MAX_BYTES)" in qa,
      "ScriptViewer read_source is size-capped")

# 9) no tool opens archives or compiled files of the game
compiled = re.compile(r"(?m)^\s*(?:import|from)\s+(?:imagecodecs|lz4|zlib|zstandard)\b|\.pak[\"']")
guards = {"compliance_check.py", "verify_repo_clean.py"}  # they name the extensions to forbid them
readers = [name for folder in ("04_TOOLS", "05_APP") for name in sorted(os.listdir(os.path.join(ROOT, folder)))
           if name.endswith(".py") and name not in guards and compiled.search(read(os.path.join(ROOT, folder, name)))]
check(not readers, "no tool reads .pak archives or decodes compiled game files", "see: %s" % readers)

# 10) vanilla source text goes to an AI client only if the user turned it on
check('os.environ.get("ENFUSION_DB_SHARE_SOURCE") != "1"' in read(os.path.join(ROOT, "04_TOOLS", "mcp_server.py")),
      "MCP server sends no vanilla source text by default")

# ---- report ----
passed = sum(1 for ok, _, _ in results if ok)
print("Bohemia Interactive compliance self-check")
print("=" * 48)
for ok, label, detail in results:
    print(("  PASS  " if ok else "  FAIL  ") + label + (("   [" + detail + "]") if (detail and not ok) else ""))
print("=" * 48)
print("%d/%d checks passed" % (passed, len(results)))
sys.exit(0 if passed == len(results) else 1)
