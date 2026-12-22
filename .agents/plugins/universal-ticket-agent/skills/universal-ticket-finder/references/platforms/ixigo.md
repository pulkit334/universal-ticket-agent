# Ixigo Playbook

- **Status:** `untested`
- **Last tested:** `never`
- **Allowed domains:** `www.ixigo.com`, `ixigo.com`
- **Terms on automation:** Review Ixigo Terms of Service before automating. Operate only in interactive human-assisted mode; pause on login, OTP, or CAPTCHA.

## Steps
1. Open Ixigo in the user's browser session and check visible account/profile UI.
   - If logged out, say: `"Log in to Ixigo on your phone as usual and tell me when you're done."`
2. Search trains, buses, or flights and check alternate station/hub suggestions.
3. Open the live review screen to verify exact availability, base fare, mandatory fees, optional add-ons, and cancellation terms.
4. Present the booking summary and ask exactly: **"Can we book with this process?"**
5. After `"yes"`, re-check login state and **stop at the payment screen** (default).

## Known Quirks & Traps
- Untested end-to-end — separate base fares from guarantee/free-cancellation add-ons.
