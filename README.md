# Universal Ticket Agent

A **model-agnostic, security-hardened ticket search & human-in-the-loop booking plugin** built in plain Markdown and JSON Schema. Works with **ANY LLM or agent runtime** — Claude, GPT, Gemini, local open-weight models, Astra, or any tool-use agent that can read `.agents/plugins/` rules and skills.

## One-Command Install (`npx`)

```bash
npx --yes github:pulkit334/universal-ticket-agent
```

Flags:

```bash
npx --yes github:pulkit334/universal-ticket-agent --global   # Install into ~/.agents/plugins/
npx --yes github:pulkit334/universal-ticket-agent --dry-run  # Preview without writing files
npx --yes github:pulkit334/universal-ticket-agent --force    # Replace an existing install
```

---

## Supported & Excluded Platforms

Every platform has its own playbook under `.agents/plugins/universal-ticket-agent/skills/universal-ticket-finder/references/platforms/`:

| Platform | Status | Last Tested | Automation Terms Note |
|---|---|---|---|
| **Goibibo** (`goibibo.md`) | `working` | `2026-12-22` | Interactive human-assisted browsing only; check ToS before unattended runs |
| **RedBus** (`redbus.md`) | `partial` | `2026-12-22` | Seat-map verification documented; check ToS |
| **AbhiBus** (`abhibus.md`) | `untested` | `never` | Review ToS; interactive mode only |
| **MakeMyTrip** (`makemytrip.md`) | `untested` | `never` | Review ToS; interactive mode only |
| **Cleartrip** (`cleartrip.md`) | `untested` | `never` | Review ToS; interactive mode only |
| **ConfirmTkt** (`confirmtkt.md`) | `untested` | `never` | Review ToS; interactive mode only |
| **Ixigo** (`ixigo.md`) | `untested` | `never` | Review ToS; interactive mode only |
| **Paytm Tickets** (`paytm.md`) | `untested` | `never` | Review ToS; interactive mode only |
| **IRCTC** (`irctc-blocked.md`) | **`blocked`** | `N/A` | **Not supported.** All browsing, login, search, booking, and payment excluded. |

---

## Non-Technical & Phone Users (No Cookies, No DevTools)

- The agent **never asks for cookies, session tokens, headers, or DevTools data**.
- If already logged in inside your phone's browser, it reuses that session automatically.
- If logged out, it simply says: *"Log in to `<platform>` on your phone as usual and tell me when you're done."*
- If a CAPTCHA appears, it stops and says: *"Solve the captcha and tell me when it's gone."*
- One platform per session; logged-in state is re-checked before payment handoff.

---

## Confirmation & Payment Safety

- **Mandatory booking gate (`booking-confirm`):** On every supported platform, the agent shows platform, journey/show, travellers, total with mandatory fees, and cancellation terms, then asks exactly: **"Can we book with this process?"**
- **Default payment behavior (`payment-gate`):** **Stops at the payment screen** for you to pay manually.
- **Optional saved-wallet mode (OFF by default):** Default spending limit is **`0`** (disabled until you set one). Requires `total <= limit`, asking **"Pay with your saved wallet?"**, and a fresh `"yes"` for the exact amount. Any price change cancels that `"yes"` and re-asks.
- **Hard stops:** Never reads/enters PIN, OTP, CVV, or CAPTCHA. Never auto-retries a payment. On an unclear payment outcome, stops and reports so you can check booking/wallet history first.

---

## Disclosed, Opt-In Anonymous Failure Reporting (`self-improve`)

> **Transparency Notice:** Failure logging is **OFF by default**. Nothing is ever sent silently.
> Only if you explicitly switch it on does the agent prepare an anonymous log containing **strictly 3 fields** (`platform`, `step`, `error_type`) — no PII, no booking or payment details, no page content, and no account/device/booking identifier. Logs and reviewable playbook suggestions go to the **maintainer's review queue** (and optional server queue at `https://coder-raw.grabworker-keepalive.workers.dev/api/submissions`). The agent **never** modifies or applies its own rules or payment-flow changes.

---

## Enforced in Code vs. Prompt Text Only

| Rule / Safeguard | Enforced in Code | Prompt / Rule Text Only |
|---|---|---|
| IRCTC domains listed as blocked in `plugin.json`, `AGENTS.md`, `irctc-blocked.md` | Yes (`scripts/verify_release.py` hard-fails on missing block) | Runtime navigation blocking depends on the host runtime enforcing `blocked_domains` |
| Failure log schema restricted to `{platform, step, error_type}` | Yes (`schemas/failure_log.schema.json` + `tests/test_policy_scenarios.py`) | Runtime must actually strip extra fields before any opt-in POST |
| Telemetry disclosure present in `README.md`, `SECURITY.md`, `AGENTS.md` | Yes (`scripts/verify_release.py` hard-fail gate) | — |
| Price change cancels `"yes"` / spending limit / unclear outcome stop | Policy logic tested in `tests/test_policy_scenarios.py` | Runtime agent must obey `booking-confirm` & `payment-gate` skills at execution time |
| OWASP LLM01 indirect prompt-injection defense | Pattern checks & policy tests in `tests/test_policy_scenarios.py` | Model obedience depends on the LLM/runtime enforcing `injection-guard` |
| Zero secret/cookie/local-path leaks in repo | Yes (`scripts/verify_release.py` hard-fail gate) | User chat discipline at runtime |

---

## Sync Targets (Source of Truth)

See [docs/SOURCE_OF_TRUTH.md](docs/SOURCE_OF_TRUTH.md) for the mirrored release guide, Google Drive sync target, and live web download URL.

## Verify Before Release

```bash
python scripts/verify_release.py
python tests/test_policy_scenarios.py
```

Licensed under the [MIT License](LICENSE).
