---
name: join-sources
description: Join the pieces of a pain-qualified list from several sources, clean them, and shape them into one small database that is ready to enrich: accounts, people, tags with evidence, and a suppression list. Use for "join my sources", "clean my list", "get my list ready to enrich", or the step on the "No database has it. The pieces do" slide. Advanced track.
---

# Join, clean and structure the list

No single database has a pain-qualified segment. The pieces sit in different
sources. This skill joins them, cleans them, and leaves one tidy database
that is **ready to enrich**. It does not enrich: no emails, no mobiles, no
paid lookups.

Ready to enrich means: one row per real account, the right people attached
to it, every tag backed by evidence, nobody on the do-not-contact list, and
a count you trust.

## Workshop mode (default)

Read `./gtm-context/icp.md` and `positioning.md`. Read any other file only
if it exists. Never stop for a missing file: ask me at most 3 questions in
one message, then go on. But stop when the input this skill depends on
(the signal, the offer, a claim) is not agreed or is contradicted by
another file or skill, and say which. Never guess a fact. In the workshop,
keep it small: one account, at most 3 options; the rest is homework.

## Step 1. Read

1. `./gtm-context/icp.md`: the segment, the pain signal and who we keep off
   the list. If there is no signal yet, run `find-pain-signal` first.
2. The raw files in `./sources/`: exports, scrapes, downloads. List each one
   with its row count and its columns.

If a source named in `icp.md` has not been pulled yet, say so and stop.

## Step 2. The shape we fill

One small database (DuckDB or SQLite, a local file) with these tables:

| Table | One row per | Holds |
|---|---|---|
| `accounts` | business | name, domain, office phone, address, city, region, country, timezone, size, status, parent account for chains |
| `people` | person at an account | name, title, role type, any public ID (licence number, registry ID), LinkedIn URL if public. Email and mobile stay empty until enrichment |
| `account_tags` | tag on an account | type, value, confidence, evidence link, the exact sentence, evidence grade, source, date read |
| `people_tags` | tag on a person | same fields as `account_tags` |
| `tag_dictionary` | tag value | what it means and how it is assigned. Read this first |
| `sources` | source file | name, URL, date pulled, row count, terms of use |
| `suppressions` | blocked account or person | why, and until when: customers, open deals, competitors, partners, unsubscribes |

Two rules about where things live:

- The office line belongs to the account. A mobile belongs to a person.
- Segments, payer type, buyer type and the pain signal are **tags**, not
  columns. A new segment then needs no rebuild.

Show me the tag dictionary for this segment before filling anything: the
signal, the sub-signal, the exclusions, and two or three buyer types.

## Step 3. Join

- Pick the join key for each pair of sources: a public ID where one exists
  (registry number, licence number, domain), otherwise name plus address.
- Start from the widest source, and join the narrowest signal last.
- Where a match is fuzzy, have a small, cheap model judge it row by row
  with both rows side by side. Pick the model by the job and expect to swap
  it. Keep its answer and its reason.
- Say how many rows matched, how many were fuzzy, and how many were lost.

## Step 4. Clean

In this order:

1. **Normalise:** names in one case, phones in one format with country
   code, addresses split into fields, domains without `www` or paths.
2. **Deduplicate:** one row per account. Same domain, same phone or same
   address means the same account until shown otherwise. Merge, and keep
   every source on the merged row.
3. **Chains:** link locations of one business to a parent account.
4. **People:** attach each person to one account. A person at two accounts
   gets two rows only if both are real.
5. **Remove** what `icp.md` keeps off the list, and everyone in
   `suppressions`. Keep the removed rows in a separate table with the
   reason, so nothing is lost.
6. **Flag gaps:** accounts with no domain, no phone, or no person. They
   stay, tagged, because enrichment may fill them.

## Step 5. Evidence

A tag with no evidence is not written. Grade each source:

| Grade | Source | Counts as |
|---|---|---|
| A | The account's own website, a government registry, a licence board, a certification body's directory | Enough alone |
| B | The person's own LinkedIn, an official speaker or exhibitor page, a known professional directory | Enough alone for a person tag. Two needed for an account tag |
| C | Blogs, aggregators, review sites, scraped profiles, unsigned pages | Never enough. Kept as a lead to check |

## Step 6. Check

Before you call it ready:

- **Known answers:** run five accounts I already know through it: two
  customers, one lost deal, one clear non-fit, one trap where a weak source
  is wrong. All five must land where they should.
- **Second look:** open the evidence link for 20 random rows and confirm the
  sentence supports the tag.
- **Counts:** accounts, people, accounts with the pain signal, accounts with
  at least one named person, rows removed and why.

If a check fails, stop and tell me what failed. Do not mark the list ready.

## Step 7. Hand back

- The database file and the tag dictionary.
- A table of counts after each step: raw, joined, deduplicated, removed,
  ready.
- The check results.
- Ten rows to judge by hand, yes or no against `icp.md`.
- What enrichment will need to fill: which fields, for how many people, and
  what it would cost per channel. Do not run it.

## Rules

- Public sources first. Ask me before paying for data or calling a paid API.
- Respect each source's terms. If a source forbids automated access, say so
  and propose another.
- Never overwrite a raw file. Clean into new tables.
- No passwords, API keys or private contact details in any file you write.
- Next: `what-they-steal`.
