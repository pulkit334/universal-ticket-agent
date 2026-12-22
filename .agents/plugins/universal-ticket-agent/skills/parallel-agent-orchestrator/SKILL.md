---
name: parallel-agent-orchestrator
description: >-
  Model-agnostic coordination pattern for running 3–4 disjoint ticket-search
  checks in parallel (or sequentially when a runtime lacks subagents) while
  preserving logged-in browser sessions and avoiding stale conflicts.
---

# Parallel Agent Orchestrator

Works on any runtime that can run parallel browser tasks — and gracefully falls back to sequential execution on single-session runtimes.

## 1. Parallelism Guidelines
- Recommended: **3–4 non-overlapping slices** (direct routes, split-route hubs, alternate times/airports, alternate supported platforms).
- Never include **IRCTC** in any shard.
- Every shard obeys `AGENTS.md`, `injection-guard`, and the **one platform per session** rule.

## 2. Shard Brief Checklist
1. Exact disjoint scope (route, operator, hub, or platform).
2. Output format conforming to `schemas/ticket_result.schema.json`.
3. Read-only search mode: zero PII entry, zero payment, pause on login/CAPTCHA.
4. Freshness note: clearly distinguish cached listing cards from live verified review pages or seat maps.

## 3. Session Continuity (Phone & Desktop)
- When a task pauses for login, OTP, or CAPTCHA, keep that browser session alive.
- Resume inside the **exact same session/tab** once the user says they are done — never start a fresh tab that loses login state and never ask for copied cookies.
- Give plain-language progress updates (e.g., `"Logged in ✓ — checking live seats."`).

## 4. Merging & Conflict Resolution
- If two checks return different availability counts for the same itinerary, keep the **newest live-verified status** and flag the change clearly.
- If a price increased, cancel any earlier `"yes"` and re-run `booking-confirm`.
