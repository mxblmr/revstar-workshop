---
name: test-the-layer
description: Test a context layer by running the same task (default: a phone opener) with and without the files, marking which sentences only this company could send, and naming the top gap. Use for "does my context layer work", "test my files", or exercise 2 of the workshop. Part 1.
---

# Test with and without

The test for a context layer is simple: does the same prompt give a
different answer when the files are loaded?

## Step 1. Pick the task

Ask me for one real account and one task. Default: a phone opener to that
account, the first 30 seconds of a cold call, in three parts:

1. **Permission, with context.** Something true about them, then own it:
   "This is a cold call, but a researched one. Can I take 30 seconds to say
   why I called? You can hang up if it doesn't make sense."
2. **The problem.** "Typically when I talk to `[peers like them]`, they
   `[a problem so specific it stings]`." Then one sentence: "We do X so
   that `[the problem goes away]`."
3. **An interest-based ask.** Not a meeting: "I know I'm calling out of the
   blue. Would you be open to taking a look?"

Never open with "How's your day going?" or "Did I catch you at a bad time?".
About 80 words, written to be said out loud.

## Step 2. Without

Write the opener without reading anything in `./gtm-context`. Use only what
you know in general. Label it "Without the files".

If you have already read the files in this session, do not write it
yourself: hand this step to a fresh helper agent with no files and no
session history, or tell me to run it in a new chat.

## Step 3. With

Read `./gtm-context/AGENTS.md`, then the files it points to for this task.
Write the opener again. Label it "With the files".

## Step 4. Mark

Go through both versions sentence by sentence. For each one, say whether
any company could send it or only we could. For the "only we" sentences,
quote the line in the file it came from.

## Step 5. Find the gap

Tell me what is missing or contradictory in the files: the claim you
wanted to make and could not support, the section that was empty, the two
lines that disagree.

Propose the fix for the top gap only, as old line and new line. After my
yes, make it and put today's date on the file.

## Hand back

- Both openers, short enough to read out loud.
- One sentence only we could send.
- One gap the files exposed, and its fix.

## Rules

- Do not improve the "without" version with what you learned from the
  files.
- If the two versions are nearly the same, say so. That is the finding.
