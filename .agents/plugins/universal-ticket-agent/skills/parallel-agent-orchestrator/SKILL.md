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
