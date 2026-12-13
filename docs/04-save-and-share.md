# 4. Save to notes and share with your group

Both of these use **computer use**: Claude operates the Notes and WhatsApp apps on
your Mac. You approve each app the first time.

## Apple Notes: the table technique that works

Typing into an empty Notes table cell by cell is unreliable when an assistant drives
it: text lands outside the table, or cells merge. What works every time:

1. Create a new note and type a short heading (title, travellers, what PAID/EST mean).
2. Type the rows as **tab-separated lines**, one row per line, header first
   (`notes-full.tsv` from the builder is exactly this).
3. Select just those lines.
4. **Format → Table.** Notes converts each line into a row and each tab into a column.
5. Scroll through and check the last row (the total) made it into the table.

```mermaid
flowchart LR
  A[New note] --> B[Heading lines]
  B --> C[Tab-separated rows]
  C --> D[Select rows]
  D --> E[Format → Table]
  E --> F[Check first and last rows]
```

Result, costed version (mock-up with fictional data):

![Costed itinerary in Apple Notes](../assets/screenshots/notes-full.png)

Result, family version:

![Family itinerary in Apple Notes](../assets/screenshots/notes-share.png)

**Updating a note:** ask Claude to rebuild it the same way rather than edit cells in
place. Replacing a note's text replaces everything in it, so Claude should say
what changed. Notes' own **Edit → Undo** still works if something goes wrong.

## WhatsApp: guarded sending

Chat apps don't render tables, so the shared version goes as one line per stop.

![WhatsApp message](../assets/screenshots/whatsapp.png)

Claude follows this sequence and you should expect it:

```mermaid
sequenceDiagram
  participant You
  participant Claude
  participant WA as WhatsApp (Mac)
  Claude->>You: Shows the exact message text
  Claude->>You: "Want me to send this to group X?"
  You->>Claude: Yes
  Claude->>WA: Open group X from the chat list
  Claude->>WA: Check the chat header says group X
  Claude->>WA: Type message (Shift+Return between lines)
  Claude->>WA: Screenshot the draft, check recipient and text
  Claude->>WA: Press Return to send
  Claude->>You: Confirms sent, and reports any slip
```

**Guardrails**

- Claude never sends without your yes for that specific message and group.
- Before typing, Claude checks the open chat's header matches the group name. In
  testing, a click that didn't register left a different chat open, and text went
  into that chat's draft box. It was caught and deleted before sending; the header
  check prevents it.
- WhatsApp's chat list often ignores background clicks, so Claude may ask for
  **full-screen control** for this step. You'll see a prompt; it hands the screen
  back when done.
- Use `Shift+Return` for new lines. A plain `Return` sends the message.

## Notion instead

With the Notion connector, ask Claude to "save this itinerary to my Notion". It
creates a private draft page with the same table; no computer use needed. Good as a
backup, or if you're not on a Mac.
