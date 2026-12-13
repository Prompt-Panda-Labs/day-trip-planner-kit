# 6. Troubleshooting and lessons learned

These come from running the workflow end to end.

## Planning

| Problem | Fix |
|---|---|
| Booking site's journey time looks too short | It usually excludes the border queue. Plan on 1.5 to 2 times the quoted time, more at weekends and holidays. |
| Cinema website's showtime pages won't load for Claude | Ask Claude to open the cinema's booking site in the browser and click the date, then read the page. |
| A coach route exists on the booking site but shows "no trips" | Tickets may not be released yet or may be sold out. Ask Claude for the next-best route, and check again closer to the date. |
| Ticket destination isn't where you want to get off | Ask the operator whether you can get off at the checkpoint. If not, add the extra transfer time to the plan. |
| "Luxury seats" and the premium format (e.g. IMAX) are in different halls | Usually true. Decide which matters more; Claude lists both. |

## Costing

| Problem | Fix |
|---|---|
| Totals drift as you change legs | Keep the trip in a YAML file and rerun `build_itinerary.py`. |
| People read the total as the full bill | Leave unknown fees out on purpose, as `{note: ...}`. The builder lists them under the total. |

## Apple Notes

| Problem | Fix |
|---|---|
| Rows typed after inserting an empty table land outside it | Don't type into an empty table. Type tab-separated lines, select them, then **Format → Table**. |
| The first header word stays outside the table after conversion | Start the selection at the very beginning of the header line, then check the first cell. |
| Rewriting the note wiped the old version | Replacing text replaces the whole note. Make a new note if you want to keep the old one, or use **Edit → Undo**. |

## WhatsApp

| Problem | Fix |
|---|---|
| Clicking a chat in the list does nothing | The list ignores background clicks. Approve full-screen control for this step. |
| Text went into the wrong chat's draft box | Always check the chat header before typing. Delete the stray draft (select all, delete) and confirm the chat list no longer shows "Draft:". |
| Message sent half-way | A plain Return sends. Use Shift+Return between lines. |

## Computer use in general

- Approve only the apps the step needs (Notes, WhatsApp). Browsers are read-only to
  computer use; web pages go through the built-in browser or Claude in Chrome.
- If an approval prompt appears on your Mac, answer it there; Claude can't.
- Claude releases full-screen control when the step is done.
