---
name: write-ad
description: Write one ad from one angle, in the buyer's words, with the buyer named in the first line. Checks the ad against voice.md and proof.md. Use for "write the ad", "draft a Meta or LinkedIn ad", or step 2 of the "One ad, one page" exercise. Inbound.
---

# Write the ad

One ad, one angle, one pain. If I have not picked an angle, run
`find-angles` first and ask me which one.

## Step 1. Read

1. The angle I picked, and the line in the file it comes from.
2. `./gtm-context/icp.md`: who the buyer is and the words they use.
3. `./gtm-context/voice.md` if it exists: how we sound, what we never say.
4. `./gtm-context/proof.md` if it exists: what we are allowed to claim.

## Step 2. Write

- **First line**: the buyer and the pain, 12 words or fewer. Someone who is
  not the buyer should know by the end of it that this is not for them.
- **Body**: two or three short sentences. What changes for them, said as an
  outcome. One proof if `proof.md` has one that fits; none if it does not.
- **Button**: one action, the same one the landing page offers.

Write three versions of the first line. Keep the body the same.

## Step 3. Check

- Swap test: put a competitor's name on the ad. If it is still true, it is
  too generic. Rewrite until it is not.
- Every claim traces to a line in a file. Quote the line next to the claim.
- Nothing from the never-say list in `voice.md`.
- No number that is not in `proof.md`.

## Step 4. Hand back

Save the ad to `./ads/<angle>/ad.md`: the ad, the three first lines, and
under each claim the file and line it comes from. Then the one sentence the
image and the landing page have to repeat.

Nothing is uploaded to an ad platform. It is a file on my laptop.

## Rules

- One pain per ad. A second pain is a second ad.
- If the files cannot support the claim the angle needs, stop and tell me
  which file is missing what.
- Next: `make-ad-image`, then `match-page`.
