# Stage 4: Cost it

```text
I paid {amount} for {item}, {amount} for {item} and {amount} for {item}.
Estimate the cost of the whole trip and put the cost beside each item in the
itinerary. Mark what's paid vs estimated, give a total and a per-person figure,
and state your exchange rate.
```

Optional, for exact repeatable numbers: ask Claude to write the itinerary as a trip
file and run the builder.

```text
Write this itinerary as trips/{name}.yaml in the format of examples/sample-trip.yaml,
then run scripts/build_itinerary.py on it and show me full.md.
```

**Change a leg later:** "From {place} we'll take a ride-hail to {A}, then on to {B}."
Claude replaces the leg and recalculates the total.
