---
name: match-page
description: Write the top of the landing page as one HTML file on the laptop, so it repeats the ad's promise in the same words, then shows one proof and one button. Use for "write the landing page for this ad", "does my page match my ad", or the "The page repeats the ad" slide. Inbound.
---

# Match the page to the ad

The page keeps the promise the ad made, in the same words. A visitor who
clicked on one sentence should land on that sentence.

## Step 1. Read

1. The ad: its first line, its promise, its button.
2. `./gtm-context/positioning.md` and `./gtm-context/proof.md`.
3. The current page, if I give you its text or its address.

## Step 2. Write the top of the page

Only what is visible before scrolling:

- **Headline**: the ad's first line, or as close as the page allows.
- **One line under it**: who it is for and what changes for them.
- **One proof**: a named customer, a number or a quote from `proof.md`.
- **One button**: the same action as the ad.

## Step 3. Test it

- **Headline only**: reading just the headline, would a stranger know what
  we sell and to whom?
- **Same words**: list every word the ad and the headline share. If the
  pain is worded differently in the two, fix the page, not the ad.
- **Swap test**: with a competitor's logo on it, is the page still true?
- **One action**: count the buttons and links above the fold. Say what each
  one is for.

If I gave you an existing page, show its current top next to your version
and name the three biggest differences.

## Step 4. Build the file

Write the top of the page as one self-contained HTML file,
`./pages/<angle>.html`: styles inside the file, no external scripts, readable
on a phone. Use the colours and fonts from `voice.md` if it has them. Tell
me to open it in my browser.

## Step 5. Hand back

The file, the four elements, the test results, and what is missing from
`proof.md` if no proof fit.

## Rules

- The page stays a file on my laptop. Do not publish it or edit a live
  page. Publishing is a separate step: `publish-page`.
- If there is no proof in the files, leave the proof slot empty and say so.
- Next: launch, then `read-the-angle`.
