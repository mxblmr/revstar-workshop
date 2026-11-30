---
name: run-the-loop
description: Run the feedback loop once: read a new call transcript or closed deal, compare it with the context layer, log the evidence in the record, and propose changes as old line and new line for the owner to approve. Use for "update my files from this call", the Monday update, or exercise 3 of the workshop. Part 2.
---

# Run the loop once

Context goes stale the day it is written. Calls and closed deals propose
changes; the owner of the file approves them.

## Step 1. Collect

Ask me for what is new: a call transcript, a closed deal, a reply. It
should be something the files have not seen. If you have a connector to my
call recorder or CRM, offer to fetch last week's instead.

## Step 2. Compare

Read `./gtm-context`. For the new material, list what it:

- **confirms**: a line in a file that the customer said again
- **contradicts**: a line the customer's words go against
- **adds**: something no file mentions

Count what the customer said, not the rep. Quote the customer word for
word.

## Step 3. Log

Add each point to this month's record file, `./record/YYYY-MM.md` (create
the folder and file if missing):

    date · source · won, lost or open
    "the quote"
    > file and topic it bears on · mention N

The record is only ever added to. Look through earlier entries to set the
mention count. Ask me before writing.

## Step 4. Propose

A line in a file changes only on the third separate mention, or when I
tell you the evidence is strong enough. One loud prospect is a log entry,
not a rule.

For each change that qualifies, show:

- the file and section
- the old line and the new line
- the quote and the call or deal it came from

For the rest, say what would have to happen for the line to change.

## Step 5. After my yes

For each line I accept or edit, make the change. Put my name and today's
date under "Last reviewed". If the folder is a git repository, offer to
open a pull request instead of writing directly.

## Rules

- Never a silent write. The output is a proposed change, not an edited
  file.
- Each proposed line carries its source.
- Remove what no recent call supports, and say that you are proposing a
  removal.
- Done when one file changed and I can point to the sentence in the call
  that caused it.
