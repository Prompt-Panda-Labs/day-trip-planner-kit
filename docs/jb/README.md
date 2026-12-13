# JB edition: plan a short trip from Singapore to Johor Bahru

A guided planner for Singapore → Johor Bahru day trips (or one or two nights). Claude
**interviews you first**, then researches live bus, train and coach timings, and gives
you an itinerary table with **time, activity, description, price and links**.

![JB planner flow](../../assets/diagrams/jb-intake.png)

## How to use it

1. Open a chat with Claude (web search on; a browser connected if you want it to open
   booking pages).
2. Paste the prompt in [`prompts/jb/start-here.md`](../../prompts/jb/start-here.md),
   or, if you've added the skill in `skill/jb-day-trip-planner/`, just say
   *"Help me plan a JB trip"*.
3. Answer the questions (three short rounds). Say "just plan it" any time to let Claude
   fill the gaps.
4. Check the playback summary, then let Claude plan.
5. Ask for anything you need: *"give me the bus links"*, *"make it more chill"*, *"swap
   lunch to Mount Austin"*, *"what's the last bus back?"*.
6. Book and pay yourself (Claude can open the pages), then optionally save it to your
   notes, add it to your calendar, or make a short family version for a group chat
   (see the main workflow in [`docs/`](../)).

## What's in this folder

| File | What it covers |
|---|---|
| [01-intake-questions.md](01-intake-questions.md) | Every question Claude asks and why |
| [02-getting-across.md](02-getting-across.md) | Bus, train, coach, taxi, driving; immigration; getting around JB, with links |
| [03-areas-and-attractions.md](03-areas-and-attractions.md) | City centre, Larkin, Southkey, KSL, Tebrau (Toppen), Mount Austin, Skudai, Legoland, JPO |
| [04-sample-itineraries.md](04-sample-itineraries.md) | Three complete examples: family (chill, driving), friends (fast-paced, bus), couple (groceries, bus) |

![JB areas](../../assets/diagrams/jb-areas.png)

## What you get

- **Itinerary table:** Time · Activity · Description · Est. price (RM and S$) · Links
  (Google Maps plus official or booking pages).
- **Total**, per person and for the group, with exclusions listed.
- **Transport details** for each border crossing: operator, route, times on your date,
  fare, how to pay or book.
- **Before-you-go checklist** and a **plan B** for running late.

All facts in these docs were checked in December 2026. Claude re-checks
time-sensitive details (fares, timetables, opening hours) for your actual date.
