# Day Trip Planner Kit

**A Prompt Pandas workflow:** plan a day trip with Claude around your fixed
appointments, book it, cost every item, save the itinerary to your notes as a table,
and send a short, time-first version to your family group chat, in one conversation.

Built from a real cross-border day trip (coach there and back, a movie, lunch, an
appointment and dinner, with parents along). Every personal detail has been taken
out: all examples use a **fictional** trip to "Harbour City".

![Workflow overview](assets/diagrams/workflow.png)

## New: the Singapore → Johor Bahru edition

A guided planner for short trips to JB. Claude **interviews you first**: dates,
the reason you're going (groceries, shopping, food, an appointment, attractions or just a
day out), who's coming (kids? elderly?), the pace you want, how you'll cross (drive,
bus, KTM, coach, taxi), your start point, times and budget. Then it researches live
timetables and gives you a table of **Time · Activity · Description · Price · Links**.

| Start here | |
|---|---|
| Guide | [docs/jb/](docs/jb/README.md): interview, transport, areas (city centre, Larkin, Southkey, KSL, Toppen, Mount Austin, Skudai, Legoland, JPO), sample itineraries |
| Prompt | [prompts/jb/start-here.md](prompts/jb/start-here.md) |
| Skill | [skill/jb-day-trip-planner/SKILL.md](skill/jb-day-trip-planner/SKILL.md) |

| The interview | The result |
|---|---|
| ![Interview](assets/screenshots/jb-intake.png) | ![Itinerary](assets/screenshots/jb-itinerary.png) |

## What you get at the end

| Costed itinerary, in your notes | Family version, in your group chat |
|---|---|
| ![Costed itinerary](assets/screenshots/notes-full.png) | ![WhatsApp message](assets/screenshots/whatsapp.png) |

*Mock-ups rendered from the fictional example. No real screenshots are used.*

## Quick start

1. **Set up once:** [docs/01-setup.md](docs/01-setup.md). Copy
   `profile/trip-profile.example.yaml` to `profile/trip-profile.yaml` (git-ignored)
   and fill in your details.
2. **Plan with Claude:** paste your profile and the prompts in
   [`prompts/`](prompts/), one stage at a time.
3. **Book and pay yourself.** Claude opens the pages; it never pays.
4. **Cost, save, share:** Claude adds costs, writes the tables into Apple Notes and,
   after you say yes, sends the family version to your group.

Want exact numbers you can rerun?

```bash
pip install pyyaml
cp examples/sample-trip.yaml trips/my-trip.yaml
python3 scripts/build_itinerary.py trips/my-trip.yaml --out trips/output
```

## The six stages

| # | Stage | Claude | You |
|---|---|---|---|
| 1 | Plan | Researches transport, showtimes, travel times; drafts a timeline with links | Choose |
| 2 | Book | Opens booking pages | Book and pay |
| 3 | Lock in | Rebuilds the day around real bookings, flags unknowns | Check |
| 4 | Cost | PAID / EST beside every item, total and per person | Give amounts paid |
| 5 | Save | Table in Apple Notes (or Notion) | Glance |
| 6 | Share | Short version, shows the message, sends after your yes | Approve |

Full walkthrough: [docs/02-run-the-workflow.md](docs/02-run-the-workflow.md)

## Repo map

```text
README.md                       you are here
docs/
  01-setup.md                   tools, permissions, private profile
  02-run-the-workflow.md        the six stages, step by step
  03-costing.md                 cost model and the builder script
  04-save-and-share.md          Apple Notes table technique, guarded WhatsApp send
  05-privacy.md                 what stays private and how it's enforced
  06-troubleshooting.md         lessons learned
prompts/                        copy-paste prompts for each stage
profile/trip-profile.example.yaml   template for YOUR details (real copy is git-ignored)
examples/sample-trip.yaml       fictional trip
examples/output/                what the builder produces from it
scripts/build_itinerary.py      YAML → costed table, family table, chat text, Notes rows
scripts/privacy_check.py        blocks commits containing your personal details
skill/day-trip-planner/SKILL.md the whole workflow as a Claude skill
skill/jb-day-trip-planner/      the Singapore → JB planner skill (interview first)
docs/jb/                        JB edition: interview, transport, areas, samples
prompts/jb/start-here.md        copy-paste prompt for a JB trip
examples/jb/                    three JB sample trips + generated itineraries
assets/                         diagrams (.mmd sources + .png) and mock-ups (make_mockups.py)
.githooks/pre-push              runs the privacy check before every push
trips/                          your real trips (git-ignored)
```

## Privacy in one paragraph

Your home, your family's addresses, clinics, booking references and phone numbers
live only in git-ignored files (`profile/trip-profile.yaml`, `.private-terms.txt`,
`trips/`). `scripts/privacy_check.py --history` scans every file and every past
commit for them before you push. Details: [docs/05-privacy.md](docs/05-privacy.md).

---

© Prompt Pandas (Prompt Panda Labs). Private repository, for invited collaborators only.
