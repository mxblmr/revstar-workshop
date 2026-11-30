---
name: build-context-layer
description: Build the first two files of a GTM context layer, icp.md and positioning.md, from closed deals, sales docs and call transcripts, then an interview. Use for "build my context layer", "write my ICP file", or exercise 1 of the workshop. Part 1.
---

# Build the context layer

You are building my GTM context layer: a small folder of plain files that
every AI tool reads before it does any work for me. Today we write two of
them. Numbers first, interview second.

## Step 1. Check the sources

Look in `./sources/`. I should have:

- `deals.csv`: closed deals, won and lost, with dates, amounts, and whether
  the customer is still paying. If it is missing, ask me for an export or
  for the last ten deals by hand.
- my sales deck and docs
- 2 to 5 call transcripts

List what you found and what is missing. Start anyway with what is there.

## Step 2. Count

From `deals.csv`, tell me:

- who closed, how fast, and for how much
- who left within 90 days of signing
- what the fastest and largest wins have in common that the others do not

A closed deal is not a good customer. Use "still paying" to decide who
counts as won.

## Step 3. Read

Read the rest of `./sources/`. In transcripts, count what the customer
said, not what the rep said. Collect buyer quotes word for word, each with
its source.

## Step 4. Interview me

Ask me one question at a time about what the best customers had in common
before they bought: what was true of them that the numbers do not show.
Follow up when my answer is vague. Stop after ten questions.

## Step 5. Write

Create `./gtm-context/icp.md` with these sections:

    ## Who closed
    ## Before they bought
    ## Who we sell to
    ## Who we do not sell to
    ## The buyer
    ## Their words
    ## Last reviewed

Create `./gtm-context/positioning.md`: why customers buy, instead of what
else, in their words.

Then create `./gtm-context/AGENTS.md`: a short index that says which file
to read for which job.

## Rules

- Numbers before opinions: a claim about fit cites the deals behind it.
- Quote buyers word for word and name the source of each claim.
- When two sources disagree, show me both and ask which is true.
- Say who we do not sell to, with one real lost deal behind it.
- Mark anything you guessed as [TO CONFIRM].
- One page per file. End each with: last reviewed, date, sources used.
- Cut every sentence a competitor could say about themselves.
- Next: `test-the-layer`.
