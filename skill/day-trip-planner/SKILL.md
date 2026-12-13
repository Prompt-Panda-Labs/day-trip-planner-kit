---
name: day-trip-planner
description: Plan a day trip (often cross-border) around fixed appointments and wishlist items, cost it, save it to the user's notes app as a table, and share a short time-first version with their group chat. Use when the user asks to plan, cost, save or share a day-trip itinerary.
---

# Day trip planner

Run the trip as six stages in one conversation. Finish each stage before the next and
let the user decide at every checkpoint marked **(user)**.

## 0. Inputs

Ask for, or read from the user's private profile: home area and nearest station,
companions and where they join, fixed appointments (what, where, when), wishlist,
earliest departure, back-by time, what to economise on, home currency, notes app,
group chat name. Never write these details into any shared file, repo, artifact or
public page.

## 1. Plan

- Search for transport both ways starting nearest the user's home; give departure
  times, journey times, prices and a link for each.
- Search showtimes / opening hours for wishlist items around the fixed appointment.
- Choose the outbound option from the first fixed item of the day and the return from
  the last. Add realistic border-queue buffers: booking sites often quote driving time
  only, so plan on 1.5 to 2 times that.
- Give a timeline with a link for every fact, and flag anything tight or unconfirmed
  (drop-off point vs ticket destination, boarding bay, appointment length).
- **(user)** picks the options.

## 2. Book

Open booking pages in the browser the user prefers. Never enter card details or
complete a payment. **(user)** books and pays.

## 3. Lock in

From the user's booking screenshot, rebuild the timeline around the real departures.
Fit in extra stops and say which order works.

## 4. Cost

- Every row gets a cost: `0`, `PAID n`, `EST lo-hi` (show the original currency when
  converted) or a note for anything deliberately excluded.
- Total = paid + estimates, as a range, plus per person. List exclusions under the total.
- State the exchange rate and that estimates are planning figures, not quotes.
- For exact, repeatable numbers, write the trip in the YAML format of
  `examples/sample-trip.yaml` and run `scripts/build_itinerary.py`.

## 5. Save (Apple Notes via computer use, or Notion via its connector)

Apple Notes table technique:
1. New note → heading lines.
2. Type the rows as tab-separated lines (header first).
3. Select only those lines → menu **Format → Table**.
4. Screenshot and check the first and last rows are inside the table.
Do not type into an empty table cell by cell. Replacing a note's text replaces the whole
note; say so to the user.

## 6. Share

- Make a second version: time first, short labels, no costs, a one-line reminder
  (e.g. passports). Save it as its own note.
- Chat apps don't render tables: send one line per stop.
- Show the exact message and ask: "Want me to send this to <group>?" Send only after yes.
- Open the group, **check the chat header matches the group name before typing**,
  type with Shift+Return between lines, screenshot the draft, then press Return.
- If anything was typed into the wrong chat, delete it, confirm the draft is gone, and
  tell the user.
- Release full-screen control when done.
