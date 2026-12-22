---
name: split-route-arbitrage
description: >-
  Discovers confirmed, cheaper same-vehicle split-ticket or hub-hopper
  itineraries (A->Hub + Hub->B) on supported platforms when direct routes are
  waitlisted, sold out, or overpriced, then validates every leg live.
---

# Split-Route Arbitrage Skill

Model-agnostic workflow for finding confirmed intermediate-segment split tickets when direct `A -> B` routes are waitlisted, sold out, or above budget.

> **Platform rule:** Follow `rules/AGENTS.md` and `injection-guard`. **IRCTC is excluded and not supported** — run split-route checks only on allowed platforms listed in `plugin.json`.

## 4-Step Workflow
1. **Direct baseline (`A -> B`):** Record direct fare, class/tier, duration, and live availability status. Confirm whether the user accepts same-vehicle splits (stay on board, possible seat change) or cross-vehicle hub transfers (`>= 60 min` rail/bus buffer, `>= 180 min` domestic flight self-transfer).
2. **Pick 1–3 high-quota intermediate hubs:** Choose major junctions along the corridor (e.g., `CNB`, `PRYJ`, `DDU`, `BRC`, `NGP`, `BZA` for rail; major connecting hubs for flights/buses).
3. **Verify both legs live:** Check `A -> Hub` AND `Hub -> B` independently using `parallel-agent-orchestrator` (or sequentially if the runtime is single-threaded). Confirm `available_count >= N` on **every** leg, compute exact halt/transfer minutes, combined fare per pax, and total fare with mandatory fees.
4. **Rank & hand off via gates:** Prioritize all-legs-confirmed > same-vehicle split > lowest total with fees > safest buffer. Output structured JSON matching `schemas/ticket_result.schema.json` with `is_split_route: true`, then pass the winning option to `booking-confirm` (`"Can we book with this process?"`) and `payment-gate`.

## Warnings to Always Include
- Two split tickets create two separate PNRs/bookings — re-verify Leg 2 immediately before paying either leg.
- Missed cross-vehicle self-transfers are not protected by carriers.
- Report only verified HTTPS URLs stripped of tracking tokens or session data.
