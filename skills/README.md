# Workshop skills

The steps of the workshop, written down as skills so nobody has to retype a
prompt. Each one reads your context layer in `./gtm-context` and stops when
a file cannot answer.

## How to use them

1. Copy this `skills/` folder into your project. For Claude Code, copy it
   to `.claude/skills/`. For Codex and other tools, keep it as `skills/`
   and point your `AGENTS.md` at it.
2. Open the folder that holds `./gtm-context` in Claude Code or Codex.
3. Ask for a skill by name, for example: "Run the build-context-layer
   skill."

Everything stays on your laptop unless a skill says otherwise and you say
yes.

## The context layer (part 1)

| Skill | What you get |
|---|---|
| `build-context-layer` | asks what you have, then the Basic folder (seven files and an index) or the Advanced one, drafted from your deals, billing, calls and docs, then an interview |
| `test-the-layer` | the same task with and without the files, and the top gap to fix |
| `gap-interview` | what is missing or vague in the files, asked one question at a time |

## The feedback loop (part 2)

| Skill | What you get |
|---|---|
| `run-the-loop` | one new call or deal, logged in the record, with a proposed change to a file |

## Inbound (part 4)

Ads and pages:

| Skill | What you get |
|---|---|
| `find-angles` | one angle per file, each quoting the line it came from |
| `write-ad` | one ad on one pain, the buyer named in the first line |
| `make-ad-image` | the ad's image, built as a file on your laptop |
| `match-page` | the top of the landing page as one HTML file, in the same words as the ad |

The loop:

| Skill | What you get |
|---|---|
| `read-the-angle` | your number by angle, and a verdict: keep, fix or stop |
| `write-back` | the winning angle, proposed as a change to the file |

After the workshop:

| Skill | What you get |
|---|---|
| `publish-page` | the local page put online, after you have read it and said yes |

## Outbound (part 3)

Basic, when you do not have enough context yet:

| Skill | What you get |
|---|---|
| `build-test-list` | a creative source for about 3,000 accounts, 6 to 8 filters, no enrichment yet |
| `reframe-offer` | an offer that makes one of the four B2B promises |
| `write-message` | one message written once (fixed skeleton, blanks per account), spun into your channel: cold call script, email, LinkedIn, letter |

Advanced, once you have learned:

| Skill | What you get |
|---|---|
| `find-10x-clients` | the clients fastest to close with the highest LTV for the CAC, and what they shared before buying |
| `find-pain-signal` | one signal only the pain produces, or 10 experiments with sources you can scrape |
| `join-sources` | the pieces joined, cleaned and shaped into a database ready to enrich |
| `what-they-steal` | a 10-question interview about your customers, then 10 experiments |

## In every skill

- Cite the file behind every line. If a file cannot answer, stop and say so.
- Nothing is published, sent, launched or written to a file in
  `./gtm-context` without your yes.
- No passwords, API keys, contracts or customer contact details in any file
  a skill writes.
