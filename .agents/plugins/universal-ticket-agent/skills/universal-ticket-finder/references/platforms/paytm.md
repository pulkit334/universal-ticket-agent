# Paytm Tickets Playbook

- **Status:** `untested`
- **Last tested:** `never`
- **Allowed domains:** `tickets.paytm.com`, `paytm.com`
- **Terms on automation:** Review Paytm Terms of Service before automating. Operate only in interactive human-assisted mode; pause on login, OTP, PIN, or CAPTCHA.

## Steps
1. Open Paytm Tickets in the user's browser session and check visible account/profile UI.
   - If logged out, say: `"Log in to Paytm on your phone as usual and tell me when you're done."`
2. Search buses, flights, trains, or movies/events.
3. Open the live seat map / review screen to confirm seat eligibility, total with convenience fees/taxes, and cancellation policy.
4. Present the booking summary and ask exactly: **"Can we book with this process?"**
5. After `"yes"`, re-check login state and **stop at the payment screen** (default). Never read or enter UPI PIN, wallet PIN, OTP, or CVV.

## Known Quirks & Traps
- Untested end-to-end — cashback coupons often do not reduce upfront payable total; always confirm actual total with fees.
