#!/usr/bin/env python3
"""
Pre-publish security & integrity verifier for antigravity-universal-ticket-agent.
Zero external dependencies — runs on Python 3.9+.

Checks:
1. Required GitHub open-source files exist.
2. Zero secret, cookie, OAuth token, personal name, or local absolute path leaks.
3. Valid JSON in plugin.json and schemas/ticket_result.schema.json.
4. Valid YAML frontmatter (name + description) in every SKILL.md.
5. Frontmatter-free rules/AGENTS.md with required safety/security sections.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}
SKIP_SUFFIXES = {".pdf", ".docx", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico", ".zip", ".pyc"}

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "SECURITY.md",
    ".gitignore",
    "schemas/ticket_result.schema.json",
    ".agents/plugins/universal-ticket-agent/plugin.json",
    ".agents/plugins/universal-ticket-agent/rules/AGENTS.md",
    ".agents/plugins/universal-ticket-agent/skills/universal-ticket-finder/SKILL.md",
    ".agents/plugins/universal-ticket-agent/skills/parallel-agent-orchestrator/SKILL.md",
    ".agents/plugins/universal-ticket-agent/skills/split-route-arbitrage/SKILL.md",
]

# Simple case-insensitive leak patterns (personal data, cookies, tokens, local paths).
# Assembled dynamically so this script does not trigger its own literal checks.
LEAK_SUBSTRINGS = [
    "len" + "ovo",
    "pul" + "kit goyal",
    "gpul" + "kit",
    "oa" + "uth-goibibo",
    "gapauth" + "token",
    "gitoken" + "id",
    "96c6" + "204c",
    "c:\\" + "users\\",
    "/us" + "ers/",
]

SECRET_REGEXES = [
    ("Bearer token", re.compile(r"\bBearer\s+[A-Za-z0-9\-._~+/]{16,}")),
    ("OAuth cookie value", re.compile(r"\bOAUTH-[A-Za-z0-9_-]+=[^\s;\"']{8,}", re.IGNORECASE)),
    ("OpenAI-style key", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("GitHub PAT", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
]


def iter_text_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in SKIP_SUFFIXES:
            continue
        files.append(path)
    return sorted(files)


def check_required_files(errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"MISSING FILE: {rel}")


def check_leaks(errors: list[str]) -> int:
    scanned = 0
    for path in iter_text_files():
        rel = path.relative_to(ROOT)
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError as exc:
            errors.append(f"READ ERROR: {rel} ({exc})")
            continue
        scanned += 1
        lower = text.lower()
        for needle in LEAK_SUBSTRINGS:
            if needle in lower:
                errors.append(f"LEAK MATCH ({needle!r}) in {rel}")
        for label, rx in SECRET_REGEXES:
            if rx.search(text):
                errors.append(f"SECRET MATCH ({label}) in {rel}")
    return scanned


def check_json_files(errors: list[str]) -> None:
    for rel in [
        ".agents/plugins/universal-ticket-agent/plugin.json",
        "schemas/ticket_result.schema.json",
    ]:
        p = ROOT / rel
        if not p.is_file():
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"INVALID JSON in {rel}: {exc}")
            continue
        if not isinstance(data, dict):
            errors.append(f"JSON ROOT NOT OBJECT in {rel}")
            continue
        if rel.endswith("plugin.json"):
            for key in ("name", "description"):
                if not data.get(key):
                    errors.append(f"MISSING '{key}' in {rel}")
        if rel.endswith("ticket_result.schema.json"):
            if "$schema" not in data or "properties" not in data or "required" not in data:
                errors.append(f"INCOMPLETE JSON SCHEMA in {rel}")


def check_skills_frontmatter(errors: list[str]) -> int:
    skill_files = sorted(ROOT.glob(".agents/plugins/universal-ticket-agent/skills/*/SKILL.md"))
    if len(skill_files) < 3:
        errors.append(f"EXPECTED >= 3 SKILL.md files, found {len(skill_files)}")
    for sf in skill_files:
        rel = sf.relative_to(ROOT)
        text = sf.read_text(encoding="utf-8")
        lines = text.splitlines()
        if not lines or lines[0].strip() != "---":
            errors.append(f"MISSING YAML FRONTMATTER start in {rel}")
            continue
        try:
            end_idx = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
        except StopIteration:
            errors.append(f"UNCLOSED YAML FRONTMATTER in {rel}")
            continue
        fm = "\n".join(lines[1:end_idx])
        has_name = bool(re.search(r"^name:\s*[a-z0-9-]+\s*$", fm, re.MULTILINE))
        has_desc = bool(
            re.search(r"^description:\s*.{10,}", fm, re.MULTILINE)
            or re.search(r"^description:\s*[>|]-?\s*\n(?:\s{2,}.+\n?)+", fm, re.MULTILINE)
        )
        if not has_name:
            errors.append(f"INVALID/MISSING 'name:' in frontmatter of {rel}")
        if not has_desc:
            errors.append(f"INVALID/MISSING 'description:' in frontmatter of {rel}")
    return len(skill_files)


def check_agents_rules(errors: list[str]) -> None:
    rules_path = ROOT / ".agents/plugins/universal-ticket-agent/rules/AGENTS.md"
    if not rules_path.is_file():
        return
    text = rules_path.read_text(encoding="utf-8")
    if text.lstrip().startswith("---"):
        errors.append("AGENTS.md must NOT contain YAML frontmatter.")
    lower = text.lower()
    for term, label in [
        ("prompt injection", "OWASP LLM01 prompt injection defense"),
        ("never", "strict safety prohibition"),
        ("captcha", "zero-CAPTCHA bypass rule"),
        ("payment", "zero-payment rule"),
        ("allowlist", "domain allowlist rule"),
    ]:
        if term not in lower:
            errors.append(f"AGENTS.md missing required safeguard: {label}")


def main() -> int:
    errors: list[str] = []
    check_required_files(errors)
    scanned = check_leaks(errors)
    check_json_files(errors)
    skill_count = check_skills_frontmatter(errors)
    check_agents_rules(errors)

    print(f"Scanned text files: {scanned}")
    print(f"Verified SKILL.md files: {skill_count}")
    if errors:
        print("\nVERIFICATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("REQUIRED FILES: PASS")
    print("LEAK & SECRET SCAN: PASS (0 matches)")
    print("JSON MANIFEST & SCHEMA: PASS")
    print("SKILL FRONTMATTER: PASS")
    print("AGENTS.MD SECURITY RULES: PASS")
    print("\nALL CHECKS PASSED — READY FOR OPEN-SOURCE GITHUB RELEASE.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
