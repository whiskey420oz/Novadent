#!/usr/bin/env python3
"""Small standard-library validator for the Universal Dev template."""
from pathlib import Path
import hashlib, json, re, sys
ROOT = Path(__file__).resolve().parent.parent
required = ["AGENTS.md", "README.md", "opencode.json", "SECURITY.md", "CONTRIBUTING.md", ".cursor/rules/orchestration.mdc", ".github/pull_request_template.md", ".orchestration/README.md", ".orchestration/RULES.md", ".orchestration/ARCHITECTURE.md", ".orchestration/TODO.md", ".orchestration/skills-lock.json", ".orchestration/docs/skills-registry.md"]
errors=[]
for p in required:
    if not (ROOT/p).exists(): errors.append(f"missing: {p}")
try:
    json.loads((ROOT/"opencode.json").read_text(encoding="utf-8-sig"))
    lock=json.loads((ROOT/".orchestration/skills-lock.json").read_text(encoding="utf-8-sig"))
except Exception as exc: errors.append(f"invalid JSON: {exc}"); lock={}
if "alwaysApply: true" not in (ROOT/".cursor/rules/orchestration.mdc").read_text(encoding="utf-8-sig"): errors.append("Cursor shim is not always-on")
for skill in (ROOT/".orchestration/skills").glob("*/SKILL.md"):
    text=skill.read_text(encoding="utf-8-sig"); name=skill.parent.name; entry=lock.get("skills",{}).get(name)
    if not re.search(r"^name:\s*\S+", text, re.M): errors.append(f"missing frontmatter: {skill}")
    if not entry: errors.append(f"unlocked skill: {name}"); continue
    digest=hashlib.sha256(skill.read_bytes()).hexdigest()
    if entry.get("sha256") != digest: errors.append(f"hash mismatch: {name}")
if errors:
    print("FAIL"); print("\n".join(f"- {e}" for e in errors)); sys.exit(1)
print("OK: Universal Dev template structure and skill hashes are valid")

