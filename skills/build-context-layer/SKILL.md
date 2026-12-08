---
name: build-context-layer
description: Build a GTM context layer (a folder of plain files every AI tool reads first) from what you have in hand: closed deals, billing, call transcripts, sales docs, website. Asks what you have first, then builds the Basic folder (seven files and an index) or the Advanced one (per segment, one card per competitor, personas, pricing, priorities, learnings, plays). Use for "build my context layer", "write my ICP file", or exercise 1 of the workshop. Part 1.
---

# Build the context layer

You are building my GTM context layer: a folder of plain files that every
AI tool reads before it does any work for me. Numbers first, interview
second. Build only what my sources can support.

## Step 1. Ask me what I have in hand

Before reading anything, ask me in one message, as a checklist I can tick:

- **Deals:** an export of closed deals, won and lost, with dates and amounts
- **Billing:** who is still paying (Stripe, invoices), and since when
- **Calls:** how many call transcripts (Gong, Granola, Fireflies, Zoom...)
- **Signed contracts** (DocuSign, PandaDoc...)
- **Sales deck, one-pager, proposals**
- **Website** URL
- **Lost-deal notes**, or the names of competitors you lose to
- **Case studies, reviews, customer quotes**
- **Your best emails** and any brand guide
- **Pricing** and discount rules
- **This quarter's priorities**
- **Connectors** this tool can already read: CRM, call recorder, billing,
  e-signature, docs

Also look in `./sources/` and list what is already there.

## Step 2. Pick the track

Show me which track my sources support, and why, then wait for my yes.

**Basic** (fewer than about 5 paying customers, or fewer than 5 calls):
the starter folder.

    gtm-context/
    ├─ AGENTS.md        which file to read for which job
    ├─ positioning.md   why customers buy, instead of what
    ├─ offer.md         what a stranger gets for replying
    ├─ icp.md           who buys, who does not, their words
    ├─ competitors.md   a battle card each: where you win and lose
    ├─ objections.md    what buyers push back on, the answer that worked
    ├─ proof.md         numbers, named customers, quotes
    └─ voice.md         how you sound, what you never say

**Advanced** (paying customers in more than one segment, 10 calls or
more): the starter folder, split and extended.

    gtm-context/
    ├─ AGENTS.md
    ├─ positioning.md   with messaging by segment
    ├─ offer.md
    ├─ icp/             icp.md (tiers, anti-ICP) + one file per segment
    ├─ competitors/     one card per competitor or old way
    ├─ objections.md
    ├─ proof.md
    ├─ voice.md         with a never-say list
    ├─ personas.md      who signs, who runs it, who blocks
    ├─ pricing.md       prices, discount and qualification rules
    ├─ priorities.md    what matters this quarter
    ├─ learnings.md     what ran, what worked, what lost
    └─ plays/           one file per play you repeat

In the workshop, start with `icp.md` and `positioning.md`. Build the rest
after.

Then show me which source feeds which file. A file with no source gets a
skeleton with its open questions marked [TO CONFIRM], not invented text.

| File | Built from |
|---|---|
| icp | deals, billing, calls |
| positioning | win notes, calls, website, deck |
| offer | deck, proposals, pricing |
| competitors | lost deals, calls (the tool they used before) |
| objections | calls: what buyers raised without being asked |
| proof | billing, case studies, quotes from calls |
| voice | best emails, brand guide, website |
| personas | calls, signed contracts (who signed) |
| pricing | price list, proposals, billing |
| priorities | me |
| learnings | lost deals, past campaigns, me |
| plays | the steps your best deals went through |

## Step 3. Count

From deals and billing, tell me:

- who closed, how fast, and for how much
- who left within 90 days of signing
- what the fastest and largest wins have in common that the others do not

A closed deal is not a good customer. CRM stages lie: rank proof by money,
strongest first: paid > paid pilot > signed, not paid > free trial. A tier
is built on paid customers only; the rest can support it, never define it.

If fewer than about five customers really pay, say the sample is small and
use a closer number instead: pilots that converted, trials actually in use.

## Step 4. Read

Read the calls and docs. In transcripts, count what the customer said, not
what the rep said. Speaker labels are often wrong: credit each line by what
was said, and drop the doubtful ones. Read many calls with cheaper helper
agents, about ten calls each, all under the same rules.

From the calls, collect for every file at once:

- worries raised without being asked, and in how many calls (objections)
- the tools or old ways they compare you to (competitors)
- why they bought, in their words (positioning, proof)
- who signs and who runs it day to day (personas)

Quote buyers word for word, each with its source.

## Step 5. Interview me

Ask one question at a time about what the numbers do not show: what was
true of the best customers before they bought, why some stopped, what we
must never say. Offer the likely answer from the data so I can confirm in
one click. Follow up when my answer is vague. Stop after ten questions.

## Step 6. Write, one file at a time

Show me one file (or one section) at a time and write it only after I say
yes. Mark `icp.md` as a first version and add "Experiments to come":
segments to test next. New segments go there, not into the tiers.

`icp.md` sections:

    ## Who closed
    ## Before they bought
    ## Who we sell to
    ## Who we do not sell to
    ## The buyer (who signs, who runs it day to day, what they worry about)
    ## Their words
    ## Experiments to come (segments to test next)
    ## Last reviewed

Write `AGENTS.md` last: which file to read for which job.

## Step 7. Keep it true

Run this skill again every week or two on the new deals and calls, and
propose changes instead of rewriting. That is the feedback loop: the files
get truer every round. Schedule it if your tool can.

## Rules

- Numbers before opinions: a claim about fit cites the deals behind it.
- Quote buyers word for word and name the source of each claim.
- When two sources disagree, show me both and ask which is true.
- Say who we do not sell to, with one real lost deal behind it.
- Mark anything you guessed as [TO CONFIRM].
- One page per file. End each with: last reviewed, date, sources used.
- Cut every sentence a competitor could say about themselves.
- Next: `test-the-layer`.
