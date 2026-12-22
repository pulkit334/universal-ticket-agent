# ConfirmTkt Playbook

- **Status:** `untested`
- **Last tested:** `never`
- **Allowed domains:** `www.confirmtkt.com`, `confirmtkt.com`
- **Terms on automation:** Review ConfirmTkt Terms of Service before automating. Operate only in interactive human-assisted mode; pause on login, OTP, or CAPTCHA.

## Steps
1. Open ConfirmTkt in the user's browser session and check visible account/profile UI.
   - If logged out, say: `"Log in to ConfirmTkt on your phone as usual and tell me when you're done."`
2. Search trains and alternate/split suggestions. Never present confirmation probability `%` badges as guaranteed confirmed seats.
3. Verify live `AVL >= N` on every leg, halt duration, base fare, mandatory fees, and cancellation terms.
4. Present the booking summary and ask exactly: **"Can we book with this process?"**
5. After `"yes"`, re-check login state and **stop at the payment screen** (default).

## Known Quirks & Traps
- Untested end-to-end — treat marketing badges (`"Confirmed or refund"`) strictly as refund promos, not confirmed berths.
