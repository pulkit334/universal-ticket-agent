---
name: booking-confirm
description: >-
  Enforces the mandatory pre-booking confirmation gate on every supported
  platform before proceeding toward checkout, and cancels prior approval if
  fare, availability, or cancellation terms change.
---

# Booking Confirmation Gate

Applies on **EVERY** supported platform (`redbus`, `abhibus`, `makemytrip`, `goibibo`, `cleartrip`, `confirmtkt`, `ixigo`, `paytm`). IRCTC is blocked and never reaches this step.

## Required Summary (Before Asking)
Always display these 5 items in plain language:
1. **Platform** (e.g., Goibibo, RedBus)
2. **Journey / show / stay** (route or venue, date, time, operator/number, class or seat tier)
3. **Travellers** (count and seat eligibility notes — no unnecessary PII)
4. **Total with mandatory fees** (base fare + taxes/fees; optional add-ons listed separately)
5. **Cancellation terms** (refundable / partial / non-refundable and cutoff window)

## Exact Confirmation Question
Ask the user **word-for-word** and wait for an explicit `"yes"`:

> **"Can we book with this process?"**

## Gate Rules
- **No / Decline / Silence / Ambiguous reply:** Stop immediately. Do not advance.
- **Price, seat, or term change after `"yes"`:** Cancel the previous `"yes"` immediately (`price_changed_after_yes: true`, `proceed_allowed: false`), display the new total/terms, and re-ask **"Can we book with this process?"** from scratch.
- Record the decision logically matching `schemas/booking_confirmation.schema.json`.
