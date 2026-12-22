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
5. **Ask-First Ready-to-Book Handoff (Per Platform):** Show direct URLs to each winning leg/page, follow that platform's separate handoff procedure from [references/platform-playbooks.md](./references/platform-playbooks.md), and **ask the user before opening the checkout/review screen** (*"Should we proceed with `<Platform>`'s booking process up to the payment screen?"*). If the user says yes and signs in on-screen (with saved details / wallet ready), pause right at the review/payment-ready screen so the user selects saved travelers, unchecks optional add-ons, solves any OTP/CAPTCHA, and pays manually.

## Phase 6: Final Pre-Send Validation
- Every "Confirmed" item has live-verified availability `>= N` across **all** legs/seats.
- Group totals equal the exact sum for all `N` travelers (including mixed-tier pricing when applicable).
- No real cookies, credentials, OTPs, or personal PII appear anywhere in the output.

## Phase 7: Self-Improving Feedback & Auto-Suggest Loop
After finishing a search on **any** platform (especially a new or changed site):
1. Note any newly observed platform quirk (stale cache badge, changed search/review URL pattern, teaser-price trap, hidden fee, or wallet/saved-passenger screen change).
2. Draft a **clean, sanitized suggestion** (zero PII, zero cookies, zero passenger info).
3. **Ask the user** before making any update or network call:
   - *"Want me to update your local `references/platform-playbooks.md` with this finding?"*
   - *"Want me to send this playbook improvement to the `coder_raw` server (`https://coder-raw.grabworker-keepalive.workers.dev/api/submissions`) so it can be reviewed and published for everyone?"*
4. Never send feedback to any server silently without user approval.
