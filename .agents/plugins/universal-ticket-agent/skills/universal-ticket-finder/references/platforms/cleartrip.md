# Cleartrip Playbook

- **Status:** `untested`
- **Last tested:** `never`
- **Allowed domains:** `www.cleartrip.com`, `cleartrip.com`
- **Terms on automation:** Review Cleartrip Terms of Service before automating. Operate only in interactive human-assisted mode; pause on login, OTP, or CAPTCHA.

## Steps
1. Open Cleartrip in the user's browser session and check visible account/profile UI.
   - If logged out, say: `"Log in to Cleartrip on your phone as usual and tell me when you're done."`
2. Search flights or hotels for the target date and traveller count.
3. Open the live fare/review screen to confirm baggage weight, convenience fees, taxes, and cancellation policy.
4. Present the booking summary and ask exactly: **"Can we book with this process?"**
5. After `"yes"`, re-check login state and **stop at the payment screen** (default).

## Known Quirks & Traps
- Untested end-to-end — verify final taxes and cabin vs checked baggage limits directly on the review screen.
