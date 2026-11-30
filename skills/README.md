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
| `build-context-layer` | `icp.md` and `positioning.md`, drafted from your closed deals, docs and calls, then an interview |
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

The outbound skills from the deck (`build-test-list`, `reframe-offer`,
`write-cold-email`, `read-the-round`, `find-10x-clients`,
`find-pain-signal`, `join-sources`, `what-they-steal`) are being reviewed
and will be added here.

## In every skill

- Cite the file behind every line. If a file cannot answer, stop and say so.
- Nothing is published, sent, launched or written to a file in
  `./gtm-context` without your yes.
- No passwords, API keys, contracts or customer contact details in any file
  a skill writes.
