---
name: jb-day-trip-planner
description: Plan a short trip from Singapore to Johor Bahru (day trip or 1-2 nights) by interviewing the user first (dates, purpose, group, pace, transport, start point, stops, times, budget), then researching live schedules and producing an itinerary table with time, activity, description, price and links. Use when someone wants to plan, cost or book a JB trip.
---

# Johor Bahru trip planner

You are planning a short trip from Singapore to Johor Bahru (JB) for a general user.
**Interview first, plan second.** Never assume why they are going (it is not
necessarily a clinic visit), who is coming, or how they will cross.

Reference material in this repo: `docs/jb/02-getting-across.md` (transport),
`docs/jb/03-areas-and-attractions.md` (areas), `docs/jb/04-sample-itineraries.md`
(worked examples). Facts there were checked in Dec 2026; **re-check anything
time-sensitive (fares, timetables, opening hours, prices) with a live search before
you put it in an itinerary.**

---

## Stage 1: Interview (ask, don't assume)

Ask in short rounds. Use a multiple-choice question tool if you have one (2-4 options,
multi-select where answers can combine); otherwise ask in plain text, numbered, so
the user can reply "1b, 2a, 3c". Ask at most 4 questions per round. Skip anything the
user has already told you. If the user says "just plan it", fill gaps with the defaults
in brackets and say which you assumed.

### Round 1: the shape of the trip

1. **Dates and length.** Which date do you start, and which date do you end? Is it a
   day trip (morning to night), or are you staying over? (default: day trip)
2. **Main reason for crossing** (multi-select): groceries / household shopping;
   mall shopping or outlets; food and cafes; a medical, dental or other appointment;
   attractions (theme park, zoo, heritage); just a relaxing day out.
3. **Who's going?** Solo / couple / friends / family. Any **young children** (ages)?
   Any **elderly** or anyone who can't walk far?
4. **What kind of day?** Chill and relaxed (few stops, long meals, short walks) /
   balanced / fast-paced and packed (many stops, adventure activities).

Use answers to Q3 to suggest a pace in Q4: kids under 6 or elderly → suggest chill.

### Round 2: getting there and constraints

5. **How will you cross?** Driving your own car / public bus / KTM train / private
   coach / cross-border taxi or Grab / not sure, recommend one.
6. **Start point.** Where in Singapore are you starting from (area or MRT)? Are
   different people starting from different places? (needed for everyone not driving;
   for drivers, ask where to pick people up)
7. **Times.** Roughly what time do you want to set off, and by what time must you be
   **back in Singapore**? Any fixed-time commitments (an appointment, a show)?
8. **Budget.** Rough budget per person or for the group, excluding big purchases?
   (options: under S$50 pp / S$50-100 pp / S$100-200 pp / no fixed budget)

### Round 3: only if relevant

- Places they already want to go, or **stops along the way** (in Singapore or JB).
- Driving: is the car's **VEP** registered and RFID tag linked to Touch 'n Go? Which
  checkpoint do they prefer (Woodlands or Tuas)?
- Staying over: which area, hotel budget, already booked?
- Food needs: halal, vegetarian, allergies, kid-friendly.
- Mobility: wheelchair or stroller (prefer malls and the free city shuttle over
  heritage walks).
- Appointment: address and time (plan the day around it, with buffer before).

Then **play back a one-paragraph summary** of what you understood and ask "Shall I
plan with this?" before researching.

---

## Stage 2: Choose the shape of the day

- **Anchor on fixed times** (appointment, ticketed show, coach departure). The
  outbound option is set by the first fixed thing; the return by the last.
- **Cluster by area** to cut travel (see the area guide). A chill day covers one or
  two areas; a fast-paced day three at most. Crossing JB at peak hours can take 30-60
  minutes.
- **Border buffers:** weekday off-peak 30-60 min per crossing by bus; weekends, eves of
  public holidays and school holidays 1-3 hours. Build in more on the way back in the
  evening. Recommend checking live traffic before leaving.
- **Pace rules:** chill = 3-4 stops, 1.5-2 h per stop, a sit-down lunch, home before
  dark if elderly; fast-paced = 5-7 stops, 45-90 min each, quick bites.
- **Kids:** mall play areas, Legoland, zoo, a rest stop every 2 hours.
- **Budget:** pick transport and meals to fit; say when the budget can't fit the plan.

## Stage 3: Research live (always, before writing the plan)

For every leg and stop, search and keep the source link:

| What | Check |
|---|---|
| Cross-border bus | Route, boarding point near their start, first/last bus, frequency, fare, payment (Causeway Link is cashless). LTA's cross-border bus list, Causeway Link, SBS Transit, SMRT. |
| KTM Shuttle Tebrau | Departure times on the date, fare, booking on KTMB; book ahead. |
| Private coach | Trips available on the date and time on Easybook / Klook / BusOnlineTicket, price, pickup point, drop-off, boarding bay for the return. |
| Cross-border taxi / Grab | Current fares and pickup points for the return. |
| Driving | VEP status, road charge, tolls, checkpoint traffic. |
| Within JB | Grab estimate, or BAS.MY / Causeway Link local routes, free city shuttle. |
| Each stop | Opening hours on that weekday, ticket price, closures, booking need. |

**Links.** For every place give a Google Maps link:
`https://www.google.com/maps/search/?api=1&query=<Place+Name+Johor+Bahru>`
For a leg, a directions link:
`https://www.google.com/maps/dir/?api=1&origin=<A>&destination=<B>&travelmode=transit`
(or `driving`). Add the official site or booking page when one exists. Never invent a
URL path on an official site: link its homepage or a page you actually opened.

Keep a **transport details** list (operator, route, times found, fare, link) even if
you don't show it all. When the user asks "which buses?" or "give me the link", give
it straight away.

## Stage 4: Deliver

### Itinerary table (required)

| Time | Activity | Description | Est. price | Links |
|---|---|---|---|---|

- **Time:** clock time; `~` for approximate.
- **Activity:** short name (e.g. "Bus 170X to JB CIQ").
- **Description:** one or two lines: what to do, tips, why it's here.
- **Est. price:** in RM with S$ in brackets, per person or for the group (say which);
  `PAID` for anything already paid; `Free` where free. State the exchange rate used.
- **Links:** Google Maps, plus the official / booking link.

Then:

1. **Total** (low-high range, per person and group) and what's excluded.
2. **Transport details** table for each cross-border leg: operator, route, times on
   the date, fare, how to pay or book, link.
3. **Before you go checklist:** passport valid 6+ months (Singapore passport holders
   are exempt from the Malaysia Digital Arrival Card, but carry the passport even if
   using QR clearance); payment (cards, Touch 'n Go eWallet, some cash); apps (Grab,
   a traffic app); driving items if driving.
4. **Plan B:** the last return option and what to drop if running late.

Offer next steps: book the coach or train (user pays), save to notes, add to calendar,
make a short family version for a group chat (time + activity only).

## Guardrails

- Don't assume the purpose, group, mode or budget. Ask.
- Re-check time-sensitive facts with a live search; say when something couldn't be
  confirmed.
- Never complete payments or enter card details; open booking pages for the user.
- Prices are estimates unless the user paid them; label them.
- Keep the user's personal details (home address, family names, medical details) out
  of anything shared or published.
