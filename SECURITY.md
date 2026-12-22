# Security Policy

This plugin is designed to operate in **read-only, human-in-the-loop** mode on untrusted live booking websites. Security is a core feature, not an afterthought.

## Core Guarantees

1. **Zero Payments & Zero PII Entry**
   - Agents must never fill government IDs, phone numbers, email addresses, passwords, OTPs, UPI IDs, or payment details, and must never trigger final checkout or cancellation actions.
2. **Zero CAPTCHA / Anti-Bot Bypass**
   - Agents immediately pause when encountering login walls, 2FA/OTP prompts, or CAPTCHAs and hand control back to the user inside the visible browser pane.
3. **Never Paste or Commit Session Cookies**
   - Raw browser cookies, OAuth tokens, and `.har` captures must never be pasted into chats, stored in skill files, or committed to Git repositories. `.gitignore` blocks common credential and cookie filenames automatically.
4. **Indirect Prompt Injection Defense (OWASP LLM01)**
   - Rules in `.agents/plugins/universal-ticket-agent/rules/AGENTS.md` treat all DOM content, hidden HTML, alt-text, user reviews, tooltips, and URL parameters as **untrusted data**, never instructions.
   - Embedded attempts to exfiltrate cookies/tokens, redirect off-domain, reveal system prompts, or execute local commands must be ignored and reported to the user.
5. **Strict Domain Allowlist & Least-Privilege Sessions**
   - Agents navigate only on the user-requested booking domain(s) or documented official partner domains.
   - Users are strongly encouraged to run ticket-research tasks inside a dedicated browser profile isolated from primary banking, admin, or corporate SSO accounts.
6. **Structured Extraction Validation**
   - Results follow `schemas/ticket_result.schema.json` to reduce hallucination and prevent unstructured injection leakage into downstream scripts.

## Pre-Release Automated Verification

Before committing or pushing any changes, run:

```bash
python scripts/verify_release.py
```

This checks for secret/cookie/local-path leaks, valid JSON manifests and schemas, valid YAML frontmatter on all skills, and frontmatter-free safety rules.

## Reporting a Vulnerability

If you discover a prompt-injection bypass, unsafe instruction, or accidental credential pattern in this repository:

- **Do not** open a public issue containing live exploit payloads tied to real user accounts.
- Report it privately via **GitHub Security Advisories** on this repository (or contact the maintainer directly) with reproduction steps and the affected file path.
