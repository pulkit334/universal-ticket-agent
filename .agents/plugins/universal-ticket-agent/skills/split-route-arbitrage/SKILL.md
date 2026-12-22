---
name: split-route-arbitrage
description: Discovers confirmed, cheaper same-vehicle split-ticket or hub-hopper itineraries (e.g., A->Hub + Hub->B) when direct routes are waitlisted, sold out, or overpriced, then validates every leg live and outputs schema-checked JSON.
---

# Split-Route Arbitrage Skill

Direct routes between major cities frequently show **Waitlist (`GNWL`/`PQWL`/`RLWL`)**, **Sold Out**, or surge pricing — even while the **exact same train, bus, or corridor** still holds confirmed quota seats on intermediate segments.

This skill systematically uncovers **confirmed, lower-cost split-ticket and hub-hopper itineraries** across trains, buses, and flights while enforcing strict safety and transfer-risk checks.

> **Security Note:** Always obey `rules/AGENTS.md` (read-only search, zero PII/payment, no CAPTCHA bypass, OWASP LLM01 untrusted-DOM defense, and strict domain allowlist).

---

## When to Activate

Trigger this skill whenever:
- Direct `A -> B` inventory is `WAITLIST_*`, `SOLD_OUT`, `REGRET`, or above the user's budget.
- Group size `N >= 2` cannot get confirmed contiguous/same-coach seats on a single ticket.
- The user asks for *"cheap alternatives"*, *"split booking"*, *"break journey"*, or *"same-train split"* options.

---

## 4-Step Execution Workflow

### Step 1: Establish Direct Baseline (`A -> B`)
1. Record the best direct `A -> B` fare, class/tier, duration, and exact availability status (e.g., `WAITLIST_GNWL 28` or `INR 1,850`).
2. Confirm whether the user accepts:
   - **Option A — Same-vehicle split (preferred):** Passenger stays on the exact same train/bus number (`A -> Hub` + `Hub -> B`), possibly switching berths/seats during the halt.
   - **Option B — Hub-hopper transfer:** Two different vehicles with an explicit transfer buffer (at least `60 min` rail/bus, `180 min` domestic flight self-transfer).

### Step 2: Select 1–3 High-Quota Intermediate Hubs
Identify major junction cities/airports directly along the corridor where pooled quotas reset:
- **Trains (example patterns):** Major divisional junctions, state capitals, or crew-change stations with `>= 5 min` scheduled halts (e.g., Kanpur `CNB`, Prayagraj `PRYJ`, Pt. DD Upadhyaya `DDU`, Vadodara `BRC`, Nagpur `NGP`, Vijayawada `BZA`).
- **Flights:** Major connecting hubs with frequent low-cost departures (verify baggage re-check requirements on self-transfers!).
- **Buses:** Expressway junctions or satellite drop/pickup hubs (always record last-mile distance to city center).

### Step 3: Fan Out Parallel Browser Subagents
Spawn **3 non-overlapping browser subagents** (use `Model: "flash"` when available) via `parallel-agent-orchestrator`:
- **Agent 1:** Direct `A -> B` nearby stations + class fallback check (e.g., `3E` vs `3A` vs `SL` or alternate origin/destination terminals).
- **Agent 2:** `A -> Hub` live availability for top 1–2 hubs (verify `available_count >= N`).
- **Agent 3:** `Hub -> B` live availability matching the **same operator/train number** (or safe transfer window) for `available_count >= N`.

For each candidate pair:
- Confirm **both** legs have live `CONFIRMED` availability `>= N` on the actual selection screen — never extrapolate from one leg!
- Compute `halt_or_transfer_minutes` between `leg1.arrival_iso` and `leg2.departure_iso`.
- Compute `combined_fare_per_pax = leg1.fare_per_pax + leg2.fare_per_pax` and `combined_total_fare = combined_fare_per_pax * N`.
- Add clear `caveats[]` whenever:
  - `same_vehicle == true` and `halt_or_transfer_minutes <= 5` (note: passenger stays on board, seat change may be needed mid-halt).
  - `same_vehicle == false` and transfer buffer `< 60 min` rail/bus or `< 180 min` flight (**mark HIGH RISK**).
  - Hub/destination is a satellite station (include approximate distance in km).
  - Mixed classes are used (e.g., `SL` leg 1 + `3A` leg 2).

### Step 4: Rank & Output Schema-Validated JSON
Rank itineraries in this strict priority order:
1. **All legs `CONFIRMED` (`available_count >= N`)** — beats any waitlisted direct option.
2. **Same-vehicle split** — beats cross-vehicle transfer at similar cost.
3. **Lowest `total_fare`** (within user budget).
4. **Shortest total duration & safest transfer buffer**.

Output:
1. A clean human-readable comparison table showing **Per-Pax Fare**, **Group Total (`N` pax)**, **Leg 1 Status**, **Leg 2 Status**, **Same-Vehicle / Transfer Buffer**, and **Savings vs Direct**.
2. A structured JSON block conforming strictly to `schemas/ticket_result.schema.json` with `is_split_route: true` and populated `legs[]`.
3. Leave the top candidate tab(s) open for human-in-the-loop checkout (never fill PII or pay!).

---

## Safety & Guardrails
- **Separate-PNR warning:** Always remind the user that two split tickets generate two separate PNRs/bookings — if booking Leg 1 succeeds, confirm Leg 2 availability immediately before paying either, and note that missed self-transfers between different vehicles are not protected by carriers.
- **No fabricated URLs or prices:** Copy only verified HTTPS links observed in the browser, stripped of any session tokens or tracking PII.
