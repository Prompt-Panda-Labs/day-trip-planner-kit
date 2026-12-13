# 3. Costing the trip

## The cost model

Every row in the itinerary gets one of these:

| Label | Meaning | Example |
|---|---|---|
| `0` | Free (walking, waiting) | Walk to the coach stop |
| `PAID 29` | Already paid, in your home currency | Coach tickets for 3 |
| `EST 6-9 (MYR 20-30)` | Estimate range, converted from the local currency | Ride-hail across town |
| `Clinic fee not included` | Deliberately left out of the total | An appointment with an unknown bill |

**Total = paid + estimates.** It's given as a range, low to high, plus a
per-person figure. Anything left out is listed underneath so nobody mistakes the
total for the full bill.

Estimates are planning numbers, not quotes. Claude says where each one comes from
(a fare search, a menu price, a typical range) and states the exchange rate it used.

## Doing it with the builder script (exact and repeatable)

Writing the trip as a small YAML file makes the numbers reproducible, and you can
rerun it after any change.

```bash
cp examples/sample-trip.yaml trips/my-trip.yaml   # trips/ is git-ignored
# edit trips/my-trip.yaml
python3 scripts/build_itinerary.py trips/my-trip.yaml --out trips/output
```

![Builder output](../assets/screenshots/builder-terminal.png)

Cost formats you can use on each stop:

```yaml
cost: 0                      # free
cost: {paid: 29}             # paid, home currency
cost: {est: [7, 10]}         # estimate, home currency
cost: {est_MYR: [120, 165]}  # estimate in another currency (needs trip.fx.MYR)
cost: {note: "Fee not included"}
```

Add `pp: true` to enter a cost per person; it is multiplied by the number of
travellers for the totals (e.g. `cost: {est: [1.3, 2.5], pp: true}` for a bus fare).

For the richer JB-style table, give each stop a `desc` and `links`; the builder then
outputs **Time · Activity · Description · Est. price · Links**:

```yaml
- time: "12:00pm"
  activity: Bak kut teh lunch by KSL
  desc: The food street around KSL City; claypot bak kut teh with add-ons.
  cost: {est_MYR: [20, 30], pp: true}
  links:
    - {Map: "https://www.google.com/maps/search/?api=1&query=KSL+City+Mall+Johor+Bahru"}
```

and on each stop, for the family version:

```yaml
share: Coach to Harbour City   # shorter label in the shared version
share: false          # leave this row out of the shared version
```

## What the builder writes

| File | Use it for |
|---|---|
| `full.md` | The costed itinerary, as a Markdown table |
| `share.md` | The time-first family version, as a Markdown table |
| `whatsapp.txt` | The family version as plain lines, for chat apps |
| `notes-full.tsv` / `notes-share.tsv` | Tab-separated rows to paste into Apple Notes and turn into a table |
| `summary.json` | Totals, for anything else |

See the generated examples in [`examples/output/`](../examples/output/).
