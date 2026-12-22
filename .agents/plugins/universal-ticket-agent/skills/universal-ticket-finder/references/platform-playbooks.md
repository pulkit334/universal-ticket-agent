# Universal Booking Platform Playbooks

Use this reference to configure your Antigravity **Browser Allowlist** and guide browser agents across **any** ticket booking site worldwide.

> **Note:** URLs and UI flows change over time. Always verify the rendered origin, destination/venue, date, passenger count, class/tier, and total price on screen.

---

## 1. Trains (India & Worldwide)

| Platform | Allowlist Host | Auth Mode | Live-Check Notes |
|---|---|---|---|
| **Goibibo Trains** | `www.goibibo.com` | Guest search + live review | Listing cards cache stale availability; always verify `/trains/review/d/` (`query=SRC-DST-YYYYMMDD-TRAIN-CLASS-GN&boardingStn=BOARD`). Watch out for optional Free Cancellation toggle. |
| **IRCTC** | `www.irctc.co.in` | **On-screen login + CAPTCHA** | Official base fares (zero OTA markup). Pause on login/CAPTCHA so the user signs in directly in the browser pane. |
| **Ixigo Trains** | `www.ixigo.com` | Guest search (login at checkout) | Good alternate-station suggestions & WL trend cross-checks. |
| **ConfirmTkt** | `www.confirmtkt.com` | Guest search | Useful for split-ticket discovery; never present probability % as confirmed seats. |
| **MakeMyTrip Rail** | `www.makemytrip.com` | Guest search | Compare base fare separately from guarantee/cancellation add-ons. |
| **Trainline / Omio** | `www.thetrainline.com`, `www.omio.com` | Guest search | Check split-ticket savings, non-refundable vs flex rules, station changes, and booking fee. |
| **Eurostar / DB / SNCF** | `www.eurostar.com`, `int.bahn.de`, `www.sncf-connect.com` | Guest search | Check seat-reservation requirement, luggage allowance, and cross-station transfers. |
| **Amtrak / 12Go** | `www.amtrak.com`, `12go.asia` | Guest search | Verify Coach vs Business vs Sleeper berth type, dynamic fare buckets, and ID/passport rules. |

## 2. Buses

| Platform | Allowlist Host | Auth Mode | Live-Check Notes |
|---|---|---|---|
| **Goibibo Bus** | `www.goibibo.com` | Guest search + live seat map | Always open **Select Seats** to count General vs Ladies-only seats at the teaser fare. Check city center vs bypass drop points. |
| **RedBus** | `www.redbus.in` | Guest search + live seat map | Largest inventory in India; verify operator rating (`>= 4.0★`), live seat colors (General vs Ladies), and boarding landmarks. |
| **AbhiBus** | `www.abhibus.com` | Guest search + live seat map | Good price cross-check and state-RTC bus coverage. |
| **FlixBus / Greyhound / Wanderu** | `www.flixbus.com`, `www.greyhound.com`, `www.wanderu.com` | Guest search | Check bag-size limits, dynamic seat-selection fees, and suburban vs downtown pickup stops. |

## 3. Flights

| Platform | Allowlist Host | Auth Mode | Live-Check Notes |
|---|---|---|---|
| **Google Flights** | `www.google.com` | Guest search | Fast baseline across carriers & adjacent-date calendars; verify baggage tier on carrier link. |
| **Skyscanner / Kayak** | `www.skyscanner.net`, `www.kayak.com` | Guest search | Good multi-OTA comparison; watch for self-transfer warnings and hidden OTA fees. |
| **MakeMyTrip / Goibibo / Cleartrip** | `www.makemytrip.com`, `www.goibibo.com`, `www.cleartrip.com` | Guest search (login for coupons) | Check base fare + convenience fee before discounts; verify cabin vs checked bag weight. |

## 4. Movies & Live Events

| Platform | Allowlist Host | Auth Mode | Live-Check Notes |
|---|---|---|---|
| **BookMyShow** | `in.bookmyshow.com` | Guest seat-map preview (login at checkout) | Verify `N` contiguous seats, screen format (2D/3D/IMAX), row distance, and convenience fee preview. |
| **District / Paytm Insider** | `www.district.in`, `insider.in` | Guest listing (login for checkout) | Compare event tier inclusions (standing vs seated), entry timings, and refund policy. |
| **Ticketmaster / Fandango / StubHub** | `www.ticketmaster.com`, `www.fandango.com`, `www.stubhub.com` | Guest browse / **on-screen login for verified resale** | Always inspect **all-in price with fees** and check obstructed-view / mobile-transfer notes. |

## 5. Hotels & Stays

| Platform | Allowlist Host | Auth Mode | Live-Check Notes |
|---|---|---|---|
| **Booking.com / Agoda** | `www.booking.com`, `www.agoda.com` | Guest search | Always compare **total stay price including taxes**, free-cancellation cutoff date, and breakfast inclusion. |
| **MakeMyTrip Hotels** | `www.makemytrip.com` | Guest search | Check base + GST + pay-at-hotel vs prepay cancellation rules. |
| **Airbnb** | `www.airbnb.com` | Guest search | Check total price after cleaning/service fees and house check-in rules. |

---

## 6. Bring-Your-Own-Platform Template (Add Any Site in 2 Minutes)

Copy this 6-field block below for any regional or specialty booking site:

```markdown
### <Platform Name>
- **Allowlist Domain:** `www.example.com`
- **Category:** Train / Bus / Flight / Event / Hotel / Ferry
- **Search URL Pattern:** `https://www.example.com/search?from=<SRC>&to=<DST>&date=<YYYY-MM-DD>&pax=<N>`
- **Auth Mode:** Guest-first | On-screen login required | CAPTCHA expected at checkout
- **Live Verification Step:** Which preview page or seat-map button exposes real-time price & seat count?
- **Common Teaser Traps:** (e.g., hidden booking fees, Ladies-only tiers, pre-checked insurance, dynamic surge)
```
