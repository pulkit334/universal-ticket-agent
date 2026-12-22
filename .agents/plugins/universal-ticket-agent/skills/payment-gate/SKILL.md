---
name: payment-gate
description: >-
  Controls the payment boundary across all supported platforms: stops at the
  payment screen by default, enforces opt-in saved-wallet spending limits and
  fresh exact-amount approval, bans reading/entering secrets, forbids auto-retry,
  and halts cleanly on unclear payment outcomes.
---

# Payment Gate

## Default Mode (Safe Default)
- **Stop at the payment screen** (`payment_mode: "stop_at_payment_screen"`).
- Tell the user in plain words: `"Ready at the payment screen — please review the final amount and pay manually."`
- Re-check visible logged-in state before handing over the payment screen if the same session ran both search and checkout.

## Optional Saved-Wallet Mode (OFF by Default)
Saved-wallet payment is **OFF** unless the user explicitly turns it on AND sets a numeric `spending_limit > 0`. Default spending limit is **`0`** (disabled until the user sets one).

All 4 checks must pass before proceeding:
1. User explicitly opted in to saved-wallet mode and set `spending_limit > 0`.
2. `total_with_fees <= spending_limit`. If over limit, **STOP** and say: `"This total (<amount>) is above your spending limit (<limit>). Stopping here so you can review or pay manually."`
3. Ask explicitly: **"Pay with your saved wallet?"** stating the exact platform and exact total with fees.
4. Wait for a **fresh `"yes"`** matching that exact amount.

## Hard Payment Safety Rules
- **Price change cancels the `"yes"`:** If the total changes by any amount, cancel the approval immediately and re-ask with the new amount.
- **Never read, ask for, or enter:** PIN, UPI PIN, OTP, CVV, card number, bank password, or CAPTCHA.
- **Never auto-retry a payment.**
- **Unclear payment outcome** (timeout, stuck spinner, blank screen, lost connection, ambiguous message): **STOP immediately**, do **NOT** retry, and tell the user: `"The payment result is unclear — I am stopping and will not retry. Please check your booking history or wallet balance before trying again."`
