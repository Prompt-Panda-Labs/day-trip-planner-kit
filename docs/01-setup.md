# 1. Set up (once)

## What you need

| Need | Used for | Required? |
|---|---|---|
| Claude (claude.ai or the Claude app) with **web search** | Finding transport, showtimes, opening hours | Yes |
| A browser Claude can drive: the **built-in browser** in the Claude desktop app, or **Claude in Chrome** | Searching booking sites, opening booking pages for you | Yes |
| **Claude desktop app on a Mac** with **Computer use** turned on | Writing into Apple Notes and sending in WhatsApp desktop | For stages 5 and 6 |
| **WhatsApp desktop** app, signed in | Sending the family version to your group | For stage 6 |
| **Notion connector** | Saving a copy to Notion instead of (or as well as) Apple Notes | Optional |
| Python 3 with `pyyaml` (`pip install pyyaml`) | `scripts/build_itinerary.py` and `scripts/privacy_check.py` | Optional |

Turn on Computer use in the Claude desktop app under **Settings → Computer use**.
The first time Claude touches an app (Notes, WhatsApp) you get an approval prompt
for that app; you can say no at any time.

## Make your private profile

```bash
cp profile/trip-profile.example.yaml profile/trip-profile.yaml
```

Fill in `profile/trip-profile.yaml` with your real details: where you live, who
travels with you and where they live, standing appointments, preferences. This file is
**git-ignored**, so it never gets committed.

Then add the words you'd never want published (your estate, condo, clinic, booking
references, family nicknames) to `.private-terms.txt`, one per line. That file is
git-ignored too. The privacy check blocks any commit containing them.

```text
# .private-terms.txt
My Estate Name
My Clinic Name
ABC123XY
```

## Optional: make Claude remember the profile

Instead of pasting the profile into every chat, put it in a **Claude Project**'s
knowledge or ask Claude to remember the key facts. Keep the profile out of anything
you share: projects, artifacts or repos that other people can open.

## Optional: install the skill

`skill/day-trip-planner/SKILL.md` packages the whole workflow as a Claude skill. If
your plan lets you add skills, upload that folder and Claude follows the stages and
guardrails automatically whenever you ask it to plan a day trip.
