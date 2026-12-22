# RedBus Playbook

- **Status:** `partial` (seat-map verification documented; automated checkout not tested)
- **Last tested:** `2026-12-22`
- **Allowed domains:** `www.redbus.in`, `redbus.in`
- **Terms on automation:** Check RedBus Terms of Service before unattended automation. Use strictly in interactive human-assisted browsing mode; stop immediately on CAPTCHA or anti-bot gates.

## Steps
1. Open RedBus in the user's browser session. Check visible account/profile UI to detect logged-in state.
   - If logged out, say: `"Log in to RedBus on your phone as usual and tell me when you're done."`
2. Search origin, destination, and date. Apply AC / operator rating (`>= 4.0`) filters when requested.
3. Open **Select Seats** on every finalist to inspect live General vs Ladies-only seats at the cheapest advertised tier.
4. Record exact boarding point, drop point (city vs bypass), operator rating, base fare, mandatory fees, and cancellation terms.
5. Present the booking summary and ask exactly: **"Can we book with this process?"**
6. After `"yes"`, proceed to the passenger/review screen and **stop at the payment screen** (default). Saved-wallet payment requires explicit opt-in, limit check, and fresh `"yes"` for the exact amount.

## Known Quirks & Traps
- Teaser fares on listing cards may only apply to Ladies-only seats or sold-out tiers.
- If a page looks expired, say: `"The page looks expired, please reload."`
