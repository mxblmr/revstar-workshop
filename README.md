# RevStar workshop

The "Portable GTM context layer" workshop page, live at https://presentation.meohealth.com/revstar-workshop.

The page is one self-contained file: `dist/revstar-workshop/index.html`.

Publish a change, from a laptop signed in to Cloudflare (`npx wrangler login`):

    npx wrangler deploy

This repo is public, so it holds no secrets: no API keys, no tokens, no
`.env` files, and no GitHub Actions secrets. Deploys run by hand, never
from CI.
