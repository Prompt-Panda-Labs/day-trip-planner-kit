# 2. Run the workflow

The whole thing is one conversation with Claude, in six stages. Prompts for each
stage are in [`prompts/`](../prompts/). The walkthrough below uses the fictional
example in [`examples/sample-trip.yaml`](../examples/sample-trip.yaml).

![Workflow overview](../assets/diagrams/workflow.png)

## Stage 1: Plan

Paste your profile and the [planning prompt](../prompts/01-plan.md). Claude searches
for:

- transport that starts nearest your home, both ways, with times and prices
- showtimes or opening hours for your wishlist
- door-to-door travel times between stops

It replies with a draft timeline and a link for every fact. Push back freely:
"is 8am too early?", "which cinema has IMAX at 11:30?", "where can we eat near the
return coach stop?". Each answer narrows the plan.

**Rule of thumb Claude applies:** the outbound coach is decided by the *first* fixed
thing in the day (here, an 11:30am movie), the return coach by the *last* (dinner
after a 3:45pm appointment). Everything else fits between them.

## Stage 2: Book

Claude opens the booking pages in your browser. **You** pick seats and pay. Claude
never types card details.

## Stage 3: Lock in

Paste a screenshot of your bookings. Claude rebuilds the day around the real times
and flags what to confirm (drop-off point, boarding bay, appointment length).

## Stage 4: Cost

Tell Claude what you paid. It adds a cost to every row: **PAID** for what you've
paid, **EST** with a range for everything else. Then it totals the trip and splits
it per person. See [03-costing.md](03-costing.md).

## Stage 5: Save

Claude writes the costed table into Apple Notes (or Notion). See
[04-save-and-share.md](04-save-and-share.md).

## Stage 6: Share

Claude makes a second, time-first version without costs, saves it as its own note,
shows you the chat message, and sends it to your group **after you say yes**.

## What a finished day looks like

![Sample day timeline](../assets/diagrams/timeline.png)

## Typical time

| Stage | Your time |
|---|---|
| Plan, with 3 to 6 follow-up questions | 10 to 15 min |
| Book (you pay) | 5 to 10 min |
| Lock in, cost, save, share | 5 min |
