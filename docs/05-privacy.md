# 5. Privacy: what stays yours

This kit is designed so it can be shared (with a team, a class, a client) while
**your** details never are.

![Privacy data flow](../assets/diagrams/privacy.png)

## Where personal details live

| Detail | Lives in | Committed? |
|---|---|---|
| Home area, family's home area, clinic, phone numbers | `profile/trip-profile.yaml` | Never (git-ignored) |
| Words you never want published | `.private-terms.txt` | Never (git-ignored) |
| Real trips and generated itineraries | `trips/` | Never (git-ignored) |
| Bookings, receipts, screenshots of your apps | Your chat with Claude only | Never |
| Fictional sample trip, templates, docs | This repo | Yes |

## Before you push or share anything

```bash
python3 scripts/privacy_check.py --history
```

It blocks the push if any tracked file, file name, or past commit contains:

- a term from `.private-terms.txt`
- any value from your `profile/trip-profile.yaml`
- a phone number, or an email address that isn't on its allow-list

![Privacy check](../assets/screenshots/privacy-check.png)

Make it automatic, so every `git push` runs the check first:

```bash
git config core.hooksPath .githooks
```

If it finds something already committed, don't just delete it in a new commit; the old
commit still has it. Rewrite history (or start a fresh repo) before pushing.

## Screenshots

Real screenshots of Notes, WhatsApp or booking sites almost always show something
private: other notes in the sidebar, other chats, names, order numbers. Every image
in this repo is a **mock-up rendered from the fictional example**. If you add your
own, crop to the one element you're explaining and blur everything else.

## In the chat itself

- Paste only what a stage needs. Crop booking screenshots to the order lines.
- Claude won't type card numbers or passwords, and won't send messages without
  your yes.
- If your assistant has memory, it may keep facts like where you live. That's
  private to your account, but keep it out of shared projects.
