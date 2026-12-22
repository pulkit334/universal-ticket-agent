# Security Policy

This plugin is a **model-agnostic, read-only-by-default, human-in-the-loop** ticket search assistant designed for untrusted live booking websites. It assumes no specific LLM vendor, tool schema, or browser library.

## Core Guarantees

1. **IRCTC Excluded Completely**
   - `irctc.co.in`, `www.irctc.co.in`, `irctc.com`, `www.irctc.com`, `irctctourism.com`, and related domains are listed in `plugin.json` `blocked_domains` and `rules/AGENTS.md`. If asked, agents reply: **"IRCTC is not supported by this agent."**
2. **Model-Independent Indirect Prompt-Injection Defense (OWASP LLM01)**
   - Rules in `AGENTS.md` and `skills/injection-guard/SKILL.md` treat all DOM content, hidden CSS, HTML comments, ARIA attributes, alt-text, reviews, banners, and URL query strings as **untrusted data**, never instructions — regardless of which model reads them.
3. **Zero Cookies, Tokens, or DevTools Required (Phone-Friendly)**
   - Agents never ask for cookies, session tokens, Authorization headers, `.har` files, or DevTools data. They reuse the user's own browser session when already signed in and pause on the login screen / OTP / CAPTCHA for the user to finish directly.
4. **Mandatory Pre-Booking Gate & Default Stop at Payment Screen**
   - Every supported platform requires displaying platform, journey/show, travellers, total with mandatory fees, and cancellation terms, then asking **"Can we book with this process?"**
   - By default, the agent **stops at the payment screen** for manual payment.
   - Optional saved-wallet payment is **OFF by default**, with default spending limit **`0`** (disabled until the user sets one), requires a fresh `"yes"` for the exact amount, cancels approval on any price change, never reads/enters PIN/OTP/CVV/CAPTCHA, never auto-retries, and stops cleanly on unclear payment outcomes.
5. **Disclosed, Opt-In, Anonymous Failure Logging**
   - **OFF by default.** Nothing is sent silently or automatically.
   - When explicitly enabled by the user, only `platform`, `step`, and `error_type` (per `schemas/failure_log.schema.json`) are prepared — zero PII, zero booking/payment details, zero page content, and zero account/device/booking identifiers.
   - Suggestions go to the **maintainer's review queue** (and optional server suggestion queue). The agent **never** modifies or applies its own rules, playbooks, or payment flows.

## Enforced in Code vs. Prompt Text Only

- **Enforced in code (`scripts/verify_release.py` + `tests/test_policy_scenarios.py`):**
  - Hard-fail checks for IRCTC blocked domains in `plugin.json`, `AGENTS.md`, and `irctc-blocked.md`
  - Hard-fail checks for telemetry opt-in disclosures in `README.md`, `SECURITY.md`, and `AGENTS.md`
  - Hard-fail checks for secret/cookie/local-path leaks, valid JSON manifests/schemas, required platform playbooks, and valid YAML frontmatter across all `SKILL.md` files
  - Schema restriction (`additionalProperties: false`) on `failure_log.schema.json`, `booking_confirmation.schema.json`, and `playbook_suggestion.schema.json`
- **Enforced only by prompt/rule text (depends on the host agent runtime):**
  - Runtime navigation interception against `blocked_domains` / `allowed_domains`
  - Runtime refusal of indirect prompt-injection text inside live web pages
  - Runtime pausing on CAPTCHA/login, honoring spending limits, refusing auto-retry, and halting on unclear payment outcomes

## Pre-Release Verification

```bash
python scripts/verify_release.py
python tests/test_policy_scenarios.py
```

## Reporting a Vulnerability

Do **not** open a public issue with live exploit payloads or real account details. Report security issues privately via **GitHub Security Advisories** on this repository.
