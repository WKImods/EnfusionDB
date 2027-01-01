"""verify_repo_clean.py — pre-push safety net (TOS compliance).

Asserts that git is tracking ONLY original work: no extracted Bohemia Interactive content, no indices
derived from it, no build artifacts, no large binaries. Run before every push:

    python 04_TOOLS/verify_repo_clean.py

Exits non-zero if anything that must not be published is staged/tracked.
"""
import os, subprocess, sys

ROOT = os.environ.get("ENFUSION_DB_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --- forbidden: paths, extensions, size ---
FORBIDDEN_PREFIX = (
    "01_RAW/", "02_INDEX/", ".update/", "old_data_", "06_GENERATED_PROJECTS/", "07_CLAUDE_AI_PROJECT/", "00_META/backups/",
)
ALLOW = {"02_INDEX/.gitkeep"}  # keep the empty folder placeholder only
FORBIDDEN_SUBSTR = ("/__pycache__/", "/_archive/", "/build_tmp/", "/preview_cache/", "/thumbs/")
FORBIDDEN_EXT = {
    ".pak", ".edds", ".xob", ".anm", ".agr", ".asi", ".ntile", ".ttile", ".acp", ".pso", ".wav",
    ".exe", ".db", ".sqlite", ".pyc",
    # rendered previews / thumbnails of vanilla content (derived — never publish)
    ".png", ".jpg", ".jpeg", ".tga", ".dds", ".bmp", ".gif",
}
# derived AI inventory / caches that live inside otherwise-shipped folders
FORBIDDEN_EXACTish = ("03_DATABASE/17_AI/Memory/", )  # only .md here are allowed; json/ps1/cmd are not
MAX_BYTES = 5 * 1024 * 1024  # 5 MB — no tracked file should be this large

def git_tracked():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("ERROR: not a git repo yet (or git not found). Run `git init` + `git add -A` first.")
        sys.exit(2)
    return [l.strip().replace("\\", "/") for l in out.stdout.splitlines() if l.strip()]

def main():
    tracked = git_tracked()
    if not tracked:
        print("No files staged/tracked yet. Run `git add -A` first.")
        sys.exit(2)
    violations = []
    total = 0
    for rel in tracked:
        low = rel.lower()
        ext = os.path.splitext(low)[1]
        full = os.path.join(ROOT, rel)
        size = os.path.getsize(full) if os.path.isfile(full) else 0
        total += size
        if rel in ALLOW:
            continue
        if rel.startswith(FORBIDDEN_PREFIX):
            violations.append((rel, "forbidden folder (extracted content / generated / backup)"))
        elif any(s in "/" + rel for s in FORBIDDEN_SUBSTR):
            violations.append((rel, "forbidden subfolder (cache/archive/build)"))
        elif ext in FORBIDDEN_EXT:
            violations.append((rel, f"forbidden extension {ext} (vanilla asset / index / artifact)"))
        elif rel.startswith(FORBIDDEN_EXACTish[0]) and ext not in (".md",):
            violations.append((rel, "only .md is allowed under 17_AI/Memory (derived data excluded)"))
        elif size > MAX_BYTES:
            violations.append((rel, f"too large ({size//1024} KB > 5 MB) — review before publishing"))

    print("=" * 62)
    print(f"Repo cleanliness check — {len(tracked)} tracked files, {total/1024/1024:.2f} MB total")
    print("=" * 62)
    if violations:
        print(f"FAIL — {len(violations)} file(s) must NOT be published:")
        for rel, why in violations[:80]:
            print(f"  ✗ {rel}  —  {why}")
        print("\nFix the .gitignore / `git rm --cached <file>` and re-run. DO NOT push until this passes.")
        sys.exit(1)
    print("PASS - only original tools + docs + app are tracked. Safe to push.")

if __name__ == "__main__":
    main()
