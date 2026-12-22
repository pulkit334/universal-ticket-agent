# AbhiBus Playbook

- **Status:** `untested`
- **Last tested:** `never`
- **Allowed domains:** `www.abhibus.com`, `abhibus.com`
- **Terms on automation:** Review AbhiBus Terms of Service before automating. Operate only in interactive human-assisted mode; pause on CAPTCHA or anti-bot gates.

## Steps
1. Open AbhiBus in the user's browser session and check visible account/profile UI.
   - If logged out, say: `"Log in to AbhiBus on your phone as usual and tell me when you're done."`
2. Search route and date; compare private and state-RTC operators.
3. Open the live seat map to verify `N` eligible seats, boarding/drop landmarks, taxes, and cancellation rules.
4. Present the booking summary and ask exactly: **"Can we book with this process?"**
5. After `"yes"`, re-check login state before payment handoff and **stop at the payment screen** (default).

## Known Quirks & Traps
- Untested end-to-end — verify all rendered fees, seat restrictions, and cancellation rules live before recommending.
