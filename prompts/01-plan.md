# Stage 1: Plan

```text
Here is my trip profile:
{paste profile/trip-profile.yaml}

Help me plan a day trip to {destination} on {date}.

Fixed: {appointment} at {place} at {time}.
Wishlist: {e.g. watch {film} in IMAX; lunch at {restaurant}}.
Constraints: don't leave before {earliest_departure}; be back across the border by
{back_by}; I travel with {companions}; minimise {taxi fares}.

Please:
1. List the coaches/trains I can book there and back, starting as close to home as
   possible, with departure times, journey times and prices.
2. List the showtimes / opening hours for the wishlist items that fit around the
   fixed appointment.
3. Draft a timeline for the day, with realistic buffers for border queues.
4. Flag anything that is tight or unconfirmed.
Give a link for everything you find.
```

**Good follow-ups**

- "Is the {time} departure too early? Re-estimate with realistic border queues."
- "Which {cinema} near {place} has {format} at {time}?"
- "Where can we have dinner near the return coach stop?"
- "Can I book the return in advance?"

**Tip:** ask Claude to *re-estimate* journey times. Booking sites often quote the
driving time and leave out the border queue; plan for 1.5 to 2 times what they say.
