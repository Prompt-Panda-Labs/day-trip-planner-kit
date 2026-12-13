# The interview: what Claude asks before planning

A good JB plan depends on things Claude can't guess: why you're going, who's coming,
how you'll cross, and when you must be back. So the planner **asks first**, in three
short rounds, then plays back what it understood before it researches anything.

![Interview flow](../../assets/diagrams/jb-intake.png)

## Round 1: the shape of the trip

| # | Question | Options | Why it matters |
|---|---|---|---|
| 1 | Start date and end date? Day trip or staying over? | Day trip (morning to night) / 1 night / 2 nights | Sets how much fits, and whether a hotel area matters |
| 2 | Main reason for crossing? (pick any) | Groceries / mall shopping or outlets / food and cafes / an appointment (medical, dental, other) / attractions / just a relaxing day | Decides which areas to cluster around. Claude doesn't assume it's a clinic visit. |
| 3 | Who's going? Any young children (ages)? Any elderly or limited mobility? | Solo / couple / friends / family | Drives pace, walking distance, rest stops, transport |
| 4 | What kind of day? | Chill and relaxed / balanced / fast-paced, high adrenaline | Number of stops and how long each one gets |

## Round 2: getting there and constraints

| # | Question | Options | Why it matters |
|---|---|---|---|
| 5 | How will you cross? | Drive / public bus / KTM train / private coach / cross-border taxi or Grab / recommend one | Each has different timings, costs and pickup points |
| 6 | Where do you start in Singapore? Different starting points for different people? | Free text (area or MRT) | Picks the nearest bus or coach and the meeting point |
| 7 | When do you set off, and by when must you be back in Singapore? Any fixed-time commitments? | Free text | Anchors the first and last legs, with border buffers |
| 8 | Rough budget? | Under S$50 pp / S$50-100 pp / S$100-200 pp / no fixed budget | Transport and meal choices |

## Round 3: only when relevant

- Places you already want to go, or **stops along the way**
- Driving: VEP and Touch 'n Go ready? Woodlands or Tuas?
- Staying over: area and hotel budget
- Food: halal, vegetarian, allergies, kid-friendly
- Mobility: stroller or wheelchair
- Appointment: address and time

## Then: the playback

Before researching, Claude sums up and checks:

> **Here's what I have:** day trip on Sat 16 Jan 2027, family of 5 (two kids aged 4
> and 7, one grandparent who can't walk far), mainly for groceries and a relaxed lunch,
> **chill pace**, driving via Tuas, leaving Jurong West at 9am and back in Singapore by
> 7pm, budget about S$60 per person excluding groceries. **Shall I plan with this?**

## What the interview looks like

If Claude has a multiple-choice tool, each round shows as tappable cards; otherwise
it asks numbered questions you can answer in one line ("1a, 2 groceries + food, 3
family with kids 4 and 7 plus grandma, 4 chill").

![Interview mock-up](../../assets/screenshots/jb-intake.png)

**Shortcut:** say "just plan it" and Claude fills the gaps with sensible defaults (a
day trip, balanced pace, public bus) and tells you which ones it assumed.
