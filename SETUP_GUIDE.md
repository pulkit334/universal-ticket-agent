# Universal Ticket Booking Agent Setup Guide (Google Antigravity)

A complete, publishable setup guide for building **multi-agent ticket search & booking assistants** in **Google Antigravity** (Desktop App, IDE, and CLI) — written for **both non-technical users and developers**, working across **Windows, macOS, and Linux**, and adaptable to **any booking platform worldwide** (trains, buses, flights, movies, live events, ferries, and hotels).

**Jump to your track:**
- **Non-Tech (No Code, 5 Min):** Read [NON_TECH_QUICKSTART.md](./NON_TECH_QUICKSTART.md) or **Track A** below.
- **Tech / Developers (CLI, Plugins, Rules, Hooks, MCP):** Jump to **Track B** below.
- **Login, Sessions & Cookies Explained Clearly:** Jump to **Section 3** below.

---

## 1. How the Universal Ticket Agent Works

```mermaid
flowchart TD
    U["User Request (Category, Route/Venue, Date, Pax N, Budget)"] --> C["Coordinator Agent (Antigravity)"]
    R["Plugin Rule: AGENTS.md (Read-Only, On-Screen Login, Live Verify)"] -.-> C
    S["Skills: universal-ticket-finder + parallel-agent-orchestrator"] -.-> C

    C --> S1["Shard 1 (Direct Options)"]
    C --> S2["Shard 2 (Split / Mixed Tiers)"]
    C --> S3["Shard 3 (Nearby Hubs / Showtimes)"]
    C --> S4["Shard 4 (Alternate Mode / Platform)"]

    S1 --> G{"Login / OTP / CAPTCHA?"}
    S2 --> G
    S3 --> G
    S4 --> G

    G -- "Yes (Pause)" --> L["User Logs In On-Screen in Visible Browser Pane"]
    L --> RES["Resume in SAME Open Tab"]
    G -- "No (Guest OK)" --> V["Live Verification (Review Page / Seat Map)"]
    RES --> V

    V --> O["Synced Ranking: Confirmed (AVL >= N), Backups/WL, Traps"]
    O --> H["Human-in-the-Loop Checkout (User Enters PII & Pays)"]
```

### Kit Folder Layout

```text
antigravity-universal-ticket-agent/
├── SETUP_GUIDE.md                                      # Master guide (Non-Tech + Tech)
├── NON_TECH_QUICKSTART.md                              # Zero-jargon 5-minute guide
└── .agents/
    └── plugins/
        └── universal-ticket-agent/
            ├── plugin.json                             # Native Antigravity plugin manifest
            ├── rules/
            │   └── AGENTS.md                           # Always-on safety & live-verify rules
            └── skills/
                ├── universal-ticket-finder/
                │   ├── SKILL.md                        # 6-phase universal ticket runbook
                │   └── references/
                │       └── platform-playbooks.md       # Trains, buses, flights, movies, hotels
                └── parallel-agent-orchestrator/
                    └── SKILL.md                        # 3–4 shard fan-out & session continuity
```

---

## 2. Track A: Non-Tech Setup (Desktop App, Zero Code)

Full step-by-step version with plain-English analogies: [NON_TECH_QUICKSTART.md](./NON_TECH_QUICKSTART.md).

Summary:
1. Open **Antigravity 2.0 (Desktop App)** on Windows or Mac.
2. Go to **Settings → Browser Allowlist** and add the booking domains you trust (e.g., `www.goibibo.com`, `www.irctc.co.in`, `www.redbus.in`, `www.google.com`, `in.bookmyshow.com`, `www.booking.com`).
3. Open this folder via **Projects → Open Folder** (auto-loads the plugin), **OR** copy `.agents/plugins/universal-ticket-agent` into:
   - Windows: `%USERPROFILE%\.gemini\config\plugins\universal-ticket-agent`
   - macOS: `~/.gemini/config/plugins/universal-ticket-agent`
4. Verify **`universal-ticket-agent`** is toggled **ON** in **Skills & Customizations**.
5. Paste a prompt from Section 5 — sign in directly in the browser pane if asked, and always complete final payment yourself.

---

## 3. Track B: Tech & Developer Setup (App, IDE, CLI `agy`)

### Customization Discovery & Priority Order
Antigravity discovers plugins, skills, and rules automatically from highest to lowest priority:

| Priority | Location | Scope |
|---:|---|---|
| 1 | `<project-root>/.agents/` | Workspace-scoped (share with your team via Git) |
| 2 | `skills.json` / `plugins.json` | Explicitly declared custom paths |
| 3 | `~/.gemini/config/` | Global (all projects/chats on your machine) |
| 4 | Built-in | Default plugins/skills bundled with Antigravity |

### Install Commands

**Windows (PowerShell) — Global Plugin Install:**
```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\config\plugins" | Out-Null
Copy-Item -Recurse -Force `
  ".\.agents\plugins\universal-ticket-agent" `
  "$env:USERPROFILE\.gemini\config\plugins\universal-ticket-agent"
```

**macOS / Linux (Bash / Zsh) — Global Plugin Install:**
```bash
mkdir -p "$HOME/.gemini/config/plugins"
cp -R "./.agents/plugins/universal-ticket-agent" "$HOME/.gemini/config/plugins/universal-ticket-agent"
```

**Standalone Skill Only:** Copy `universal-ticket-finder` or `parallel-agent-orchestrator` directly into `~/.gemini/config/skills/` (or `$env:USERPROFILE\.gemini\config\skills\` on Windows).

**CLI (`agy`) Notes:**
- Run `agy` inside this repository root to auto-load `.agents/plugins/universal-ticket-agent/`.
- CLI global configuration lives at `~/.gemini/antigravity-cli/settings.json`.
- Enable or disable the plugin in `config.json`:
  ```json
  {
    "plugins": {
      "universal-ticket-agent": { "enabled": true }
    }
  }
  ```

### Extending the Plugin (Advanced Developers)

1. **Add Any New Platform:** Append a 6-field block in `.agents/plugins/universal-ticket-agent/skills/universal-ticket-finder/references/platform-playbooks.md` (host, category, search URL pattern, auth mode, live verification selector/step, teaser traps).
2. **Customize Rules (`rules/AGENTS.md`):** Keep `AGENTS.md` free of YAML frontmatter (standalone rule files are always active for their scope and capped at 24 KB).
3. **Add Lifecycle Safety Hooks (`hooks.json`):** Native plugins place `hooks.json` directly at the plugin root (`universal-ticket-agent/hooks.json`). Example `PreToolUse` safety gate that forces human approval before any shell command runs:
   ```json
   {
     "confirm-commands": {
       "PreToolUse": [
         {
           "matcher": "run_command",
           "hooks": [
             {
               "type": "command",
               "command": "./scripts/guard.sh",
               "timeout": 10
             }
           ]
         }
       ]
     }
   }
   ```
   *(Hooks receive camelCase JSON on stdin and return `{"decision": "ask" | "force_ask" | "deny" | "allow"}` on stdout.)*
4. **Connect Official APIs via MCP (`mcp_config.json`):** For calendars, price-drop logs, spreadsheets, or sanctioned partner APIs (e.g., Google Calendar to save trip dates, Google Sheets to track fares), register MCP servers in `mcp_config.json` at the plugin root.

---

## 4. Login, Sessions & Cookies Explained Clearly

This is the single most common point of confusion when building browser booking agents. Here are all 3 auth patterns and exactly when to use each:

| Method | Best For | Safe & Reliable? | Works With OTP / 2FA / CAPTCHA? |
|---|---|---|---|
| **1. Guest-Mode Search + Manual Checkout** | Comparing prices, live fares & seat maps on open sites | **Yes (Fastest)** | N/A — sign in only at final payment |
| **2. On-Screen Login in Browser Pane** | Logged-in fares, member discounts, IRCTC, Ticketmaster resale | **Yes (Recommended)** | **Yes — 100% supported** |
| **3. Pasting Raw Cookies Into Chat** | Not recommended (and unsupported in sandbox) | **No — Security Risk & Fails** | **No** — breaks on `HttpOnly` / bot tokens |

### Method 1 — Guest-Mode Search + Manual Checkout (Fastest)
Many travel sites (Goibibo Trains/Bus, Google Flights, Skyscanner, RedBus, Booking.com, BookMyShow seat maps) return **live inventory and fares in guest mode**. Run all 3–4 parallel shards without logging in, open the winning tab, and sign in yourself only when you're ready to pay.

### Method 2 — On-Screen Login in Antigravity Browser Pane (Recommended)
Whenever a site requires an account (IRCTC, loyalty-tier hotel prices, Ticketmaster verified resale):
1. The browser subagent navigates to the login page and **pauses** (it never enters passwords or solves CAPTCHAs).
2. The user clicks directly into the **visible built-in browser pane** and signs in normally (username/password, Google SSO, OTP/2FA, CAPTCHA).
3. The user replies *"Logged in, continue"*.
4. The coordinator sends a follow-up message (`send_message`) to the **exact same browser subagent `conversationId`** — preserving cookies, localStorage, and session state inside that live tab without spawning a fresh blank tab.

### Method 3 — Why Pasting Raw Cookies Does NOT Work (And What Devs Should Do Instead)
- **Built-in Browser Sandbox Reality:** Antigravity's built-in browser subagent does not expose raw cookie-injection APIs for arbitrary chat strings. Even in general scripts, modern sites mark session cookies as `HttpOnly`, `Secure`, and `SameSite`, and bind anti-bot cookies (e.g., Akamai `_abck` / `bm_*`, Cloudflare tokens) to your real browser's TLS/device fingerprint — copying them elsewhere typically fails immediately or triggers blocks.
- **Security Warning:** Treat session cookies as **live passwords**. Never paste cookies into public chats, screenshots, YouTube videos, Discord servers, or Git repositories.
- **Sanctioned Developer Pattern (Custom Local Tools / MCP Only):** If you build your own local integration, use official OAuth 2.0 or API keys stored in gitignored `.env` files / OS keychains — or connect your own local browser profile via a documented, sanctioned MCP server (such as Chrome DevTools MCP) for sites you own or are authorized to automate. **Never** automate around CAPTCHAs, anti-bot walls, or access controls.

---

## 5. Universal Platform Adapter Matrix

| Category | Starter Platforms | What to Verify Live |
|---|---|---|
| **Trains** | Goibibo, IRCTC, Ixigo, ConfirmTkt, MakeMyTrip, Trainline, Omio, Eurostar, DB, Amtrak, 12Go | Live review page (`AVL >= N` on every split leg), halt/transfer buffer, quota (`AVL` > `RAC` > `GNWL` >> `PQWL`/`RLWL`), optional add-ons unchecked |
| **Buses** | Goibibo Bus, RedBus, AbhiBus, FlixBus, Greyhound, Wanderu | Live seat map (General vs Ladies-only count at teaser price), `>= 4.0★` rating, exact pickup & city vs bypass drop |
| **Flights** | Google Flights, Skyscanner, MakeMyTrip, Goibibo, Cleartrip, Kayak | Fare-family screen, cabin vs checked bag weight, self-transfer warnings, airport/terminal changes |
| **Movies & Events** | BookMyShow, District/Paytm Insider, Ticketmaster, Fandango, StubHub | Live seat map for `N` contiguous seats, screen/view quality, all-in checkout fees |
| **Hotels** | Booking.com, Agoda, MakeMyTrip, Airbnb | Total price incl. taxes/cleaning/resort fees, free-cancellation cutoff, check-in rules |

---

## 6. Copy-Paste Prompt Library

1. **Universal 4-Shard Travel Search:**
   > Search `<PLATFORM>` for `<TRAIN / BUS / FLIGHT>` from `<ORIGIN>` to `<DESTINATION>` on `<DATE>` for `<N>` people under `<BUDGET>`. Run 4 parallel browser agents across non-overlapping shards (direct, split/mixed, nearby hubs/airports, alternate mode). Verify live review pages & seat maps, flag any traps, and stop before payment.
2. **On-Screen Login Flow (IRCTC / Member Sites):**
   > Open `<SITE>` for `<ORIGIN>` to `<DESTINATION>` on `<DATE>` (`<N>` passengers). If it asks for login, OTP, or CAPTCHA, pause immediately so I can sign in on screen, then continue checking live fares in that exact same tab.
3. **Waitlist / Quota Reality Check (Rail):**
   > Verify live review-page status (not cached listing text) for `<TRAIN LIST>` from `<ORIGIN>` to `<DESTINATION>` on `<DATE>`. Separate `AVL`, `RAC`, `GNWL`, `PQWL`, and `RLWL`, and rank realistic odds for `<N>` people.
4. **Movies / Concerts Contiguous Seat Check:**
   > Check `<BookMyShow / Ticketmaster>` for `<SHOW>` in `<CITY>` on `<DATE>`. Open live seat maps across 3 parallel showtimes/platforms, find `<N>` seats together in the middle rows, and compare total price including fees.
5. **Hotels All-In Comparison:**
   > Run 3 parallel browser agents on Booking.com, Agoda, and `<MakeMyTrip / Airbnb>` for `<CITY>` (`<CHECK-IN>` to `<CHECK-OUT>`, `<N>` guests). Compare total stay price *with taxes & fees*, free-cancellation deadlines, and guest ratings.
6. **Add a New Platform to Your Skill (Dev Prompt):**
   > Inspect `<NEW_PLATFORM_URL>` (read-only) and append a complete 6-field playbook entry to `.agents/plugins/universal-ticket-agent/skills/universal-ticket-finder/references/platform-playbooks.md` covering its search URL pattern, guest vs login flow, live verification step, and teaser-price traps.

---

## 7. Troubleshooting & Best Practices

| Issue | Fix |
|---|---|
| Listing says `AVL 27`, review says `WL 65` | Always rely on live review/checkout pages & live seat maps, never cached cards. |
| Browser agent times out on big travel SPA | Apply sidebar filters first, set viewport `1400x900`, use scoped locators or direct review URLs instead of full-DOM `getByText`. |
| Logged-in tab vanished after resuming | Always message the **existing** idle browser subagent (`send_message`) instead of invoking a brand-new one. |
| Rate limits or sluggish tabs | Stay at **3–4 parallel browser agents** (`flash` model) rather than 8–10 tabs. |
| Split ticket looks cheap but fails for `N` | Check `AVL >= N` on **every** leg independently — Leg 2 often holds only `AVL 1`. |
| Checkout total jumped unexpectedly | Uncheck optional add-ons (Free Cancellation, insurance, meal/seat bundles) and compare base fare + mandatory taxes/fees. |
