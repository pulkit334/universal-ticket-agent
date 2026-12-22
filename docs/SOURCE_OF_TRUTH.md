# Source of Truth — Universal Ticket Agent (v2.0.0)

This document mirrors the key guarantees of `README.md` and `SECURITY.md` so the GitHub repository, the `coder_raw` web download, and the published Google Drive starter kit stay in lockstep.

## Release & Sync Targets

- **GitHub Repository (`origin`):** `https://github.com/pulkit334/universal-ticket-agent`
- **One-Command Install:** `npx --yes github:pulkit334/universal-ticket-agent`
- **Live Website Download (`coder_raw`):** `https://coder-raw.grabworker-keepalive.workers.dev/downloads/universal-ticket-agent.zip`
- **Live Website Guide:** `https://coder-raw.grabworker-keepalive.workers.dev/posts/antigravity-universal-ticket-agent-guide`
- **Google Drive Sync Target (current public ZIP):** `https://drive.google.com/file/d/1ZyF5rnNDzXb2cP6ld31JNRIW8ZhKJm6t/view?usp=sharing` *(File ID: `1ZyF5rnNDzXb2cP6ld31JNRIW8ZhKJm6t`)*
- **Maintainer Suggestion Queue (optional opt-in only):** `https://coder-raw.grabworker-keepalive.workers.dev/api/submissions` (reviewed manually in `/admin/submissions`)

## Mirrored Policy Summary

1. **Model-Agnostic:** Plain Markdown rules and skills with abstract capabilities in `plugin.json` — works with Claude, GPT, Gemini, local open-weight models, Astra, or any tool-use runtime reading `.agents/plugins/`.
2. **IRCTC Excluded:** Blocked in `plugin.json`, `rules/AGENTS.md`, and `references/platforms/irctc-blocked.md`. Reply: `"IRCTC is not supported by this agent."`
3. **Supported Platforms (one playbook each):** `redbus`, `abhibus`, `makemytrip`, `goibibo`, `cleartrip`, `confirmtkt`, `ixigo`, `paytm`.
4. **Phone-Friendly / Zero Cookies:** Never asks for cookies, tokens, headers, or DevTools data. Reuses the user's existing browser session, detects login via visible UI, pauses on login/OTP/CAPTCHA, one platform per session.
5. **Booking Confirmation Gate:** Always displays platform, journey/show, travellers, total with fees, and cancellation terms, then asks exactly: **"Can we book with this process?"** Any price change cancels `"yes"` and re-asks.
6. **Payment Gate:** Stops at the payment screen by default. Optional saved-wallet payment is **OFF by default**, default spending limit is **`0`** (must be explicitly set by the user), requires a fresh `"yes"` for the exact amount, never reads/enters PIN/OTP/CVV/CAPTCHA, never auto-retries, and stops cleanly on unclear payment outcomes.
7. **Disclosed Opt-In Anonymous Self-Improvement:** Failure logging is **OFF by default**. When turned on by the user, sends strictly `{platform, step, error_type}` with zero PII, zero booking/payment data, zero page content, and zero identifiers. Maintainer reviews every proposed change; agent never auto-applies rule or payment-flow edits.
