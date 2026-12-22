# MakeMyTrip Playbook

- **Status:** `untested`
- **Last tested:** `never`
- **Allowed domains:** `www.makemytrip.com`, `makemytrip.com`
- **Terms on automation:** Review MakeMyTrip Terms of Service before automating. Operate only in interactive human-assisted mode; never bypass bot gates or CAPTCHAs.

## Steps
1. Open MakeMyTrip in the user's browser session and check visible account/profile UI.
   - If logged out, say: `"Log in to MakeMyTrip on your phone as usual and tell me when you're done."`
2. Search trains, buses, flights, or hotels for the user's date and group size.
3. Open the live review / fare-family screen to separate base fare from mandatory taxes/convenience fees and optional add-ons (insurance, Free Cancellation, seat/meal bundles).
4. Record exact cancellation and refund terms.
5. Present the booking summary and ask exactly: **"Can we book with this process?"**
6. After `"yes"`, re-check login state and **stop at the payment screen** (default).

## Known Quirks & Traps
- Untested end-to-end — watch pre-checked insurance/guarantee add-ons and coupon restrictions.
