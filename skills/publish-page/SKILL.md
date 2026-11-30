---
name: publish-page
description: Put a locally built landing page online, after the owner has read it and said yes. Checks claims and secrets first, then deploys the HTML file to a static host such as Cloudflare Pages and returns the link. Use for "publish this page", "put my landing page online", or level 1 of the "Local first" slide. After the workshop.
---

# Publish the page

The workshop exercise stops at a file on my laptop. This skill takes that
file to a link. It publishes something public, so it does nothing without
my yes.

## Step 1. Read what is going out

Open the HTML file I name (default: the newest file in `./pages/`). Show me
its headline, its claims and its links.

## Step 2. Check before publishing

- Every claim and number traces to `./gtm-context/proof.md`. List any that
  do not.
- No passwords, API keys, internal notes, customer contact details or
  [TO CONFIRM] marks in the file. Search for them.
- The button goes somewhere real: a form, a booking link or an email
  address I gave you.
- The page says who we are. No other company's logo or name.

If a check fails, stop and tell me. Fix only what I approve.

## Step 3. Ask

Tell me exactly what will become public and where, and ask for a yes.

Publishing needs an account with a host. I create the account and sign in
myself. Do not create an account or enter credentials for me.

## Step 4. Deploy

With Cloudflare Pages and the folder `./pages`:

    npx wrangler pages deploy ./pages --project-name <name>

The command signs me in through the browser the first time. If it fails or
has changed, read the host's current documentation rather than guessing.
Any static host works the same way: one folder in, one link out.

## Step 5. Hand back

- The link, opened and checked: the page loads and the button works.
- What is now public.
- How to take it down again.

## Going further

- **Connected**: my own domain, my form or booking link, my tracking, so a
  lead lands in the CRM. Each of these is a setting I change myself or
  approve one by one.
- **A page per ad**: keep the pages in the same git repository as
  `./gtm-context`, and let the host rebuild and publish on every merge. A
  change to the page is then a pull request someone approves.

## Rules

- Never publish without a yes given in this conversation for this page.
- Do not put the context layer itself online. It says where we lose.
