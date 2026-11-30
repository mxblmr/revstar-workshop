---
name: make-ad-image
description: Make the image for an ad written from the context layer, as files on the laptop: a designed HTML creative rendered to PNG, or an AI-generated picture with the text laid over it. Use for "make the image for this ad", "create the ad creative", or step 2 of the "One ad, one page" exercise. Inbound.
---

# Make the ad image

The image carries the same angle as the text. Someone who sees only the
image should still know who it is for and what the pain is.

Everything is made as files on my laptop. Nothing is uploaded to an ad
platform.

## Step 1. Read

1. The ad from `write-ad`: first line, body, button.
2. `./gtm-context/voice.md` if it exists: colours, fonts, what we never
   show or say. If there are no brand rules, ask me for two colours and
   keep it plain.
3. `./gtm-context/icp.md`: who has to recognise themselves.

## Step 2. Choose the route

Tell me which route you are taking and why.

**Route A, designed creative (works in any tool).** Build the image as one
self-contained HTML file: a fixed-size canvas, the first line of the ad as
the headline, one short supporting line, the logo if I gave you one. Text
set in HTML is always spelled right.

**Route B, generated picture.** Use this only if you have an image
generation tool in this session. Write the prompt first and show it to me:
the scene, the person or place, the light, the mood. Ask for no text in the
picture, because image models misspell. Then lay the headline over the
picture with HTML, as in route A.

If you have no image tool and I want a picture, give me the prompt to paste
into one, and build route A in the meantime.

## Step 3. Build

- Save to `./ads/<angle>/`: `image.html`, and `image-prompt.md` for
  route B.
- Sizes: 1080 by 1080 first. Then 1080 by 1350 and 1080 by 1920 if I ask.
- Headline: 8 words or fewer, large enough to read on a phone.
- One idea per image. No feature list.

## Step 4. Render

If you can run a browser, render the HTML to PNG at the exact size and save
it next to the HTML. For example, with Playwright installed:

    npx playwright screenshot --viewport-size=1080,1080 image.html image.png

If you cannot, tell me to open the HTML file in my browser and take the
screenshot myself.

Look at the result. Check the text is not cut off and reads at a glance.

## Step 5. Check

- Five-second test: who is it for, and what is the pain?
- Swap test: with a competitor's logo on it, is it still true?
- The headline uses the same words as the ad and the page.
- No customer name, logo, face or number that is not in `proof.md`.
- No other company's logo or product. No real person's likeness.

## Hand back

The files, the rendered image if there is one, the prompt if route B, and
the check results.

## Rules

- Do not invent a testimonial, a customer or a number for the image.
- Ad platforms have their own rules on text, claims and sensitive topics.
  Say that I should check them before launch.
- Next: `match-page`.
