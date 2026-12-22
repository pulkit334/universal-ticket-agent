---
name: self-improve
description: >-
  Manages disclosed, opt-in, strictly anonymous failure logging ({platform, step,
  error_type}) and generates reviewable playbook improvement suggestions for the
  maintainer and optional web server queue without ever auto-applying changes.
---

# Self-Improvement & Disclosed Anonymous Failure Logging

## Disclosure & Opt-In Notice (Required)
> **Notice:** Anonymous failure logging is **OFF by default**. Nothing is sent unless you explicitly switch it on. If enabled, ONLY three fields are prepared: `platform`, `step`, and `error_type`. No personal details, booking details, payment info, page content, cookies, or account/device/booking identifiers are ever included. Logs go only to the maintainer's review queue (and optional configured suggestion server).

## 1. Strict Failure Log Format
Every failure log must match `schemas/failure_log.schema.json` (`additionalProperties: false`):

```json
{
  "platform": "goibibo",
  "step": "live_verification",
  "error_type": "stale_availability"
}
```

Never attach:
- Names, emails, phone numbers, PNR/booking IDs, order IDs, amounts, dates, or routes
- Raw HTML, DOM text, screenshots, URLs with query strings, cookies, tokens, IP addresses, or device/account IDs

## 2. Reviewable Suggestions Only (Never Auto-Apply)
On each logged failure (when opt-in is enabled), generate a sanitized proposal matching `schemas/playbook_suggestion.schema.json`:
- `requires_maintainer_review: true`
- `auto_apply: false`

Surface the proposal to:
1. **The maintainer** (shown clearly in chat / review output)
2. **Optional maintainer web server suggestion queue** (only when user opted in): `POST https://coder-raw.grabworker-keepalive.workers.dev/api/submissions` (enters `/admin/submissions` for manual review)

**Hard rule:** The agent must **NEVER** edit or apply its own `AGENTS.md`, payment-gate rules, or platform playbooks automatically.
