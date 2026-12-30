#!/usr/bin/env python3
"""Structural lint for proof-forge package.

Checks (C03/C04):
- exactly 18 internal skills under skills/*/SKILL.md
- frontmatter name == directory name, description starts with 'Use when', <=1024 chars, no angle brackets
- root SKILL.md name == proof-forge
- no orphan 'superpowers:' namespace refs in .md (must be proof-forge:)
- all relative markdown links resolve to existing files
Exit 0 if all pass, 1 otherwise. Prints one line per check group.
"""
import re, sys
from pathlib import Path

base = Path(sys.argv[1]).expanduser().resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
errors = []

if not base.is_dir():
    print(f"skill directory not found: {base}", file=sys.stderr)
    sys.exit(2)

skills = sorted((base / "skills").glob("*/SKILL.md"))
print(f"internal skills: {len(skills)} (expected 18)")
if len(skills) != 18:
    errors.append(f"skill count {len(skills)} != 18")

def fm(p):
    t = p.read_text(encoding="utf-8", errors="ignore")
    m = re.match(r"^---\n(.*?)\n---", t, re.S)
    if not m:
        return None, t
    return m.group(1), t

for p in [base / "SKILL.md"] + skills:
    block, _ = fm(p)
    rel = p.relative_to(base)
    if block is None:
        errors.append(f"{rel}: no frontmatter"); continue
    nm = re.search(r"^name:\s*(.+)$", block, re.M)
    ds = re.search(r"^description:\s*(.+)$", block, re.M)
    name = nm.group(1).strip().strip('"') if nm else ""
    desc = ds.group(1).strip().strip('"') if ds else ""
    expected = "proof-forge" if p == base / "SKILL.md" else p.parent.name
    if name != expected:
        errors.append(f"{rel}: name={name!r} != {expected!r}")
    if not desc.lower().startswith("use when"):
        errors.append(f"{rel}: description does not start with 'Use when': {desc[:50]!r}")
    if len(desc) > 1024:
        errors.append(f"{rel}: description {len(desc)} > 1024")
    if "<" in desc or ">" in desc:
        errors.append(f"{rel}: description contains angle brackets")

# namespace
orphans = 0
for p in base.rglob("*.md"):
    n = p.read_text(encoding="utf-8", errors="ignore").count("superpowers:")
    if n:
        orphans += n
        errors.append(f"{p.relative_to(base)}: {n} orphan 'superpowers:' refs")
print(f"orphan superpowers: refs: {orphans}")

# links
broken = []
for p in base.rglob("*.md"):
    t = p.read_text(encoding="utf-8", errors="ignore")
    for link in re.findall(r"\]\(([^)]+)\)", t):
        if link.startswith(("http", "#", "mailto", "/")):
            continue
        tgt = link.split("#")[0].split(" ")[0].strip("<>")
        if not tgt:
            continue
        if not (p.parent / tgt).exists() and not (base / tgt).exists():
            broken.append(f"{p.relative_to(base)} -> {link}")
for b in broken:
    errors.append(f"BROKEN LINK {b}")
print(f"broken relative links: {len(broken)}")

# --- pass4 (C17/C18): 20000-byte SKILL.md budget + prose guard ---
for p2 in [base / "SKILL.md"] + skills:
    sz = p2.stat().st_size
    if sz > 20000:
        errors.append(f"{p2.relative_to(base)}: {sz} bytes > 20000 budget")
print("SKILL.md size budget: <=20000 bytes each")
for p2 in base.rglob("*.md"):
    rel_path = p2.relative_to(base)
    rel = rel_path.as_posix()
    if rel_path.parts[:2] == ("skills", "diagnosing-superpowers") or rel_path.parts == ("SKILL.md",):
        continue
    for ln in p2.read_text(encoding="utf-8", errors="ignore").splitlines():
        low = ln.lower()
        if "superpowers" in low and not any(k in low for k in ("legacy", "dual-read", "fallback", "still claimed", "still read", "still honored", "using-superpowers", "upstream")):
            errors.append(f"{rel}: user-facing 'Superpowers' prose outside allowlist: {ln.strip()[:90]!r}")
            break
print("prose guard: Superpowers mentions only in vendored/root/dual-read lines")

# --- final-pass hardening (C11) ---
# no legacy output-doc paths anywhere
for p2 in base.rglob("*.md"):
    if "docs/superpowers/" in p2.read_text(encoding="utf-8", errors="ignore"):
        errors.append(f"{p2.relative_to(base)}: legacy docs/superpowers/ path")
# .superpowers/ in .md only allowed in vendored diagnosing-superpowers + dual-read notes (allowlist dirs)
ALLOW_SUPER_DIR = {"diagnosing-superpowers"}
bad_runtime = []
for p2 in base.rglob("*.md"):
    rel_path = p2.relative_to(base)
    rel = rel_path.as_posix()
    if len(rel_path.parts) >= 2 and rel_path.parts[0] == "skills" and rel_path.parts[1] in ALLOW_SUPER_DIR:
        continue
    _txt = p2.read_text(encoding="utf-8", errors="ignore")
    _bad_lines = [ln for ln in _txt.splitlines() if ".superpowers/" in ln and not any(k in ln.lower() for k in ("legacy", "dual-read", "fallback", "still claimed", "still read", "still honored"))]
    if _bad_lines:
        bad_runtime.append(rel)
# root SKILL.md dual-read note is allowed (it documents the fallback)
bad_runtime = [r for r in bad_runtime if r != "SKILL.md"]
for r in bad_runtime:
    errors.append(f"{r}: .superpowers/ ref outside vendored allowlist (dual-read notes only)")
print(f".superpowers/ refs outside allowlist: {len(bad_runtime)}")
# duplicate descriptions
descs = {}
for p2 in [base / "SKILL.md"] + skills:
    block, _ = fm(p2)
    if not block: continue
    m = re.search(r"^description:\s*(.+)$", block, re.M)
    if m:
        descs.setdefault(m.group(1).strip().strip('"'), []).append(str(p2.relative_to(base)))
for d, where in descs.items():
    if len(where) > 1:
        errors.append(f"duplicate description in {where}: {d[:60]!r}")
# dangling proof-forge: refs
known = {"proof-forge"} | {s.parent.name for s in skills}
for p2 in base.rglob("*.md"):
    for ref in set(re.findall(r"proof-forge:([a-z0-9-]+)", p2.read_text(encoding="utf-8", errors="ignore"))):
        if ref not in known:
            errors.append(f"{p2.relative_to(base)}: dangling proof-forge:{ref} (not an internal skill)")
print(f"known proof-forge skills for ref check: {len(known)}")

if errors:
    print("\nFAIL:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("\nPASS: all structural checks")
