# Prompts, stage by stage

Copy each prompt into Claude in order. Replace anything in `{curly braces}`.
Paste your private profile (from `profile/trip-profile.yaml`) once, at the top of
the first prompt; Claude keeps it for the rest of the chat.

Each stage ends with a **you** step. Claude researches and drafts; you decide,
pay and send.

| Stage | Prompt | Claude does | You do |
|---|---|---|---|
| 1 | [01-plan.md](01-plan.md) | Finds transport, showtimes, travel times; drafts timeline with links | Pick the options |
| 2 | [02-book.md](02-book.md) | Opens the booking pages in your browser | Book and pay |
| 3 | [03-lock-in.md](03-lock-in.md) | Rebuilds the plan around your actual bookings | Check the timings |
| 4 | [04-cost.md](04-cost.md) | Puts a cost beside every item and totals the trip | Give the amounts you paid |
| 5 | [05-save.md](05-save.md) | Writes the itinerary into your notes app as a table | Glance at the note |
| 6 | [06-share.md](06-share.md) | Makes a short, time-first version and sends it to your group | Approve the send |

**Planning a trip to Johor Bahru?** Use [jb/start-here.md](jb/start-here.md) instead:
one prompt that makes Claude interview you, then plan with live timetables.
