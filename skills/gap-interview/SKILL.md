---
name: gap-interview
description: Read every file in the context layer, map what is missing, vague or contradictory as a tree of gaps, then grill the owner in rounds until every gap is filled or written down as an open question. Use for "find the gaps in my files", "interview me about my ICP", "grill me on my context layer", or the take-home step of the workshop.
---

# Gap interview

A first draft always has gaps I have not noticed: a segment with no reason,
a buyer with no fears, an objection with no answer, two files that disagree.
Grill me relentlessly until we reach a shared understanding of what the
files should say.

## Step 1. Read everything

Read every file in `./gtm-context`, starting with `AGENTS.md`. Then read
what I gave you to build them (`./sources/`, connectors), so you can check
the files against it.

## Step 2. Map the gaps as a tree

List every gap:

- two lines or two files that disagree (these first: they matter most)
- claims with no source
- vague words where a specific one is needed ("SMB", "better", "fast")
- lines a competitor could say about themselves
- sections that are empty or one line long
- anything marked [TO CONFIRM]
- files with no owner or no date

Map them as a **gap tree**: some answers decide others. Who we sell to
decides the buyer, the buyer decides the objections, the objections decide
the proof we need. A gap whose answer depends on another open gap waits.

## Step 3. Grill me in rounds

Work the tree in **rounds**. The **frontier** is every gap whose
prerequisites are already settled: the questions you can ask now without
guessing at answers you haven't heard yet. Ask the whole frontier in one
round: number each question and give your recommended answer, drawn from
the files and sources. Then wait for my answers before the next round.

Format a round like so:

```
❓ **Q1** - **<gap title>**: <what the file says now, where it is vague or
contradicts, and the choices, with their source>

➡️ <your recommended answer, and the line it would become>

---

❓ **Q2** - **<gap title>**: <...>

➡️ <...>
```

Each round reshapes the tree: settled answers push the frontier outward and
unblock the gaps that depended on them. Recompute the frontier and ask the
next round. A question whose answer depends on another question still open
in this round belongs to a later round.

When my answer is vague, the follow-up goes in the next round: ask for a
name, a number, a quote, a deal.

**Facts are your job, never mine.** If a gap needs a fact you can find (a
deal in the export, a quote in a transcript, a price on the website), look
it up yourself, with a helper agent if it takes long. Don't block on it:
only the questions that depend on that fact wait. **Decisions are mine**:
who we sell to, what we claim, what we never say. Put each one to me and
wait.

## Step 4. Write

The session is done when the frontier is empty: every gap answered or
written down, nothing silently assumed. Confirm with me that we agree
before you write.

For each gap:

- if I answered, propose the new line, with "source: owner interview" and
  today's date
- if I could not answer, add it to the file under `## Open questions`, as
  something to listen for on calls

Show me every change as old line and new line. Write nothing before my yes.

## Step 5. Run it again

Run it again once a month, and after each big change to the files. New
calls and deals open new gaps. That is the feedback loop.

## Rules

- Do not answer for me. A recommended answer is a proposal; a plausible
  guess written into a file is worse than an open question.
- Never ask me something you could look up.
- Done when every gap is either filled or written down as an open question.
