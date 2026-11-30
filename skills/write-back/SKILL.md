---
name: write-back
description: Turn an ad result into a proposed change to the context layer: what won, for whom, and the evidence, shown as old line and new line for the file's owner to approve. Use for "update the files from the ad results", or the "Results go back into the files" slide. Inbound.
---

# Write back

An ad result is a signal, like a call. It proposes a change. The owner of
the file approves it.

## Step 1. Read

1. The verdicts from `read-the-angle`, with the counts behind them.
2. The file each angle came from in `./gtm-context`.
3. `./record/` if it exists: what earlier rounds already said.

## Step 2. Log first

Add one entry per verdict to the record file for this month
(`./record/YYYY-MM.md`, create it if missing):

    date · ads · angle
    what we saw, with the count
    > file and line it bears on · mention N

The record is only ever added to. Ask me before writing it.

## Step 3. Decide whether a file should change

Propose a change to a file only when:

- the angle is old enough for a full sales cycle, and
- the result rests on more than a handful of my number, or it is the third
  separate mention of the same thing in the record.

Otherwise stop after the log entry and say what would have to happen for
the line to change.

## Step 4. Propose

For each change, show:

- the file and section
- the old line and the new line
- the evidence: angle, dates, count, source
- who owns the file

Also say what the result means for who we sell to. A winning angle often
says as much about the buyer as about the message: check `icp.md` as well
as `positioning.md`.

## Step 5. After my yes

Make the change, add "last reviewed" with today's date and "source: ad
results", and open a pull request if the folder is a git repository.

## Rules

- Never a silent write. Nothing changes in `./gtm-context` before I say yes.
- One loud week is a log entry, not a rule.
- Losing angles are worth a line too: what we tried that did not work.
