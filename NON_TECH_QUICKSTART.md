# 5-Minute Non-Tech Quickstart: Your AI Ticket Booking Assistant

Never opened a terminal or written a line of code? **No problem.** This guide sets up your **Universal Ticket Booking Agent** in **Google Antigravity** in about **5 minutes** — for **trains, buses, flights, movies, concerts, or hotels** on **any website**!

---

## What Are These Pieces? (Plain-English Version)

Think of it like hiring a smart **Travel Assistant**:
- **Google Antigravity** = The app where you chat with your assistant and watch it browse live websites in a built-in browser window.
- **Browser Agents (3–4 helpers)** = Helpers your assistant sends out at the same time — one checks direct trains, one checks split/budget options, one checks nearby routes, one checks AC buses.
- **Plugin (`universal-ticket-agent`)** = A ready-made bundle you drop into Antigravity containing:
  - **Safety Rules (`AGENTS.md`)** = Never enter your card/OTP, never click "Pay", always check real live prices.
  - **Skills (`SKILL.md`)** = Step-by-step playbooks teaching the assistant *how* to compare tickets properly without falling for fake "starting from" prices.

---

## Step 1: Open Google Antigravity

Download and open the **Antigravity Desktop App (Antigravity 2.0)** on your **Windows** or **Mac** computer, and sign in with your Google account.

---

## Step 2: Allow the Booking Websites You Trust

1. Click **Settings** in the left sidebar of Antigravity.
2. Find **Browser Allowlist**.
3. Add the websites you want your assistant to search (examples — add whichever ones you use):
   - **Trains / Buses (India):** `www.goibibo.com`, `www.irctc.co.in`, `www.ixigo.com`, `www.confirmtkt.com`, `www.makemytrip.com`, `www.redbus.in`, `www.abhibus.com`
   - **Global Trains / Buses:** `www.thetrainline.com`, `www.omio.com`, `www.eurostar.com`, `www.amtrak.com`, `www.flixbus.com`, `12go.asia`
   - **Flights / Hotels:** `www.google.com`, `www.skyscanner.net`, `www.booking.com`, `www.agoda.com`, `www.airbnb.com`
   - **Movies / Events:** `in.bookmyshow.com`, `www.ticketmaster.com`, `www.fandango.com`
4. Make sure **Internet Access Policy** is set to **allow** (or **ask** if you prefer approving each site the first time).

---

## Step 3: Turn On the Ticket Agent Kit (Zero Code!)

Pick whichever option feels easier:

### Option A — Easiest (Just Open This Folder)
1. Save or unzip this `antigravity-universal-ticket-agent` folder anywhere on your computer (for example, your `Documents` folder).
2. In Antigravity, click **Projects** → **Open Folder** → select `antigravity-universal-ticket-agent`.
3. Done! Antigravity automatically detects the ticket agent plugin inside it.

### Option B — Use It in *Every* Chat (Drag & Drop)
Copy the folder named **`universal-ticket-agent`** (found inside `.agents/plugins/`):
- **On Windows:**
  1. Press `Win + R`, paste `%USERPROFILE%\.gemini\config\plugins` and press **Enter** *(if the folder doesn't exist yet, open `%USERPROFILE%\.gemini\config` and create a folder named `plugins`)*.
  2. Paste `universal-ticket-agent` inside it.
- **On Mac:**
  1. In Finder, press `Cmd + Shift + G`, paste `~/.gemini/config/plugins` and press **Enter** *(create `plugins` if needed)*.
  2. Paste `universal-ticket-agent` inside it.
- Open **Skills & Customizations** in Antigravity's left sidebar to confirm **`universal-ticket-agent`** is switched **ON**.

---

## Step 4: How Login Works (On-Screen Login — No Cookies Needed!)

You **do NOT need to copy or paste cookies, tokens, or passwords**! Here is what happens automatically:

1. **Guest Search First:** For most websites (Goibibo, Google Flights, RedBus, Booking.com, BookMyShow), the assistant checks live prices and seat maps **without needing you to log in at all**.
2. **When a Site Asks for Login, OTP, or CAPTCHA** *(like IRCTC or final checkout)*:
   - The assistant **pauses** and tells you clearly: *"Please log in / complete CAPTCHA in the browser window."*
   - Click directly into Antigravity's **built-in browser pane** (just like using Chrome!).
   - Type your username, password, OTP, or CAPTCHA yourself — **the AI never touches your secrets**.
   - Return to the chat and type: **`I'm logged in, continue`**.
   - The assistant keeps going in that **exact same signed-in tab**!
3. **Final Payment:** Once it finds the best ticket and opens the winning page, **you** enter passenger names and pay manually.

> **Important Safety Rule:** **NEVER copy/paste browser cookies** into any chat, email, screenshot, or public video. A session cookie acts like an unlocked house key — anyone with it can access your account! Always use **on-screen login** instead.

---

## Step 5: 5 Ready-to-Use Prompts (Just Fill in the `<BLANKS>`)

### 1. Trains (Fastest 4-Agent Search)
> Find the cheapest confirmed seats for `<3>` people from `<Delhi>` to `<Varanasi>` on `<30 Dec 2026>` in `<3E, 3A, or SL>` using `<Goibibo / IRCTC>`. Run 4 parallel browser agents: (1) direct trains, (2) split-seat tickets on the same train, (3) nearby hub connections, and (4) direct AC buses as backup. Check live review pages and bus seat maps — don't trust cached prices. Stop before payment.

### 2. Direct AC Buses
> Search `<RedBus / Goibibo Bus>` for direct AC buses from `<CITY A>` to `<CITY B>` on `<DATE>` for `<N>` people under `<PRICE>`. Open live seat maps on the cheapest 4.0★+ buses and tell me if Ladies-only seats restrict any of those prices.

### 3. Flights
> Compare live flights from `<CITY A>` to `<CITY B>` on `<DATE>` for `<N>` travelers across Google Flights and `<Skyscanner / MakeMyTrip>`. Check baggage allowance, layover time, and real total price before paying.

### 4. Movies & Concerts
> Check `<BookMyShow / Ticketmaster>` for `<MOVIE OR EVENT>` in `<CITY>` on `<DATE>`. Find `<N>` seats together with a good view, open the live seat map, and show total price including fees. Stop before checkout.

### 5. Hotels
> Find the best `<3>`-night stays in `<CITY>` for `<DATE>` to `<DATE>` for `<N>` guests under `<BUDGET>/night` on Booking.com and `<MakeMyTrip / Agoda>`. Compare **total price with taxes**, free-cancellation deadline, and ratings.
