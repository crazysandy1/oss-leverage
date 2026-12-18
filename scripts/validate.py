#!/usr/bin/env python3
"""Validate the public OSS Leverage skill package without external dependencies."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "skills" / "oss-leverage" / "SKILL.md"
OPENCODE = ROOT / ".opencode" / "skills" / "oss-leverage" / "SKILL.md"

def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)

for path in (CANONICAL, OPENCODE):
    if not path.is_file():
        fail(f"Missing required skill file: {path.relative_to(ROOT)}")

canonical = CANONICAL.read_text(encoding="utf-8")
opencode = OPENCODE.read_text(encoding="utf-8")

if canonical != opencode:
    fail("Canonical and OpenCode SKILL.md copies differ.")

if not canonical.startswith("---\n"):
    fail("SKILL.md must begin with YAML frontmatter.")

frontmatter = canonical.split("---", 2)
if len(frontmatter) < 3:
    fail("SKILL.md frontmatter is not closed.")

yaml = frontmatter[1]
for key in ("name:", "description:"):
    if not re.search(rf"(?m)^{re.escape(key)}\s*\S", yaml):
        fail(f"Missing required frontmatter field: {key[:-1]}")

if not re.search(r"(?m)^name:\s*oss-leverage\s*$", yaml):
    fail("Skill name must be exactly 'oss-leverage'.")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
if "npx skills add crazysandy1/oss-leverage" not in readme:
    fail("README must document the Skills CLI GitHub install command.")

print("PASS: skill files exist, copies match, frontmatter is present, and install docs are included.")
