# RevStar workshop: presenter outline

Build a portable GTM context layer. Tuesday, December 8, Espace CDPQ, Montréal. Maxime (Meo Health) and Marceau (FLiiP).

Deck: https://presentation.meohealth.com/revstar-workshop (93 slides). Slide numbers below match the deck.

The "Who" column is ours to fill in. The agenda slide already assigns Outbound to Maxime and Inbound to Marceau. The framework, the context layer and the loop are marked "Both", so those rows are where we split. A suggested split is at the end.

Legend: **[BUILD]** the room works on their laptop. **[ASK]** a question to the room.

---

## 0. Opening (1:15)

| # | Slide | What to say | Who |
|---|---|---|---|
| 1 | Context beats models | Welcome. Title of the day. | |
| 2 | The afternoon, hour by hour | Walk the agenda in one minute. Laptops open the whole time. | |

## 1. The framework (1:15 – 1:45, Both)

### Why we are here
| # | Slide | What to say | Who |
|---|---|---|---|
| 3 | Why we are here | Section opener. | |
| 4 | … is all you need | Start with the paper title as published. | |
| 5 | Intelligence is not the bottleneck | Alexandr Wang (Meta). | |
| 6 | The genius was not in the meeting | Ali Ghodsi (Databricks). | |
| 7 | Context is everything the model sees | Define the word before using it all afternoon. | |
| 8 | The model knows the world. It does not know you. | Why the same tool writes a generic email for you and a sharp one for someone else. | |

### The problem
| # | Slide | What to say | Who |
|---|---|---|---|
| 9 | More access, same answers | Section opener. | |
| 10 | Four ways we gave AI context | Tell it as a story the room lived through. | |
| 11 | Then we connected everything | Everyone's drive. | |
| 12 | And the model decides when to look | With connectors, the model chooses whether and where to search. | |
| 13 | More context is not better context | Three 2026 results. | |
| 14 | In sales, the gap is context | Three 2026 numbers. | |
| 15 | What the industry said in 2026 | Four voices, same message. | |
| 16 | A context layer does three jobs | The definition for the rest of the day. | |
| 17 | Your edge is the context you give them | The thesis. | |
| 18 | What you leave with | This is a build session, not a lecture. | |

## 2. The context layer (1:45 – 2:30, Both, shared with part 3)

### What goes in
| # | Slide | What to say | Who |
|---|---|---|---|
| 19 | The context layer | Section opener. | |
| 20 | Your GTM knowledge, written once | **[ASK]** How many times this week did you re-explain your ICP or tone to an AI? | |
| 21 | The ideal, and what we build today | Two pictures, so nobody confuses them. | |
| 22 | Seven files and an index | The six files every guide lists, plus offer.md. | |
| 23 | What others put in theirs | Our layer compared with about ten published guides. | |
| 24 | It starts small and builds up | Starter files are the beginning, not the final shape. | |
| 25 | Inside icp.md | Walk the headings. Kyle Norton quote (Lassie, Owner). | |
| 26 | Inside a battle card | The one-page answer to "we are also looking at them". | |

### The format and how to share it
| # | Slide | What to say | Who |
|---|---|---|---|
| 27 | Why plain markdown | We now write for the AI first. | |
| 28 | One repo, two readers | Agents first does not mean worse for people. | |
| 29 | Many ways to read it | One source, many views: hosted site, Notion, Slack. Never edit a copy. | |
| 30 | A view in Notion | Meo's company brain in Notion. | |
| 31 | A view on an internal site | Markdown rendered as a private site. | |
| 32 | It feeds the rest of the business | Product, CS and marketing read the same files. | |
| 33 | Several small files, one index | The index is read on every task, the rest only when needed. Fewer tokens, fewer mistakes. | |
| 34 | Specific, sourced, short, honest, current | The quality bar. Most first drafts fail on "specific". | |

### Build it
| # | Slide | What to say | Who |
|---|---|---|---|
| 35 | You do not write it by hand | Nobody starts from an empty file. | |
| 36 | The builder prompt | A starting point, not a magic formula. | |
| 37 | Build your own context layer | **[BUILD]** Exercise 01. Walk the room. | |
| 38 | Test with and without | **[BUILD]** The proof moment. | |

### Where it lives
| # | Slide | What to say | Who |
|---|---|---|---|
| 39 | One folder, every tool points to it | The rule: one source. | |
| 40 | Why a Git repository | Git explained for non-developers. | |
| 41 | First a proposal, then a fact | The pull-request workflow. | |
| 42 | Any tool, one repo | Any tool that connects to GitHub. **[BUILD]** Ask your AI for a CLAUDE.md / AGENTS.md sync script. | |
| 43 | Start simple. Move when it hurts | Shared folder first. Warning: never put secrets or API keys in the repo. | |

## 3. The feedback loop (1:45 – 2:30, Both, shared with part 2)

| # | Slide | What to say | Who |
|---|---|---|---|
| 44 | The feedback loop | Section opener. | |
| 45 | Context goes stale the day you write it | The market moves, competitors ship, pricing changes. | |
| 46 | Unkept, it rots. Kept, it compounds | Unmaintained layers die; maintained ones compound. Slite survey, Kyle Norton. | |
| 47 | Each signal keeps the whole context layer updated | Calls, rep edits, won and lost deals, replies: where each one goes. | |
| 48 | Evidence first, conclusions second | New facts land in a record before they change a file. | |
| 49 | The AI proposes, a person merges | Four rules. | |
| 50 | Give each file a trigger | When each file gets updated. | |
| 51 | Four levels. Start at zero | How much to automate. Every level keeps human approval. | |
| 52 | Keep a small test set | Four steps. Step 04: a human grades it. That is where taste comes in. | |
| 53 | Run the loop once | **[BUILD]** Run it by hand once before scheduling it. | |

*2:30 – 3:00 Networking break*

## 4. Outbound play (3:00 – 3:45, Maxime)

| # | Slide | What to say | Who |
|---|---|---|---|
| 54 | Outbound play | Section opener. | Maxime |
| 55 | Start basic, earn advanced | Two tracks. How much context you have decides which one. | Maxime |
| 56 | Outbound is just three things | List, offer, channel. | Maxime |

### Basic track (Eric Nowoslawski's method; example: cash-pay neurology clinics)
| # | Slide | What to say | Who |
|---|---|---|---|
| 57 | Not enough context? Start wider | 3,000 accounts, 6–8 filters, one hypothesis. **[BUILD]** build-test-list skill. | Maxime |
| 58 | Where the list comes from | Associations, creative sources (NPI, conferences, job posts), RapidAPI Local Business, Clay + LinkedIn. **[BUILD]** | Maxime |
| 59 | Why people buy | Eric's six things an offer can promise. **[BUILD]** reframe-offer skill. | Maxime |
| 60 | An offer built for a stranger | Fix the offer before the list or the copy. | Maxime |
| 61 | Inside offer.md | The seventh file. | Maxime |
| 62 | Short, no pitch, one proof | Meo's cold email, with an A/B split built from the two questions asked most on sales calls. | Maxime |
| 63 | Run experiments fast, learn faster | The loop applied to outbound. | Maxime |

### Advanced track (Jordan Crawford's method; example: headache-certified neurologists trained at NYU or Mount Sinai)
| # | Slide | What to say | Who |
|---|---|---|---|
| 64 | The ICP comes from who closed | Closed-won and closed-lost. | Maxime |
| 65 | Qualify by pain, not by title | Source from a segment the pain already qualified. | Maxime |
| 66 | Calls told us where to narrow | Meo example. | Maxime |
| 67 | No database has it. The pieces do | Join public sources. | Maxime |
| 68 | The list is the message | Our numbers on the neurologist segment. | Maxime |
| 69 | What would they steal? | Jordan's question. Open question to the room. | Maxime |
| 70 | Watch what they do | Meo channel example. | Maxime |
| 71 | The page and the replay | QR landing page and the replay. | Maxime |
| 72 | Each round fixed one line | Our three rounds at Meo. | Maxime |

### Builds
| # | Slide | What to say | Who |
|---|---|---|---|
| 73 | What makes them answer? | **[BUILD]** Basic challenge. | Maxime |
| 74 | What did your wins have in common? | **[BUILD]** Advanced challenge. | Maxime |
| 75 | Find your segment | **[BUILD]** Advanced challenge. | Maxime |
| 76 | The skills you take home | The eight skills in the workshop repo. | Maxime |

## 5. Inbound play (3:45 – 4:20, Marceau)

| # | Slide | What to say | Who |
|---|---|---|---|
| 77 | Inbound play | Section opener. | Marceau |
| 78 | One file behind the ad, the page and the call | Live example: one pain, the ad, the landing page headline. | Marceau |
| 79 | Each file gives you an angle | Creative is the targeting now. | Marceau |
| 80 | The page repeats the ad | Message match. | Marceau |
| 81 | It does not end at the click | Speed to lead. | Marceau |
| 82 | Judge an angle on your own number | "Meetings held" is our choice, not a rule. | Marceau |
| 83 | Results go back into the files | The loop, pointed at ads. | Marceau |
| 84 | Write your judgment down once | Automate the weekly judgment. | Marceau |
| 85 | One ad, one page | **[BUILD]** Three angles from three files. | Marceau |

## 6. Teardown and close (4:20 – 5:00, the room)

| # | Slide | What to say | Who |
|---|---|---|---|
| 86 | Teardown and next steps | Section opener. | |
| 87 | Four drafts, one folder | 30 seconds on what is now on their laptops. | |
| 88 | Five questions we ask of any layer | Live teardown. Line up a volunteer before the break, plus a backup. | |
| 89 | What changes on Monday? | Group discussion, 15 minutes. | |
| 90 | What to build next, what to skip | The afternoon as a to-do list. | |
| 91 | Let it find the gaps | Take-home: run the gap-interview skill. | |
| 92 | What we read to build this | Sources. Leave it up while people pack. | |
| 93 | Your next week | Four actions, then the thesis again. | |

---

## Suggested split for the shared parts

One option to start the conversation:

- **Maxime:** opening (1–2), the problem (9–18), what goes in and build it (19–26, 35–38).
- **Marceau:** why we are here (3–8), format and sharing (27–34), where it lives (39–43).
- **Feedback loop (44–53):** whoever has the stronger loop story. Maxime has the Meo examples; Marceau could tie it to ad results, which sets up Inbound.
- **Close (86–93):** Marceau runs the teardown, Maxime closes on the thesis (93).

Timing check: 1:45 – 2:30 covers 35 slides (19–53) with three builds. That block is the tightest.
