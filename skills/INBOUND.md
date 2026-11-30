# Inbound skills

Five skills, one per step of the inbound section of the workshop. Each one
reads your context layer in `./gtm-context` and stops when a file cannot
answer.

## How to use them

1. Copy this `skills/` folder into your project (for Claude Code, into
   `.claude/skills/`).
2. Open the folder that holds `./gtm-context` in Claude Code or Codex.
3. Ask for a skill by name, for example: "Run the find-angles skill."

## Ads and pages: build

| Skill | What you get |
|---|---|
| `find-angles` | one angle per file, each quoting the line it came from |
| `write-ad` | one ad on one pain, the buyer named in the first line |
| `match-page` | the top of the landing page, in the same words as the ad |

## The loop: read and write back

| Skill | What you get |
|---|---|
| `read-the-angle` | your number by angle, and a verdict: keep, fix or stop |
| `write-back` | the winning angle, proposed as a change to the file |

## In every skill

- Cite the file behind every line. If a file cannot answer, stop and say so.
- Nothing is published, launched or written to a file without your yes.
