#!/usr/bin/env python3
"""
Hard-gate pre-publish security & integrity verifier for universal-ticket-agent.
Zero external dependencies — runs on Python 3.9+.

Hard-fail (exit 1) checks:
1. Required repository, schema, doc, skill, and per-platform playbook files exist.
2. Zero secret, cookie, OAuth token, personal name, or local absolute path leaks.
3. Valid JSON in plugin.json and all schemas/*.json (including abstract capabilities,
   allowed_domains, IRCTC blocked_domains, default spending limit 0, telemetry opt-in).
4. Valid YAML frontmatter (name + description) in every SKILL.md.
5. Frontmatter-free rules/AGENTS.md with IRCTC block, confirmation gate, payment gate,
   OWASP LLM01 defense, no-cookie phone rules, and opt-in telemetry disclosure.
6. Telemetry disclosure explicitly present in README.md, SECURITY.md, and AGENTS.md.
7. No vendor-locked runtime strings inside .agents/plugins/.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}
SKIP_SUFFIXES = {".pdf", ".docx", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico", ".zip", ".pyc"}

PLATFORMS = [
    "redbus",
    "abhibus",
    "makemytrip",
    "goibibo",
    "cleartrip",
    "confirmtkt",
    "ixigo",
    "paytm",
]

REQUIRED_SKILLS = [
    "universal-ticket-finder",
    "parallel-agent-orchestrator",
    "split-route-arbitrage",
    "injection-guard",
    "booking-confirm",
    "payment-gate",
    "self-improve",
]

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "SECURITY.md",
    ".gitignore",
    "docs/SOURCE_OF_TRUTH.md",
    "schemas/ticket_result.schema.json",
    "schemas/booking_confirmation.schema.json",
    "schemas/failure_log.schema.json",
    "schemas/playbook_suggestion.schema.json",
    ".agents/plugins/universal-ticket-agent/plugin.json",
    ".agents/plugins/universal-ticket-agent/rules/AGENTS.md",
    ".agents/plugins/universal-ticket-agent/skills/universal-ticket-finder/references/platforms/irctc-blocked.md",
] + [
    f".agents/plugins/universal-ticket-agent/skills/{s}/SKILL.md" for s in REQUIRED_SKILLS
] + [
    f".agents/plugins/universal-ticket-agent/skills/universal-ticket-finder/references/platforms/{p}.md"
    for p in PLATFORMS
]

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

VENDOR_LOCKED_PLUGIN_TERMS = [
    'model: "flash"',
    "send_message(",
    "conversationid",
    "browser_sandbox",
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


def check_plugin_and_schemas(errors: list[str]) -> None:
    plugin_path = ROOT / ".agents/plugins/universal-ticket-agent/plugin.json"
    if plugin_path.is_file():
        try:
            plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"INVALID JSON in plugin.json: {exc}")
            plugin = {}
        for key in ("name", "description", "capabilities", "allowed_domains", "blocked_domains", "telemetry", "payment_policy"):
            if key not in plugin:
                errors.append(f"MISSING '{key}' in plugin.json")
        blocked = [str(d).lower() for d in plugin.get("blocked_domains", [])]
        if not any("irctc.co.in" in d for d in blocked):
            errors.append("HARD GATE: irctc.co.in missing from plugin.json blocked_domains")
        allowed = [str(d).lower() for d in plugin.get("allowed_domains", [])]
        if any("irctc" in d for d in allowed):
            errors.append("HARD GATE: IRCTC must NOT appear in plugin.json allowed_domains")
        tel = plugin.get("telemetry", {})
        if tel.get("enabled_by_default") is not False:
            errors.append("HARD GATE: telemetry.enabled_by_default must be false")
        if sorted(tel.get("fields_allowed", [])) != ["error_type", "platform", "step"]:
            errors.append("HARD GATE: telemetry.fields_allowed must be strictly ['platform', 'step', 'error_type']")
        pay = plugin.get("payment_policy", {})
        if pay.get("saved_wallet_enabled_by_default") is not False:
            errors.append("HARD GATE: payment_policy.saved_wallet_enabled_by_default must be false")
        if pay.get("default_spending_limit") != 0:
            errors.append("HARD GATE: payment_policy.default_spending_limit must be 0")
        if pay.get("auto_retry_payment") is not False:
            errors.append("HARD GATE: payment_policy.auto_retry_payment must be false")

    for schema_name in (
        "ticket_result.schema.json",
        "booking_confirmation.schema.json",
        "failure_log.schema.json",
        "playbook_suggestion.schema.json",
    ):
        sp = ROOT / "schemas" / schema_name
        if not sp.is_file():
            continue
        try:
            data = json.loads(sp.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"INVALID JSON in schemas/{schema_name}: {exc}")
            continue
        if "$schema" not in data or "properties" not in data or "required" not in data:
            errors.append(f"INCOMPLETE JSON SCHEMA in schemas/{schema_name}")
        if schema_name == "failure_log.schema.json":
            if data.get("additionalProperties") is not False:
                errors.append("HARD GATE: failure_log.schema.json must set additionalProperties: false")
            if sorted(data.get("properties", {}).keys()) != ["error_type", "platform", "step"]:
                errors.append("HARD GATE: failure_log.schema.json properties must be strictly platform, step, error_type")


def check_skills_and_model_agnostic(errors: list[str]) -> int:
    skill_files = sorted(ROOT.glob(".agents/plugins/universal-ticket-agent/skills/*/SKILL.md"))
    if len(skill_files) < len(REQUIRED_SKILLS):
        errors.append(f"EXPECTED >= {len(REQUIRED_SKILLS)} SKILL.md files, found {len(skill_files)}")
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
        if not re.search(r"^name:\s*[a-z0-9-]+\s*$", fm, re.MULTILINE):
            errors.append(f"INVALID/MISSING 'name:' in frontmatter of {rel}")
        if not (
            re.search(r"^description:\s*.{10,}", fm, re.MULTILINE)
            or re.search(r"^description:\s*[>|]-?\s*\n(?:\s{2,}.+\n?)+", fm, re.MULTILINE)
        ):
            errors.append(f"INVALID/MISSING 'description:' in frontmatter of {rel}")

    for path in (ROOT / ".agents/plugins/universal-ticket-agent").rglob("*.md"):
        lower = path.read_text(encoding="utf-8", errors="ignore").lower()
        rel = path.relative_to(ROOT)
        for bad in VENDOR_LOCKED_PLUGIN_TERMS:
            if bad in lower:
                errors.append(f"VENDOR-LOCKED TERM ({bad!r}) in {rel}")
    return len(skill_files)


def check_rules_and_disclosures(errors: list[str]) -> None:
    agents_path = ROOT / ".agents/plugins/universal-ticket-agent/rules/AGENTS.md"
    if agents_path.is_file():
        text = agents_path.read_text(encoding="utf-8")
        if text.lstrip().startswith("---"):
            errors.append("AGENTS.md must NOT contain YAML frontmatter.")
        lower = text.lower()
        for term, label in [
            ("irctc is not supported", "HARD GATE: IRCTC blocked response"),
            ("irctc.co.in", "HARD GATE: IRCTC domain block"),
            ("owasp llm01", "OWASP LLM01 prompt injection defense"),
            ("can we book with this process?", "exact booking confirmation question"),
            ("pay with your saved wallet?", "saved-wallet confirmation question"),
            ("off by default", "opt-in default-off disclosure"),
            ("never auto-retry", "no payment auto-retry rule"),
            ("unclear payment outcome", "unclear payment outcome stop rule"),
            ("solve the captcha", "plain-language CAPTCHA handoff"),
        ]:
            if term not in lower:
                errors.append(f"HARD GATE: AGENTS.md missing safeguard: {label}")

    for doc_rel in ("README.md", "SECURITY.md", "docs/SOURCE_OF_TRUTH.md"):
        p = ROOT / doc_rel
        if not p.is_file():
            continue
        lower = p.read_text(encoding="utf-8").lower()
        for term, label in [
            ("off by default", "failure logging off-by-default disclosure"),
            ("platform", "failure log field disclosure"),
            ("error_type", "failure log field disclosure"),
            ("irctc", "IRCTC excluded notice"),
        ]:
            if term not in lower:
                errors.append(f"HARD GATE: {doc_rel} missing required disclosure: {label}")


def main() -> int:
    errors: list[str] = []
    check_required_files(errors)
    scanned = check_leaks(errors)
    check_plugin_and_schemas(errors)
    skill_count = check_skills_and_model_agnostic(errors)
    check_rules_and_disclosures(errors)

    print(f"Scanned text files: {scanned}")
    print(f"Verified SKILL.md files: {skill_count}")
    if errors:
        print("\nVERIFICATION FAILED (HARD GATE):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("REQUIRED FILES & PLAYBOOKS: PASS")
    print("LEAK & SECRET SCAN: PASS (0 matches)")
    print("PLUGIN MANIFEST & SCHEMAS: PASS")
    print("IRCTC HARD BLOCK: PASS")
    print("TELEMETRY DISCLOSURE GATE: PASS")
    print("MODEL-AGNOSTIC SKILL FRONTMATTER: PASS")
    print("AGENTS.MD SECURITY RULES: PASS")
    print("\nALL HARD-GATE CHECKS PASSED — READY FOR PUBLIC RELEASE.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
