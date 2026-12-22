# The Complete Guide to Building an AI Ticket Booking & Travel Search Agent in Google Antigravity

*Non-Tech & Developer Edition — Trains, Buses, Flights, Movies, Events & Hotels on Any Platform*

> **Edition 1.0  |  December 2026  |  Windows, macOS & Linux  |  App, IDE & CLI (agy)**

## Quick-Routing Table of Contents

| If You Are... | Start Here | Time Needed |
| --- | --- | --- |
| Non-technical user (no coding, no terminal) | Chapter 2 (Track A: Non-Tech Setup) + Chapter 8 (Prompts) | ~5 minutes |
| Developer / power user (IDE, CLI, custom tools) | Chapter 3 (Track B: Tech Setup) + Chapter 7 (Full Source Files) | ~10 minutes |
| Confused about logins, OTPs, CAPTCHAs, or cookies | Chapter 4 (Login, Sessions & Cookies Explained Clearly) | ~3 minutes |
| Adding your own country's or city's booking website | Chapter 5 (25+ Platforms + 2-Minute Custom Platform Template) | ~2 minutes |
| Trying to decode RAC / GNWL / PQWL / teaser prices | Chapter 6 (Live Verification, Waitlist Odds & Hidden Traps) | ~4 minutes |
| Sharing ONLY this PDF/DOCX (no zip folder attached) | Chapter 7 (Every Plugin & Skill File Embedded Verbatim) | ~5 minutes |

---

## Chapter 1 — Why Build a Parallel AI Ticket Agent & How It Works

Booking peak-season trains, buses, flights, concerts, or hotels manually is slow and full of hidden traps. You open 12 tabs, trust a green "Available" badge, fill half a form, and discover the seat vanished hours ago — or costs twice as much once the teaser tier sells out.

With Google Antigravity, you can turn a single chat prompt into a coordinated team of 3–4 browser agents governed by permanent safety rules and reusable skills. Instead of guessing, every agent checks live review pages and real seat maps in parallel, then merges the cheapest genuinely bookable options into one honest table.

### 1.1 The 4 Common Booking-Site Traps This Agent Catches

| Booking Trap | What Sites Display | What Actually Happens Live | How the Agent Protects You |
| --- | --- | --- | --- |
| Stale cached availability | AVL 14 or AVL 44 (updated hours or weeks ago) | Waitlisted (GNWL 30) or RAC 42 when you try to book | Always opens the live review/checkout preview page (read-only) before reporting |
| Split-seat Leg-2 bottleneck | Confirmed Option! ₹565 or ₹770 cheap fare | Leg 1 has 10+ seats, but Leg 2 only has AVL 1 (useless for 3 people) | Independently verifies live AVL >= N on EVERY leg and flags tight halts (<= 5 min) |
| Bus / event teaser-price trap | AC bus ₹696 or ₹876 · 35 seats left | Cheap seats are Ladies-only or sold out; General seats start at ₹1,196–₹1,486 | Opens the live seat map, counts General vs Ladies seats at the teaser tier, and calculates true group total |
| Hidden cheaper alternatives | All direct trains show Waitlisted (WL 25–120) | Same-train split tickets, nearby hubs, or 4.5★+ AC buses have confirmed seats under ₹700–₹1,000 | Fans out 4 disjoint shards simultaneously so cheaper routes are never missed |

### 1.2 Architecture Overview

```mermaid
flowchart TD
    U["User Prompt (Category, Route/Venue, Date, Pax N, Budget)"] --> C["Coordinator Agent (Google Antigravity)"]
    R["Always-On Rule: AGENTS.md (Read-Only, On-Screen Login, Live Verify)"] -.-> C
    S["Skills: universal-ticket-finder + parallel-agent-orchestrator"] -.-> C

    C --> S1["Shard 1 (Direct Options)"]
    C --> S2["Shard 2 (Split / Mixed Tiers)"]
    C --> S3["Shard 3 (Nearby Hubs / Showtimes)"]
    C --> S4["Shard 4 (Alternate Mode / Platform)"]

    S1 --> G{"Login / OTP / CAPTCHA?"}
    S2 --> G
    S3 --> G
    S4 --> G

    G -- "Yes (Pause)" --> L["User Signs In On-Screen in Visible Browser Pane"]
    L --> RES["Resume in SAME Open Tab"]
    G -- "No (Guest OK)" --> V["Live Verification (Review Page / Seat Map)"]
    RES --> V

    V --> O["Synced Ranking: Confirmed (AVL >= N), Backups/WL, Traps"]
    O --> H["Human Checkout (User Enters PII & Pays)"]
```

### 1.3 Plain-English Glossary (For Non-Tech Readers)

| Term | Simple Meaning (Travel Assistant Analogy) |
| --- | --- |
| Google Antigravity | The desktop app / editor / CLI where you chat with your AI assistant and watch its built-in browser window live. |
| Browser Agent (Subagent) | A helper tab that navigates websites, applies filters, clicks into review pages, and opens seat maps while you watch. |
| Parallel Shards (3–4 agents) | Splitting one big search into 3–4 separate jobs at the same time (Direct, Split/Budget, Nearby Hubs, Alternate Mode/Site) so it finishes 3–4× faster. |
| Plugin (universal-ticket-agent) | One shareable folder that bundles your Safety Rules and Step-by-Step Skills together so you can turn the whole setup on/off in one click. |
| Rule (AGENTS.md) | Permanent house rules loaded every time (never enter card details, never click Pay, never trust stale listing badges). |
| Skill (SKILL.md) | A reusable playbook loaded only when relevant (teaches how to compare trains, buses, flights, movies, and hotels properly). |
| Browser Allowlist | A safety list in Antigravity Settings naming which booking domains the agent is permitted to visit. |
| On-Screen Login | Signing in yourself inside Antigravity's visible browser pane (just like Chrome) — no sharing passwords or cookies in chat. |

---

## Chapter 2 — Track A: Non-Tech Setup (Zero Coding, 5 Minutes)

> [!TIP]
> **Zero Terminal Required**
> If you have never opened PowerShell, Terminal, or Git in your life, follow this chapter step by step. You only need mouse clicks and copy-paste.

### 2.1 Install & Open Antigravity Desktop App (Antigravity 2.0)

1. Download and install Antigravity 2.0 (Desktop App) for Windows or macOS.
2. Launch the app and sign in with your Google account.
3. Notice the left sidebar: New Conversation, Projects, Scheduled Tasks, Skills & Customizations, and Settings.

### 2.2 Allow Your Trusted Booking Websites

1. Click Settings in the left sidebar of Antigravity.
2. Open Browser Allowlist and add only the booking websites you actually use (see list below).
3. Set Internet Access Policy to allow (or ask if you want Antigravity to prompt you the first time it visits a domain).
4. Leave Tool Execution Policy on request-review or proceed-in-sandbox for safe defaults.

- India Trains & Buses: www.goibibo.com, www.irctc.co.in, www.ixigo.com, www.confirmtkt.com, www.makemytrip.com, www.redbus.in, www.abhibus.com
- Global Trains & Buses: www.thetrainline.com, www.omio.com, www.eurostar.com, int.bahn.de, www.amtrak.com, www.flixbus.com, 12go.asia
- Flights & Hotels: www.google.com, www.skyscanner.net, www.kayak.com, www.booking.com, www.agoda.com, www.airbnb.com
- Movies & Live Events: in.bookmyshow.com, www.district.in, www.ticketmaster.com, www.fandango.com

### 2.3 Turn On the Universal Ticket Agent Plugin (Pick One Option)

#### Option 1 — Easiest (Open Folder as a Project)

1. Save or unzip the antigravity-universal-ticket-agent starter kit folder into your Documents folder.
2. In Antigravity, click Projects → Open Folder and select antigravity-universal-ticket-agent.
3. Done! Antigravity automatically discovers .agents/plugins/universal-ticket-agent/ inside that folder.

#### Option 2 — Use It in Every Chat (Drag & Drop Global Install)

1. Locate the folder named universal-ticket-agent inside .agents/plugins/.
2. On Windows: press Win + R, type %USERPROFILE%\.gemini\config\plugins, and press Enter. (If plugins does not exist yet, open %USERPROFILE%\.gemini\config and create a new folder named plugins.) Paste universal-ticket-agent inside.
3. On macOS: open Finder, press Cmd + Shift + G, type ~/.gemini/config/plugins, and press Enter (create plugins if missing). Paste universal-ticket-agent inside.
4. Click Skills & Customizations in Antigravity's left sidebar and confirm universal-ticket-agent shows as Enabled.

> [!IMPORTANT]
> **Have ONLY this PDF or Word file?**
> Skip searching for a zip folder! Go to Chapter 7, where every plugin file is printed in full so you can recreate the exact 5 files in under 3 minutes.

### 2.4 Run Your First Search & Watch Live

1. Click New Conversation and paste Prompt #1 or #2 from Chapter 8 (replace the <BLANKS> with your city, date, group size, and budget).
2. Watch the Browser / Subagents pane open 3–4 tabs simultaneously as each helper checks a separate shard.
3. If any website asks to log in, send an OTP, or solve a CAPTCHA, complete it right inside that visible browser tab and reply "I'm logged in, continue".
4. Review the final synced table, click the winning open tab, uncheck optional upsells (like Free Cancellation if you don't want it), enter passenger names, and pay manually.

---

## Chapter 3 — Track B: Tech & Developer Setup (App, IDE & CLI)

Developers can deploy the exact same native Antigravity plugin across Antigravity 2.0 (Desktop App), Antigravity IDE (VS Code-based), and Antigravity CLI (agy) on Windows, macOS, and Linux — and version-control it in Git for teams or audiences.

### 3.1 Surface Comparison

| Surface | Best Use Case | Config / Discovery Path |
| --- | --- | --- |
| Antigravity 2.0 (Desktop App) | Best visual experience for parallel browser panes, Subagents view, and Artifacts | Auto-discovers <project>/.agents/ and ~/.gemini/config/ |
| Antigravity IDE | Authoring & testing custom skills, rules, platform playbooks, and hooks beside code | Auto-discovers <project-root>/.agents/ and ~/.gemini/config/ |
| Antigravity CLI (agy) | Lightweight terminal interface & repeatable runs inside project folders | Settings live at ~/.gemini/antigravity-cli/settings.json |

### 3.2 Customization Discovery & Priority Order

When multiple customizations share a name, Antigravity resolves conflicts from highest priority to lowest:

| Priority | Location | Scope |
| --- | --- | --- |
| 1 (Highest) | <project-root>/.agents/ (also .agent/, _agents/, _agent/) | Workspace-scoped; share via Git with your team |
| 2 | Declared skills.json / plugins.json in workspace | Explicitly registered shared paths |
| 3 | ~/.gemini/config/ | Global machine-local (all chats & projects) |
| 4 | Built-in customizations | Bundled defaults mounted by name |
| 5 (Lowest) | Global declared JSON configs | Machine-wide explicit references |

### 3.3 Native Plugin Directory Anatomy

```text
universal-ticket-agent/
├── plugin.json                                     # Required: plugin manifest
├── hooks.json                                      # Optional: lifecycle hooks (MUST sit at plugin root!)
├── mcp_config.json                                 # Optional: MCP servers (official APIs/tools)
├── rules/
│   └── AGENTS.md                                   # Always-on rule (NO YAML frontmatter; max 24 KB)
└── skills/
    ├── universal-ticket-finder/
    │   ├── SKILL.md                                # Required YAML frontmatter: name + description
    │   └── references/
    │       └── platform-playbooks.md               # Progressive disclosure (loaded only on demand)
    └── parallel-agent-orchestrator/
        └── SKILL.md                                # 3–4 shard fan-out & session continuity rules
```

> [!IMPORTANT]
> **Spec Rules That Prevent Silent Failures**
> • Standalone rules/AGENTS.md must NOT contain YAML frontmatter (---) and is capped at 24,000 bytes.
> • Every SKILL.md MUST start with YAML frontmatter containing lowercase hyphenated name and a clear third-person description (used for progressive disclosure).
> • Native plugins load hooks.json ONLY from the plugin root (not hooks/hooks.json).

### 3.4 One-Command Global Install

#### Windows (PowerShell)

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\config\plugins" | Out-Null
Copy-Item -Recurse -Force `
  ".\.agents\plugins\universal-ticket-agent" `
  "$env:USERPROFILE\.gemini\config\plugins\universal-ticket-agent"
```

#### macOS / Linux (Bash / Zsh)

```bash
mkdir -p "$HOME/.gemini/config/plugins"
cp -R "./.agents/plugins/universal-ticket-agent" "$HOME/.gemini/config/plugins/universal-ticket-agent"
```

To install just a standalone skill instead of the full plugin, copy skills/universal-ticket-finder/ (and optionally parallel-agent-orchestrator/) into ~/.gemini/config/skills/ (or %USERPROFILE%\.gemini\config\skills\ on Windows).

#### Enable or Disable in config.json

```json
{
  "plugins": {
    "universal-ticket-agent": {
      "enabled": true
    }
  }
}
```

### 3.5 Extending with Lifecycle Hooks & Official MCP Servers

Developers can add a PreToolUse safety gate in hooks.json at the plugin root (receives camelCase JSON on stdin and returns allow | ask | force_ask | deny on stdout):

```json
{
  "confirm-shell-commands": {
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

You can also connect sanctioned APIs — such as Google Calendar to save trip dates, Google Sheets to track fares, or notification webhooks — via mcp_config.json using local environment variables (never hardcoded keys):

```json
{
  "mcpServers": {
    "trip-calendar": {
      "command": "npx",
      "args": ["-y", "@example/calendar-mcp-server"],
      "env": {
        "API_TOKEN": "${MY_LOCAL_API_TOKEN}"
      }
    }
  }
}
```

Tip for CLI users: launch agy inside the repository root to auto-load .agents/plugins/universal-ticket-agent/. Run agy --help or type /help inside the TUI to inspect available flags and slash commands.

---

## Chapter 4 — Login, Sessions & Cookies Explained Clearly

Authentication is the #1 question both beginners and developers ask when setting up a booking agent: "Should I paste my cookies, or how do I log in?" Here is the exact, honest breakdown of all three approaches.

### 4.1 Side-by-Side Comparison

| Method | Best For | Safe & Reliable? | OTP / 2FA / CAPTCHA? | Recommendation |
| --- | --- | --- | --- | --- |
| 1. Guest-Mode Search + Manual Checkout | Fast comparison across open sites (Goibibo, Google Flights, Skyscanner, RedBus, Booking.com) | Yes — fastest, zero secrets shared | Not needed until final payment | Start here whenever possible |
| 2. On-Screen Login in Browser Pane | Member prices, IRCTC, Ticketmaster verified resale, loyalty hotel rates | Yes — credentials stay solely in browser | Yes — 100% human-completed | Best method for logged-in sites |
| 3. Pasting Raw Cookies into Chat | Nothing in Antigravity's built-in browser sandbox | No — major account-hijack risk & breaks | No — fails on HttpOnly & bot tokens | Never use or share |

### 4.2 Method 1 — Guest-Mode Search (Fastest)

Most travel aggregators expose live fares, live seat counts, and interactive seat maps without signing in. Run all 3–4 parallel comparison shards as a guest first. Sign in only once at the very end on the winning tab to complete passenger entry and payment.

### 4.3 Method 2 — On-Screen Login in Antigravity (Recommended)

1. The agent navigates to the site's login/booking screen and immediately pauses.
2. Click directly into Antigravity's visible built-in browser pane and sign in like normal Chrome — enter your username, password, Google SSO, OTP/2FA, or CAPTCHA yourself.
3. Switch back to chat and type: "I'm logged in, continue."
4. The coordinator resumes the EXACT same browser subagent conversationId (via send_message), keeping your authenticated tab, cookies, and localStorage alive. Never kill and recreate the browser agent after login, or you lose that session!

> [!TIP]
> **Zero Token Cost While Idle**
> Leaving an authenticated or completed browser subagent idle in Antigravity costs zero tokens and preserves the open tab so follow-up checks ("now also check the return trip on the same site") reuse your login seamlessly.

### 4.4 Method 3 — Why Pasting Raw Cookies Fails (And Is Unsafe)

> [!WARNING]
> **CRITICAL SECURITY RULE: Never Share Raw Session Cookies**
> A session cookie (like OAUTH-*, sessionid, JSESSIONID, or auth tokens) acts exactly like a live unlocked password to your account. NEVER paste real cookies into public chats, screenshots, YouTube videos, Discord servers, blog posts, or Git repositories.

- Sandbox reality: Antigravity's built-in sandboxed browser subagent does not expose raw cookie-injection APIs for arbitrary chat strings, so pasting a Cookie: header cannot authenticate its tab.
- HttpOnly, Secure & SameSite protections: Modern sites block JavaScript from writing sensitive auth cookies via document.cookie.
- Device & TLS-bound anti-bot cookies: Cookies such as Akamai (_abck, bm_s, bm_sz) or Cloudflare clearance tokens are cryptographically tied to your original browser fingerprint and IP. Copying them into another browser triggers instant invalidation or blocks.

#### Sanctioned Pattern for Developers Building Custom Integrations

- Use official OAuth 2.0 flows or API keys stored in gitignored .env files or your OS keychain — never committed to source control.
- When automating authorized local workflows or your own staging apps via a custom MCP server (for example, Chrome DevTools MCP), use documented browser profile persistence on your own local machine.
- Never build scripts to defeat, bypass, or solve CAPTCHAs, proof-of-work gates, or access controls. Hand those moments back to the human user cleanly.

---

## Chapter 5 — Universal Platform Playbooks (25+ Platforms Worldwide)

The starter kit works on any rail, bus, flight, event, or hotel site. Add the hostnames below to Settings → Browser Allowlist and use the notes to verify prices accurately.

### 5.1 Trains (India & Worldwide)

| Platform | Allowlist Host | Auth Mode | Key Live-Verification Note |
| --- | --- | --- | --- |
| Goibibo Trains | www.goibibo.com | Guest search + live review | Verify live /trains/review/d/ URL; watch stale listing cards & optional Free Cancellation toggle |
| IRCTC | www.irctc.co.in | On-screen login + CAPTCHA | Official base fares (zero OTA markup); pause for human login & CAPTCHA |
| Ixigo Trains | www.ixigo.com | Guest search | Strong alternate-station suggestions & waitlist trend cross-checks |
| ConfirmTkt | www.confirmtkt.com | Guest search | Great split-ticket discovery; never treat probability % as a confirmed seat |
| MakeMyTrip Rail | www.makemytrip.com | Guest search | Compare base fare separately from guarantee/cancellation add-ons |
| Trainline / Omio | www.thetrainline.com, www.omio.com | Guest search | Check split-ticket savings, non-refundable vs flex rules & booking fee |
| Eurostar / DB / SNCF | www.eurostar.com, int.bahn.de, www.sncf-connect.com | Guest search | Check mandatory seat reservations, luggage rules & cross-station transfers |
| Amtrak / 12Go | www.amtrak.com, 12go.asia | Guest search | Check Coach/Business/Sleeper berth tiers, dynamic fare buckets & ID/passport rules |

### 5.2 Buses

| Platform | Allowlist Host | Auth Mode | Key Live-Verification Note |
| --- | --- | --- | --- |
| Goibibo Bus | www.goibibo.com | Guest + live seat map | Always click Select Seats to count General vs Ladies-only seats at teaser tier |
| RedBus | www.redbus.in | Guest + live seat map | Largest Indian inventory; verify >= 4.0★ rating & exact city vs bypass drop |
| AbhiBus | www.abhibus.com | Guest + live seat map | Good price cross-check and state-RTC bus coverage |
| FlixBus / Greyhound / Wanderu | www.flixbus.com, www.greyhound.com, www.wanderu.com | Guest search | Verify baggage limits, seat-selection fees & downtown vs suburban pickup |

### 5.3 Flights

| Platform | Allowlist Host | Auth Mode | Key Live-Verification Note |
| --- | --- | --- | --- |
| Google Flights | www.google.com | Guest search | Fast baseline & adjacent-date calendar; confirm bag rules on carrier link |
| Skyscanner / Kayak | www.skyscanner.net, www.kayak.com | Guest search | Multi-OTA comparison; watch self-transfer warnings & OTA checkout fees |
| MakeMyTrip / Goibibo / Cleartrip | www.makemytrip.com, www.goibibo.com, www.cleartrip.com | Guest (login for coupons) | Check base + convenience fee; verify cabin vs checked bag weight |

### 5.4 Movies, Concerts & Live Events

| Platform | Allowlist Host | Auth Mode | Key Live-Verification Note |
| --- | --- | --- | --- |
| BookMyShow | in.bookmyshow.com | Guest seat map (login to pay) | Verify N contiguous seats, format (2D/3D/IMAX), row distance & convenience fee |
| District / Paytm Insider | www.district.in, insider.in | Guest browse | Check standing vs seated tier inclusions, gate timings & refund rules |
| Ticketmaster / Fandango / StubHub | www.ticketmaster.com, www.fandango.com, www.stubhub.com | Guest / on-screen login | Inspect all-in price WITH fees, obstructed-view notes & mobile-transfer rules |

### 5.5 Hotels & Stays

| Platform | Allowlist Host | Auth Mode | Key Live-Verification Note |
| --- | --- | --- | --- |
| Booking.com / Agoda | www.booking.com, www.agoda.com | Guest search | Compare TOTAL stay price incl. taxes, free-cancellation deadline & breakfast |
| MakeMyTrip Hotels | www.makemytrip.com | Guest search | Check base + GST + pay-at-hotel vs prepay cancellation policy |
| Airbnb | www.airbnb.com | Guest search | Compare total after cleaning & service fees; check self check-in rules |

### 5.6 Bring-Your-Own-Platform Template (Onboard Any Site in 2 Minutes)

Copy and fill in these 6 lines inside platform-playbooks.md to teach your agent any local railway, bus, ferry, cinema, or event site anywhere in the world:

```markdown
### <Platform Name>
- Allowlist Domain: www.example.com
- Category: Train / Bus / Flight / Event / Hotel / Ferry
- Search URL Pattern: https://www.example.com/search?from=<SRC>&to=<DST>&date=<YYYY-MM-DD>&pax=<N>
- Auth Mode: Guest-first | On-screen login required | CAPTCHA expected at checkout
- Live Verification Step: Which preview page or seat-map button shows live price & seat count?
- Common Teaser Traps: (e.g., hidden booking fees, Ladies-only tiers, pre-checked insurance, dynamic surge)
```

---

## Chapter 6 — Live Verification, Waitlist Odds & Hidden Traps

Finding cheap tickets is easy; finding cheap tickets that ACTUALLY exist for all N people in your group is where most automation breaks. Follow this verification playbook on every search.

### 6.1 Real-World Case Study: Why Live Checks Saved Hours & Thousands

In a live benchmark search for Delhi → Varanasi (peak New Year week, 3 travelers), every direct 3E/3A train appeared sold out — yet 4 parallel Antigravity shards uncovered:

- Stale search-card traps caught: A flagship train advertised AVL 27 on the listing page but returned live GNWL 65 on its review page; a Sleeper split leg shifted from AVL 13 to RLWL 13 within ~80 minutes.
- Split-seat bottlenecks caught: Several "Confirmed Options" displayed ₹565–₹770 cheap fares, hiding that Leg 2 only had AVL 1 left (useless for 3 travelers).
- Bus teaser traps caught: One AC bus listed ₹876 (35 left), but its live seat map showed General seats sold out — real General price started at ₹1,486 (₹4,458+ for 3). Another ₹696 bus had only 2 General + 4 Ladies-only seats at ₹696.
- Hidden confirmed wins found: Live verified confirmed journeys surfaced at ₹520–₹580/person (same-train SL+SL splits and Prayagraj hub combos) and ₹999/seat for a 4.7★ direct AC bus with 3 verified General seats.

### 6.2 Rail Quota & Waitlist Reality Ladder

| Priority | Status Code | What It Really Means for N Travelers | Peak-Season Verdict |
| --- | --- | --- | --- |
| 1 | AVL >= N | Confirmed seats/berths available RIGHT NOW for your whole group | Safe — book promptly |
| 2 | RAC (low, e.g. 1–20) | Guaranteed boarding & shared sitting berth; upgrades as cancellations happen | Doable — strong confirm odds |
| 3 | GNWL (General WL) | Highest cancellation priority pool; pulls from entire route origin cancellations | Moderate if <= 15–20 with 7+ days left; risky above 30 |
| 4 | PQWL / RLWL | Small Pooled / Remote Location quota — very few cancellations feed it | Risky for groups even at WL 8–15 |
| 5 | REGRET | Booking quota closed completely | Rule out immediately |

> [!IMPORTANT]
> **Watch Out for Marketing Badges & Partial-WL Tickets**
> • Badges like "CONFIRMED or 2x Refund" or "High Chances" are NOT confirmed tickets — they are paid/promo refund guarantees if your waitlist fails.
> • On Indian Railways, a fully waitlisted e-ticket auto-cancels for a refund (cannot board). Check whether all N passengers clear before relying on it.
> • Always compute Door-to-Door Cost = Base Ticket Total (N pax) + Estimated Last-Mile Auto/Cab (satellite stations or bypass bus drops) + Mandatory Fees.

### 6.3 Category-by-Category Live Verification Checklist

| Category | Mandatory Live Check Before Recommending |
| --- | --- |
| Trains | Open live review page · Check AVL >= N on EVERY split leg · Flag halts <= 5 min · Separate base fare from Free Cancellation / insurance |
| Buses | Open live seat map · Count General vs Ladies-only seats at teaser tier · Verify operator rating (>= 4.0★) · Note city vs bypass drop |
| Flights | Open fare-family selection screen · Confirm cabin vs checked bag weight · Flag self-transfer & terminal changes · Check change fees |
| Movies / Events | Open live seat map · Verify N contiguous seats in a good row · Include platform convenience fee + tax in final total |
| Hotels | Check TOTAL stay price incl. taxes/cleaning/resort fees · Confirm free-cancellation cutoff date · Verify check-in / ID policy |

---

## Chapter 7 — Complete Self-Contained Plugin & Skills Source Files

Every file from the universal-ticket-agent plugin is embedded verbatim below. Even if someone receives ONLY this PDF or Word document (with no Git repo or zip attached), they can recreate the full working Antigravity plugin in under 3 minutes.

### 7.0 One-Command Folder Skeleton (Optional Shortcut)

#### Windows (PowerShell)

```powershell
# Windows (PowerShell) — Recreate the complete plugin folder from scratch, then copy globally
$base = "$env:USERPROFILE\.gemini\config\plugins\universal-ticket-agent"
New-Item -ItemType Directory -Force -Path `
  "$base\rules", `
  "$base\skills\universal-ticket-finder\references", `
  "$base\skills\parallel-agent-orchestrator" | Out-Null

# Next, save each of the 5 files from Sections 7.1–7.5 into the matching path under $base:
#   $base\plugin.json
#   $base\rules\AGENTS.md
#   $base\skills\universal-ticket-finder\SKILL.md
#   $base\skills\universal-ticket-finder\references\platform-playbooks.md
#   $base\skills\parallel-agent-orchestrator\SKILL.md
Write-Host "Plugin skeleton created at: $base"
```

#### macOS / Linux (Bash / Zsh)

```bash
# macOS / Linux (Bash / Zsh) — Recreate the complete plugin folder globally
BASE="$HOME/.gemini/config/plugins/universal-ticket-agent"
mkdir -p \
  "$BASE/rules" \
  "$BASE/skills/universal-ticket-finder/references" \
  "$BASE/skills/parallel-agent-orchestrator"

# Next, save each of the 5 files from Sections 7.1–7.5 into the matching path under $BASE:
#   $BASE/plugin.json
#   $BASE/rules/AGENTS.md
#   $BASE/skills/universal-ticket-finder/SKILL.md
#   $BASE/skills/universal-ticket-finder/references/platform-playbooks.md
#   $BASE/skills/parallel-agent-orchestrator/SKILL.md
echo "Plugin skeleton created at: $BASE"
```

### 7.1 plugin.json

Save to: .agents/plugins/universal-ticket-agent/plugin.json  (or replace .agents/plugins/ with ~/.gemini/config/plugins/ for global install)

```json
{
  "name": "universal-ticket-agent",
  "author": "Antigravity Universal Ticket Agent Kit",
  "description": "General-purpose multi-agent ticket search, live verification, and human-in-the-loop booking assistant for trains, buses, flights, movies, events, and hotels on any platform."
}
```

### 7.2 AGENTS.md (Always-On Safety & Verification Rules)

Save to: .agents/plugins/universal-ticket-agent/rules/AGENTS.md  (or replace .agents/plugins/ with ~/.gemini/config/plugins/ for global install)

```markdown
# Universal Ticket Agent Safety & Verification Rules

Always follow these rules whenever searching, comparing, live-checking, or preparing ticket bookings across any website or platform (trains, buses, flights, ferries, movies, concerts, sports events, or hotels).

## 1. Read-Only Search & Human-in-the-Loop Checkout
- Operate strictly in **read-only research mode** by default.
- **NEVER** enter passenger/attendee personal details (PII), government IDs, phone numbers, email addresses, passwords, OTPs, UPI IDs, bank credentials, or card/payment details.
- **NEVER** click final payment, order placement, booking confirmation, or cancellation buttons.
- Hand control back to the user on the open checkout/review tab so the human completes personal details and payment directly.

## 2. Login, Cookies & CAPTCHA Handoff
- **NEVER** attempt to solve, click through, wait out, or bypass CAPTCHAs, anti-bot gates, login walls, or access controls.
- **NEVER** ask users to copy/paste raw browser cookies, OAuth tokens, or passwords into chats, prompts, skill files, or Git repositories.
- Whenever a site requires sign-in, 2FA/OTP, or a CAPTCHA to view live fares or seat maps:
  1. Pause immediately on that exact page.
  2. Ask the user to complete login/CAPTCHA directly inside the **visible browser pane**.
  3. Once the user confirms, resume in the **exact same open tab** (do not open a fresh tab that drops session state).

## 3. Live Verification Over Cached Listings
- Never treat cached search cards, "starting from" teaser prices, or marketing badges (e.g., `"High Chances"`, `"Confirmed or 2x Refund"`, `"Best Deal"`) as confirmed inventory.
- For **trains, flights, and hotels**, always verify exact live availability, fare rules, baggage/cancellation policies, and taxes/fees on the live review/selection page (read-only, without filling PII).
- For **buses, movies, and live events**, always open the live **seat map** at the advertised price tier to verify:
  - Enough **eligible seats** exist for all `N` people (e.g., General vs Ladies-only restrictions on buses; contiguous seats for movies/concerts).
  - Exact tier pricing (catching teaser-tier sellouts where extra seats cost much more).
- For **split-seat or multi-leg itineraries**, verify every single leg has live confirmed inventory `>= N`, and warn clearly whenever a transfer/halt is tight (`<= 5 min` same-train halt or `< 60 min` hub transfer).

## 4. Full Price & Location Transparency
- Always report **base price per ticket** AND **total base price for `N` tickets** separately from optional add-ons (Free Cancellation, travel insurance, meal bundles, convenience fees, GST, resort/city taxes).
- Call out **location/last-mile caveats** when suggesting satellite stations, bypass bus drops, or secondary airports.
- For rail waitlists, distinguish `AVL >= N` (confirmed), `RAC` (guaranteed boarding/shared berth), `GNWL` (general priority), `PQWL`/`RLWL` (small pooled quota, risky for groups), and `REGRET` (closed).

## 5. Smart Parallelism
- Default to **3–4 non-overlapping browser subagents** (using a fast model such as `flash` when supported) unless the user explicitly asks for more.
- Leave idle browser subagents alive so follow-up checks or checkout handoffs reuse open authenticated tabs cleanly.
```

### 7.3 universal-ticket-finder/SKILL.md (6-Phase Runbook)

Save to: .agents/plugins/universal-ticket-agent/skills/universal-ticket-finder/SKILL.md  (or replace .agents/plugins/ with ~/.gemini/config/plugins/ for global install)

```markdown
---
name: universal-ticket-finder
description: >-
  Use this skill when the user asks to search, compare, live-verify, or prepare
  bookings for tickets across any platform — trains, buses, flights, ferries,
  movies, concerts, sports events, or hotels — including parallel browser search,
  on-screen login handoff, live seat-map checks, split/hub routing, and waitlist
  or total-fare breakdowns.
---

# Universal Ticket Finder

A platform-agnostic, 6-phase runbook for finding the **cheapest, genuinely available, live-verified** tickets for a solo traveler or group on any booking website worldwide.

## Platform Playbooks
Before navigating a specific website, read [references/platform-playbooks.md](./references/platform-playbooks.md) for URL patterns, guest-vs-login notes, Allowlist domains, and a 6-field template for onboarding any new platform.

---

## Phase 1: Intake (Any Ticket Category)

Extract or clarify these 7 details:
1. **Category:** Train / Bus / Flight / Ferry / Movie / Live Event / Hotel.
2. **Origin / Venue & Destination:** Expand major cities to practical nearby options (e.g., all city rail stations, secondary airports, nearby cinemas/venues).
3. **Date(s) & Time Window:** Exact date(s), day of week, morning/overnight/showtime preference.
4. **Group Size (`N`):** Crucial for verifying `AVL >= N` on every leg and contiguous seating.
5. **Budget Ceiling:** Target price per ticket (and whether taxes/last-mile travel count inside the cap).
6. **Class / Tier / Constraints:** e.g., rail `3E`/`3A`/`SL`/`CC`, bus AC Sleeper vs Seater & Ladies-only eligibility, flight cabin bag vs checked bag, movie row/format (IMAX/2D), hotel free-cancellation requirement.
7. **Platform(s):** User-named sites, or suggest guest-friendly discovery sites first when the official site enforces login/CAPTCHA.

## Phase 2: Guest-First + On-Screen Login Strategy

1. **Try Guest Mode First:** Many comparison platforms expose live prices, seat counts, and seat maps without signing in (e.g., Goibibo, Google Flights, Skyscanner, RedBus, Booking.com).
2. **On-Screen Login Handoff (Never Ask for Cookies):** If the target platform requires login, 2FA/OTP, or a CAPTCHA:
   - Stop immediately on the login/CAPTCHA screen.
   - Ask the user to sign in directly in the **visible browser pane**.
   - Wait for the user's reply, then **resume in that exact same browser subagent/tab** (`send_message`) so the authenticated browser session stays intact.
   - Do **not** launch a brand-new tab or ask the user to paste raw cookies or passwords into chat.

## Phase 3: 3–4 Parallel Shard Fan-Out

Use the `parallel-agent-orchestrator` skill to split independent searches across **3–4 non-overlapping browser shards** adapted to the category:

| Category | Shard 1 | Shard 2 | Shard 3 | Shard 4 |
|---|---|---|---|---|
| **Trains** | Direct routes & longer-route quotas | Same-train split-seat & mixed classes (`SL+3E`, `SL+3A`) | Nearby hub transfers (`D` & `D+1`) | Direct AC bus fallback |
| **Buses** | Platform A (sorted cheapest) | Platform B price cross-check | High-rated (`>= 4.0★`) sleepers | Nearby departure/drop stops |
| **Flights** | Direct flights | 1-stop budget carriers | Nearby/alternate airports | Adjacent dates (`D-1` / `D+1`) |
| **Movies / Events** | Primary ticketing platform | Secondary platform / direct cinema | Earlier/later showtimes | Nearby theaters / seat tiers |
| **Hotels** | City center (`Free Cancel`) | Budget/near-transit picks | Alternate OTA price check | Total-with-tax comparison |

## Phase 4: Category-Specific Live Verification Checklist

Never trust search-result cards alone. Open the live preview or seat map for every finalist:

- **Trains:**
  - Verify exact live status on the review/preview page: `AVL <count>`, `RAC <num>`, `GNWL`, `PQWL`, `RLWL`, or `REGRET`.
  - On split-seat or 2-train combos, verify `AVL >= N` on **every single leg** and note exact halt/transfer duration (warn on `<= 5 min` same-train halts or `< 60 min` hub transfers).
  - Separate base fare from optional Free Cancellation / insurance add-ons.
  - Note partial-WL risk for groups and last-mile cab distance for satellite stations.
- **Buses:**
  - Open the live **seat map** at the cheapest advertised tier.
  - Count **General** vs **Ladies-only** seats actually left at that price; if only 2 cheap seats remain for 3 people, compute the true mixed-tier total.
  - Record operator rating (`>= 4.0★` preferred), boarding pickup point(s), and exact city vs bypass drop point.
- **Flights:**
  - Click through to the fare-family / review screen (before passenger details).
  - Check **cabin vs checked baggage**, seat-selection fees, layover airport/terminal changes, and refund/change penalties.
- **Movies & Live Events:**
  - Open the live seat map to verify **`N` contiguous seats** in a good viewing zone.
  - Check final checkout fee preview (convenience fee + tax + dynamic/platinum pricing).
- **Hotels:**
  - Verify **all-in stay total** (nightly rate × nights + taxes + resort/cleaning fees), free-cancellation deadline, and check-in/ID rules.

## Phase 5: Clear Decision Output

Present one concise, synced answer:
1. **Top Bottom-Line Picks:** Cheapest Confirmed, Best Overall Value, Easiest/Zero-Hassle, Best Backup.
2. **Live-Verified Confirmed Table (`AVL >= N`):** Name/Operator, Route/Venue & Timings, Drop/Location Note, Class/Tier & Booking Type, Live Seat Count per leg, Base Fare (1 ticket / `N` tickets).
3. **Backup / Waitlist Odds Table (if sold out):** Realistic odds (e.g., `RAC` vs `GNWL` vs `PQWL`/`RLWL`).
4. **Ruled-Out Traps:** Stale cached cards, single-seat split bottlenecks (`AVL 1` on Leg 2), sold-out teaser tiers, Ladies-only mismatches, poor ratings (`< 3.5★`), hidden fees, or cancelled services.
5. **Ready-to-Book Handoff:** Direct URLs to each winning leg/page + confirm the winning tab is left open in the browser pane for the user to sign in, uncheck optional upsells, enter details, and pay manually.

## Phase 6: Final Pre-Send Validation
- Every "Confirmed" item has live-verified availability `>= N` across **all** legs/seats.
- Group totals equal the exact sum for all `N` travelers (including mixed-tier pricing when applicable).
- No real cookies, credentials, OTPs, or personal PII appear anywhere in the output.
```

### 7.4 platform-playbooks.md (25+ Global Platforms)

Save to: .agents/plugins/universal-ticket-agent/skills/universal-ticket-finder/references/platform-playbooks.md  (or replace .agents/plugins/ with ~/.gemini/config/plugins/ for global install)

````markdown
# Universal Booking Platform Playbooks

Use this reference to configure your Antigravity **Browser Allowlist** and guide browser agents across **any** ticket booking site worldwide.

> **Note:** URLs and UI flows change over time. Always verify the rendered origin, destination/venue, date, passenger count, class/tier, and total price on screen.

---

## 1. Trains (India & Worldwide)

| Platform | Allowlist Host | Auth Mode | Live-Check Notes |
|---|---|---|---|
| **Goibibo Trains** | `www.goibibo.com` | Guest search + live review | Listing cards cache stale availability; always verify `/trains/review/d/` (`query=SRC-DST-YYYYMMDD-TRAIN-CLASS-GN&boardingStn=BOARD`). Watch out for optional Free Cancellation toggle. |
| **IRCTC** | `www.irctc.co.in` | **On-screen login + CAPTCHA** | Official base fares (zero OTA markup). Pause on login/CAPTCHA so the user signs in directly in the browser pane. |
| **Ixigo Trains** | `www.ixigo.com` | Guest search (login at checkout) | Good alternate-station suggestions & WL trend cross-checks. |
| **ConfirmTkt** | `www.confirmtkt.com` | Guest search | Useful for split-ticket discovery; never present probability % as confirmed seats. |
| **MakeMyTrip Rail** | `www.makemytrip.com` | Guest search | Compare base fare separately from guarantee/cancellation add-ons. |
| **Trainline / Omio** | `www.thetrainline.com`, `www.omio.com` | Guest search | Check split-ticket savings, non-refundable vs flex rules, station changes, and booking fee. |
| **Eurostar / DB / SNCF** | `www.eurostar.com`, `int.bahn.de`, `www.sncf-connect.com` | Guest search | Check seat-reservation requirement, luggage allowance, and cross-station transfers. |
| **Amtrak / 12Go** | `www.amtrak.com`, `12go.asia` | Guest search | Verify Coach vs Business vs Sleeper berth type, dynamic fare buckets, and ID/passport rules. |

## 2. Buses

| Platform | Allowlist Host | Auth Mode | Live-Check Notes |
|---|---|---|---|
| **Goibibo Bus** | `www.goibibo.com` | Guest search + live seat map | Always open **Select Seats** to count General vs Ladies-only seats at the teaser fare. Check city center vs bypass drop points. |
| **RedBus** | `www.redbus.in` | Guest search + live seat map | Largest inventory in India; verify operator rating (`>= 4.0★`), live seat colors (General vs Ladies), and boarding landmarks. |
| **AbhiBus** | `www.abhibus.com` | Guest search + live seat map | Good price cross-check and state-RTC bus coverage. |
| **FlixBus / Greyhound / Wanderu** | `www.flixbus.com`, `www.greyhound.com`, `www.wanderu.com` | Guest search | Check bag-size limits, dynamic seat-selection fees, and suburban vs downtown pickup stops. |

## 3. Flights

| Platform | Allowlist Host | Auth Mode | Live-Check Notes |
|---|---|---|---|
| **Google Flights** | `www.google.com` | Guest search | Fast baseline across carriers & adjacent-date calendars; verify baggage tier on carrier link. |
| **Skyscanner / Kayak** | `www.skyscanner.net`, `www.kayak.com` | Guest search | Good multi-OTA comparison; watch for self-transfer warnings and hidden OTA fees. |
| **MakeMyTrip / Goibibo / Cleartrip** | `www.makemytrip.com`, `www.goibibo.com`, `www.cleartrip.com` | Guest search (login for coupons) | Check base fare + convenience fee before discounts; verify cabin vs checked bag weight. |

## 4. Movies & Live Events

| Platform | Allowlist Host | Auth Mode | Live-Check Notes |
|---|---|---|---|
| **BookMyShow** | `in.bookmyshow.com` | Guest seat-map preview (login at checkout) | Verify `N` contiguous seats, screen format (2D/3D/IMAX), row distance, and convenience fee preview. |
| **District / Paytm Insider** | `www.district.in`, `insider.in` | Guest listing (login for checkout) | Compare event tier inclusions (standing vs seated), entry timings, and refund policy. |
| **Ticketmaster / Fandango / StubHub** | `www.ticketmaster.com`, `www.fandango.com`, `www.stubhub.com` | Guest browse / **on-screen login for verified resale** | Always inspect **all-in price with fees** and check obstructed-view / mobile-transfer notes. |

## 5. Hotels & Stays

| Platform | Allowlist Host | Auth Mode | Live-Check Notes |
|---|---|---|---|
| **Booking.com / Agoda** | `www.booking.com`, `www.agoda.com` | Guest search | Always compare **total stay price including taxes**, free-cancellation cutoff date, and breakfast inclusion. |
| **MakeMyTrip Hotels** | `www.makemytrip.com` | Guest search | Check base + GST + pay-at-hotel vs prepay cancellation rules. |
| **Airbnb** | `www.airbnb.com` | Guest search | Check total price after cleaning/service fees and house check-in rules. |

---

## 6. Bring-Your-Own-Platform Template (Add Any Site in 2 Minutes)

Copy this 6-field block below for any regional or specialty booking site:

```markdown
### <Platform Name>
- **Allowlist Domain:** `www.example.com`
- **Category:** Train / Bus / Flight / Event / Hotel / Ferry
- **Search URL Pattern:** `https://www.example.com/search?from=<SRC>&to=<DST>&date=<YYYY-MM-DD>&pax=<N>`
- **Auth Mode:** Guest-first | On-screen login required | CAPTCHA expected at checkout
- **Live Verification Step:** Which preview page or seat-map button exposes real-time price & seat count?
- **Common Teaser Traps:** (e.g., hidden booking fees, Ladies-only tiers, pre-checked insurance, dynamic surge)
```
````

### 7.5 parallel-agent-orchestrator/SKILL.md (3-4 Shard Orchestration)

Save to: .agents/plugins/universal-ticket-agent/skills/parallel-agent-orchestrator/SKILL.md  (or replace .agents/plugins/ with ~/.gemini/config/plugins/ for global install)

```markdown
---
name: parallel-agent-orchestrator
description: >-
  Use this skill when searching multiple routes, dates, classes, venues, or
  booking platforms in parallel using 3–4 browser subagents, handling on-screen
  login handoffs without losing session tabs, preventing SPA timeouts, and
  syncing live verified results into one decision table.
---

# Parallel Browser Agent Orchestrator

A reusable coordination pattern for running **3–4 live browser checks simultaneously** and merging verified results fast without redundant clicks, timeouts, or lost login sessions.

---

## 1. Pick the Right Parallelism
- **Sweet spot: 3–4 non-overlapping browser subagents**, pinned to a fast model (`flash` when supported).
- Only scale above 4 if the user explicitly asks AND every shard is genuinely independent — excessive parallel tabs slow down rendering and trigger site rate limits or anti-bot gates.
- Every shard must own a **strictly disjoint slice** (by route, hub, departure window, platform, or date).

## 2. Subagent Brief Checklist
Include these 5 items in every delegated browser prompt:
1. **Exact Shard Scope:** Name the exact routes, trains, venues, or platform URLs to check — and what *other* agents cover so it never duplicates work.
2. **Completion Format:** Request a compact structured table (live status, exact base price for 1 and `N`, key restrictions/halt/location notes).
3. **Read-Only + Safety Rule:** Zero PII, zero payment, stop immediately on CAPTCHA/bot block (`BLOCKED`), pause for human **on-screen login** when required.
4. **Fast Shortcut URLs:** Provide direct search/review URL patterns when known so the agent skips slow form filling.
5. **Freshness Requirement:** Clearly label cached listing values vs freshly verified live review/seat-map output.

## 3. On-Screen Login Session Continuity
- When a browser subagent pauses for **login, 2FA/OTP, or CAPTCHA**:
  1. Ask the user to complete it directly in that visible browser tab.
  2. Call `send_message` on the **existing subagent `conversationId`** to resume in the exact same open tab.
  3. **Never** kill and spawn a replacement browser subagent after login — that discards the authenticated session state!

## 4. Keep Heavy Booking SPAs Fast & Timeout-Free
Modern travel/ticketing sites render 50–100+ cards and heavy React/Next.js trees:
- Set a wide desktop viewport immediately (e.g., `1400x900`) so filters, calendars, and seat maps are not clipped.
- Apply sidebar filters early (`Available only`, target class/tier, AC, sort low-to-high) to cut DOM size.
- **Avoid** broad `page.getByText(...).first()` or `.count()` across huge unfiltered DOM trees — use scoped locators (`page.locator('button, li').filter({ hasText: '...' })`) or single `body.innerText()` extraction.
- Jump straight to **direct review/price preview URLs** via `page.goto(...)` instead of slow modal-click + `goBack()` loops.

## 5. Reactive Syncing & Conflict Resolution
- **Do NOT poll** in a loop after spawning subagents — wait for reactive completion messages.
- If the user asks to hurry while shards are still running, send a brief `SPEED UPDATE` asking active shards to return verified findings within 1–2 steps.
- **Leave idle browser subagents open** (zero token cost when idle; preserves tabs for follow-up `"open the winning option"` requests).
- **Verify against host-observed facts** (`visited_origins`, `blocked_origins`, screenshots) before stating results as verified.
- **Resolve time conflicts by newest live check:** If Shard A saw `AVL 13` at 11:45 and Shard B saw `RLWL 13` at 13:09, always display the **newest live status** with a quick freshness note.
```

---

## Chapter 8 — Ready-to-Use Prompt Playbook (8 Fill-in-the-Blank Prompts)

Copy any prompt below directly into Google Antigravity and replace the <BRACKETED> placeholders:

#### Prompt 1 — 4-Agent Group Train Search (Fastest + Cheapest)

```text
Find the cheapest confirmed seats for <3> people from <ORIGIN> to <DESTINATION> on <DATE> in <3E, 3A, or SL> using <Goibibo / IRCTC>. Run 4 parallel browser agents across non-overlapping shards: (1) direct trains & longer-route quotas, (2) same-train split tickets, (3) nearby hub transfers (D and D+1), and (4) direct AC buses as fallback. Live-verify every finalist on review pages and seat maps — never trust cached cards. Show base fare for 1 person and all <3>, and stop before payment.
```

#### Prompt 2 — Ultra-Budget Sweep (Target Cap e.g. ₹700 / $50)

```text
Find the cheapest genuinely confirmed (AVL >= <N>) way from <ORIGIN> to <DESTINATION> on <DATE> for <N> people around <BUDGET>/person. Check economy/sleeper tiers, mixed splits (e.g. SL+3E / SL+3A), hub connections, and >= 4.0★ direct AC buses. Include estimated last-mile cab/auto cost if arriving at a satellite station or bypass drop.
```

#### Prompt 3 — On-Screen Login Flow (IRCTC / Member-Only Platforms)

```text
Open <PLATFORM> and search <ORIGIN> to <DESTINATION> on <DATE> for <N> travelers. If a login wall, OTP/2FA, or CAPTCHA appears, pause immediately and tell me so I can sign in on-screen in the browser pane. After I confirm, continue checking live fares in that EXACT same open tab.
```

#### Prompt 4 — Waitlist & Quota Reality Check (Trains)

```text
Check live review-page status (NOT cached search listings) for trains <TRAIN NUMBERS> from <ORIGIN> to <DESTINATION> on <DATE> in <SL, 3E, 3A>. Separate AVL, RAC, GNWL, PQWL, RLWL, and REGRET, and rank realistic confirmation odds for <N> people travelling together.
```

#### Prompt 5 — Direct AC Bus Seat-Map Sweep

```text
Search <RedBus / Goibibo Bus / FlixBus> for direct AC buses from <CITY A> to <CITY B> on <DATE> sorted lowest price first. Filter >= 4.0★ operators, open the live seat map on the top 5 cheapest buses, count General vs Ladies-only seats at the advertised fare, and verify exact pickup/drop points for <N> seats.
```

#### Prompt 6 — Multi-Platform Flight Comparison

```text
Run 3 parallel browser agents on Google Flights, Skyscanner, and <MakeMyTrip / airline site> for <ORIGIN AIRPORT> to <DESTINATION AIRPORT> on <DATE> (<N> travelers). Compare direct vs 1-stop options, cabin vs checked bag limits, self-transfer warnings, and real total checkout fare (before payment).
```

#### Prompt 7 — Movies & Live Events (Contiguous Seats)

```text
Check <BookMyShow / Ticketmaster / Fandango> for <MOVIE OR EVENT> in <CITY> on <DATE> using 3 parallel agents across showtimes or platforms. Open live seat maps to find <N> contiguous seats in a good middle-row zone, and compare total price INCLUDING convenience fees and taxes.
```

#### Prompt 8 — Hotels All-In Tax Comparison (Or Onboard a New Site)

```text
Compare Booking.com, Agoda, and <MakeMyTrip / Airbnb> in parallel for <CITY> (<CHECK-IN> to <CHECK-OUT>, <N> guests, budget <BUDGET>/night). Show ALL-IN total stay price (incl. taxes, cleaning & resort fees), free-cancellation cutoff date, and guest rating. (Dev tip: swap this to ask the agent to append a new 6-field site entry to platform-playbooks.md!)
```

---

## Chapter 9 — Troubleshooting, Performance Tuning & Responsible Use

### 9.1 Quick Troubleshooting Table

| Symptom / Issue | Likely Cause | Exact Fix |
| --- | --- | --- |
| Listing said AVL 27, checkout says GNWL 65 | Search results serve stale cached snapshots | Always verify on live review/checkout preview pages & bus seat maps |
| Browser agent times out on large travel SPA | Heavy DOM (50–100+ cards) + slow getByText queries | Set viewport 1400x900, apply sidebar filters early, use scoped locators or direct review URLs |
| Logged-in session disappeared on resume | A new browser subagent was spawned instead of resuming | Always call send_message on the EXISTING idle browser subagent conversationId |
| Tabs feel sluggish or site rate-limits requests | Too many concurrent browser tabs (6–10+) | Stick to the 3–4 parallel shard sweet spot using a fast model (flash) |
| Cheap split ticket fails for group of N | Leg 2 only has AVL 1 or AVL 2 remaining | Check live AVL >= N independently on every single segment |
| Checkout price suddenly jumped ₹240+/pax | Pre-checked upsells (Free Cancellation, insurance, meals) | Explicitly uncheck optional add-ons to verify true base fare + mandatory fees |
| Plugin doesn't appear in Skills & Customizations | Wrong folder nesting or invalid JSON/YAML frontmatter | Confirm path is .agents/plugins/universal-ticket-agent/plugin.json, validate JSON, keep AGENTS.md frontmatter-free |

### 9.2 Responsible Automation & Final Pre-Booking Checklist

- ☐ Zero secrets shared — never paste passwords, OTPs, UPI IDs, card numbers, or raw session cookies into chats or repos.
- ☐ Respect site protections — pause cleanly on CAPTCHAs and anti-bot gates; complete login manually in the visible browser pane.
- ☐ Verify live right before paying — peak holiday seats can flip from AVL 13 to RLWL 13 in under an hour.
- ☐ Check exact stations/stops & transfers — verify boarding station, satellite/bypass drop distance, and halt buffers (warn if <= 5 min on same train or < 60 min across trains).
- ☐ Confirm refund & baggage rules — uncheck paid add-ons you don't need and review cancellation cutoffs before hitting Pay.
- ☐ Share the kit cleanly — distribute this guide and the .agents/plugins/universal-ticket-agent/ folder; never commit personal .env files or local machine paths.

> [!TIP]
> **Quick Link: Managing Antigravity Official Docs**
> For the latest Antigravity releases, CLI reference, hooks, and MCP server options, browse https://antigravity.google/llms.txt (append .md to any docs page URL to read its clean Markdown mirror).
