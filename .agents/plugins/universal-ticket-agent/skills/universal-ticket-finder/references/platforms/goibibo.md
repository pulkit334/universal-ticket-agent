# Goibibo Playbook

- **Status:** `working` (live rail & bus search/verification tested; automated payment disabled by policy)
- **Last tested:** `2026-12-22`
- **Allowed domains:** `www.goibibo.com`, `goibibo.com`
- **Terms on automation:** Review Goibibo Terms of Service before unattended automation. Interactive human-assisted browsing only; stop on login, OTP, CAPTCHA, or bot blocks.

## Steps
1. Open Goibibo in the user's browser session and check visible account/profile UI.
   - If logged out, say: `"Log in to Goibibo on your phone as usual and tell me when you're done."`
2. **Trains:** Never trust listing cards (they cache stale availability). Always open the live review page (`/trains/review/d/`). Verify `AVL >= N` on every leg for split routes and note tight halts (`<= 5 min`).
3. **Buses:** Always open **Select Seats** to count General vs Ladies-only seats at the advertised teaser fare and verify city vs bypass drop points.
4. Separate base fare from mandatory fees and optional toggles (such as Free Cancellation). Record cancellation rules.
5. Present the booking summary and ask exactly: **"Can we book with this process?"**
6. After `"yes"`, re-check login state before checkout and **stop at the payment screen** (default). Saved goCash/wallet payment requires explicit opt-in, limit check, and fresh `"yes"` for the exact amount.

## Known Quirks & Traps
- Cached listing cards frequently show `AVL` when live review pages show `GNWL` or `RLWL`.
- Bus teaser tiers often include Ladies-only seats that cannot be booked by all travellers.
