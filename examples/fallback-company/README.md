# Fallback company: Couldabeen

A made-up company for anyone who comes to the workshop without their own
data, or who can't share it. Every name, number and call in here is
fictional, including the customers, the people and the competitors.

**Couldabeen** is an AI agent that sits in a company's calendar, joins the
recurring internal meetings, and replaces the ones that could have been an
email with a written summary, the decisions and who owns what. Its mascot is
Neil, a polite ghost who attends so you don't have to. Sold per seat to
Canadian software and services companies. About 140 customers, 20 closed-won
deals in the file, 10 lost.

## Use it

Copy `sources/` into your workshop folder, then run the skills as if it
were yours:

```
cp -r examples/fallback-company/sources ./sources
```

Keep `holdout/` aside. It is the call the context layer has not seen, for
exercise 03, "Run the loop once".

## What is inside

| File | For |
|---|---|
| `sources/deals.csv` | 30 closed deals, won and lost: dates, headcount, monthly price, still paying, source, touches |
| `sources/transcripts/` | 7 discovery calls, seller and customer lines marked |
| `sources/sales-deck.md`, `one-pager.md`, `pricing.md` | Sales docs |
| `sources/costs.md` | Rough cost per channel, if a skill asks for CAC |
| `sources/competitors.md` | Who they lose to |
| `sources/target-account.md` | One account to write the cold email to |
| `sources/website.md`, `brand.md` | Inbound: the home page text and brand colours |
| `sources/ads.csv` | Inbound: ad results by angle |
| `holdout/` | One call kept back for the loop exercise |

There are patterns in the data for the skills to find. Don't read the
answers first: run the skills and see what they find.
