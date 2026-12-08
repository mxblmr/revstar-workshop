---
name: find-10x-clients
description: From closed deals, find the 10X clients, the ones with the fastest pipeline velocity and the highest lifetime value for the lowest acquisition cost, and what they had in common before they bought. Also reads lost and churned deals for who to keep off the list. Use for "who are my 10X clients", "what did my best customers have in common", or the step on the "The ICP comes from who closed" slide. Advanced track.
---

# Find the 10X clients

A 10X client is not just a big logo. It closed fast, it pays a lot over
time, and it cost little to win. Find those, then find what they shared
**before** they bought, so the next list can look for it today.

## Step 1. Get the deals

Read `./sources/deals.csv`. If it is missing, ask me for an export of closed
deals. For each deal I need:

| Field | Used for |
|---|---|
| Account | the name |
| First touch date | velocity |
| Closed date | velocity |
| Won or lost | the groups |
| Amount, and how often it is billed | lifetime value |
| Still paying, or the date they stopped | lifetime value and churn |
| Source or channel | acquisition cost |
| Touches, calls or meetings before close | acquisition cost |

Billing beats the CRM stage. If I can give you who is still paying, use it.
Past "won" deals are often not real wins. Rank proof by money: paid >
paid pilot > signed, not paid > free trial.

Ask me for CAC once. If I know it, use it. If I don't, do not block on it:
use touches before close as the stand-in for cost. A deal won in 3 touches
cost less than one that took 15. Say it is an estimate.

## Step 2. Three numbers per won deal

1. **Pipeline velocity:** days from first touch to closed won. Fewer is
   better.
2. **Lifetime value (LTV):** what the account has paid, plus what it is
   likely to pay. Monthly revenue × months they stay. If they are still
   paying, use the average lifetime of your customers, and say so.
3. **Acquisition cost (CAC):** the cost to win this account, if I gave it.
   Otherwise the number of touches before close.

Show the three numbers in a table, one row per won deal.

## Step 3. Pick the 10X group

Rank the won deals on **LTV ÷ CAC** (or LTV ÷ touches) and on **velocity**. The 10X group is
the top slice on both: high LTV for the cost, and fast. Usually the top 10
to 20 percent.

Name the rule you used and list the accounts. If a deal is high on one and
low on the other, list it apart as "almost".

If there are fewer than about ten won deals, say the sample is small and
treat what follows as hypotheses. Use a closer number too: pilots that
converted, trials actually in use.

## Step 4. What the 10X had in common before they bought

For each 10X account, look at what was true before the first contact: who
they were, what they had, what they had just done. Use deal notes, call
transcripts in `./sources/`, and what is public about the account.

List the traits that show up in most of the 10X group, with the accounts
that had each one. Look past firmographics: beliefs, recent moments, what
they had already tried, where they trained or learned.

## Step 5. Cut

Remove a trait if:

- it shows up in the Lost group at the same rate
- it only became true after they bought
- most accounts in the market have it

Keep a trait only if I could see it from outside, before contact: a
credential, a tool, a hire, a training, a filing, a location, a change of
owner.

## Step 6. Read the losses

From lost and churned deals, list what they had in common. A customer who
churned looked like a fit and was not. That is who to keep off the list.

## Step 7. Write it down

Show me the two or three traits that hold, each tied to named deals and to
the three numbers. After I agree, write them into `./gtm-context/icp.md`
under "Before they bought", and the exclusion traits under "Who we keep off
the list". Add the date and "source: closed deals".

## Rules

- Count before you interpret. Numbers first, interviews second.
- When reading call transcripts, count only what the customer raised
  unprompted. Tag each line as seller or customer; labels in transcripts
  are often wrong, so tag by what was said.
- Do not write a trait into `icp.md` that rests on one deal.
- Re-run it each month on new closed deals. Propose changes to `icp.md`,
  do not rewrite it.
- Next: `find-pain-signal`.
