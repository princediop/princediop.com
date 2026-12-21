# princediop.com

Personal site of Prince Diop: product manager building the infrastructure behind tokenized assets and on-chain capital markets.

Live at **https://princediop.com**.

## How it works

- The whole site is one file: `site/index.html`. No build step, no framework.
- Every push to `main` deploys the site to GitHub Pages within a minute or two (see `.github/workflows/deploy.yml`).
- Every Monday at 13:00 UTC the same workflow pulls new posts from https://princediop.substack.com into the Writing section, commits the change if there is one, and redeploys. You can also run it by hand: **Actions → Deploy site → Run workflow**.

## Making a change

1. Edit `site/index.html`. To preview it, open the file in a browser.
2. Commit and push to `main`. The site updates on its own.

Where the content lives inside `site/index.html`:

| What | Where |
| --- | --- |
| Hero text, background story, why fintech, ventures, education, contact | Plain HTML in the page body |
| Work entries (Kaiko, SIX, Microsoft, Cauri Money, MTM) | `const jobs = [...]` in the script at the bottom |
| Globe cities and their notes | `const cities = [...]` |
| Domains and their explanations | `const domains = [...]` |
| Writing posts | The JSON block `<script type="application/json" id="post-data">`. Updated weekly from Substack; add `"tags"` to a post by hand and they are kept. |

## Brand assets

LinkedIn banners in the site's style live in [`assets/linkedin-banners/`](assets/linkedin-banners/), with download links. They are not part of the website.

## Good to know

- **Accounts:** this repo belongs to a personal GitHub account. On a machine that is also signed in to a work account, switch first with `gh auth switch`, and switch back after.
- **Commit email:** commits use the personal account's GitHub no-reply address, set in this repo's git config.
- **Paused schedule:** GitHub pauses scheduled workflows in a repo with no activity for 60 days and sends an email. Re-enable it under Actions with one click, or push any change.
- **Domain:** `princediop.com` points at GitHub Pages through DNS records at the registrar. The custom domain is set in **Settings → Pages**.
