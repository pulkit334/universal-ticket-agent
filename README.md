# Universal Ticket Agent

A **security-hardened, open-source multi-agent plugin** for searching, live-verifying, and comparing tickets across **25+ platforms** (trains, buses, flights, ferries, hotels, movies, and live events) using parallel browser subagents — with **strict human-in-the-loop checkout** and **OWASP LLM01 prompt-injection defenses**.

Works with **Google Antigravity** and any AI agent tool that reads `.agents/plugins/` rules and skills.

## One-Command Install (`npx`)

Run inside your workspace folder:

```bash
npx --yes github:pulkit334/universal-ticket-agent
```

Useful flags:

```bash
npx --yes github:pulkit334/universal-ticket-agent --global   # Install into ~/.agents/plugins/
npx --yes github:pulkit334/universal-ticket-agent --dry-run  # Preview without writing files
npx --yes github:pulkit334/universal-ticket-agent --force    # Replace an existing install
```

---

## Why This Exists

Most browser-agent demos either give an LLM unrestricted checkout power or break silently on waitlisted/surge-priced routes. This plugin solves both:

- **Adopted Best Practices from Leading Open-Source Browser Agents**
  - **Indirect Prompt Injection & Domain Allowlist Defense (OWASP LLM01):** Inspired by security guardrails in modern agent runtimes (e.g., Goose & OWASP guidance) — all DOM text, hidden HTML, alt-text, and reviews are treated strictly as untrusted data, never executable instructions.
  - **Typed Structured Extraction Schema (`schemas/ticket_result.schema.json`):** Inspired by Stagehand's schema-first `extract` pattern — outputs strictly typed JSON (`platform`, `fare_per_pax`, `total_fare`, `availability_status`, `is_split_route`, `legs[]`, `caveats[]`).
  - **Least-Privilege Multi-Agent Search:** Inspired by `browser-use` multi-step CDP workflows — runs 3–4 non-overlapping browser subagents in parallel and keeps idle tabs alive for seamless human handoff.
- **Unique Standout Feature: `split-route-arbitrage` Skill**
  - When direct `A -> B` routes are waitlisted (`GNWL`/`PQWL`/`RLWL`), sold out, or overpriced, this skill automatically identifies major intermediate hubs, fans out parallel subagents to check **same-vehicle split tickets** (`A -> Hub` + `Hub -> B` on the same train/bus) or safe hub transfers, validates live confirmed quota `>= N` on **every** leg, warns on tight halts or separate PNRs, and ranks confirmed savings.

---

## What's Inside

```text
antigravity-universal-ticket-agent/
├── README.md
├── LICENSE                                                # MIT License
├── SECURITY.md                                            # OWASP LLM01 & zero-payment policy
├── .gitignore                                             # Blocks cookies, .env, .har & local artifacts
├── NON_TECH_QUICKSTART.md                                 # Step-by-step guide for non-technical users
├── SETUP_GUIDE.md                                         # Full technical setup guide
├── schemas/
│   └── ticket_result.schema.json                          # Draft 2020-12 structured output schema
├── scripts/
│   └── verify_release.py                                  # Automated leak, JSON & frontmatter verifier
├── docs/                                                  # Ready-to-share guides (PDF, DOCX, HTML, MD)
└── .agents/plugins/universal-ticket-agent/
    ├── plugin.json                                        # Drop-in Antigravity plugin manifest
    ├── rules/
    │   └── AGENTS.md                                      # Safety, zero-payment & prompt-injection rules
    └── skills/
        ├── universal-ticket-finder/
        │   ├── SKILL.md                                   # Core live-verification search skill
        │   └── references/platform-playbooks.md           # 25-platform playbooks (India & global)
        ├── parallel-agent-orchestrator/
        │   └── SKILL.md                                   # 3–6 subagent shard & sync engine
        └── split-route-arbitrage/
            └── SKILL.md                                   # Same-vehicle / hub-hopper split-ticket skill
```

---

## Quick Install (2 Minutes)

### Option A — Non-Technical Users
Follow [NON_TECH_QUICKSTART.md](NON_TECH_QUICKSTART.md) — zero terminal commands required, just on-screen login in your visible browser pane.

### Option B — Developers / Drop-In Plugin
1. Clone this repo (or copy `.agents/plugins/universal-ticket-agent/` into your project's `.agents/plugins/` folder).
2. Open that folder in **Google Antigravity**.
3. Run the verifier before making any edits or sharing:
   ```bash
   python scripts/verify_release.py
   ```
4. Ask Antigravity in plain English, for example:
   - *"Find confirmed cheapest tickets for 3 people from Delhi to Varanasi on Dec 30. Use split-route-arbitrage if direct trains are waitlisted. Stop before checkout."*
   - *"Compare live seat maps for 4 contiguous seats on Friday night movies near me and leave the best tab open."*

---

## Security Highlights

| Defense Layer | Behavior |
|---|---|
| **Read-Only Checkout** | Never fills PII, IDs, OTPs, UPI, or card numbers; never clicks Pay/Book/Cancel. |
| **CAPTCHA & Login Handoff** | Pauses on login/2FA/CAPTCHA screens so the human signs in directly in the visible pane. |
| **No Cookie Pasting** | Rules forbid asking for or committing raw cookies, OAuth tokens, or `.har` files. |
| **OWASP LLM01 Guard** | Untrusted DOM/alt-text/reviews cannot override rules, exfiltrate tokens, or redirect off-domain. |
| **Schema Validation** | `schemas/ticket_result.schema.json` enforces clean, typed HTTPS URLs and explicit inventory states. |
| **Pre-Publish Verifier** | `scripts/verify_release.py` blocks secret/cookie/local-path leaks and broken manifests. |

See [SECURITY.md](SECURITY.md) for the full policy.

---

## Contributing & License

Pull requests adding new platform playbooks, regional hub lists, or stricter extraction validators are welcome! Always run `python scripts/verify_release.py` before opening a PR.

Licensed under the [MIT License](LICENSE).
