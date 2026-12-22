# Notes for agents working on this repo

Prince's personal portfolio site. Read `README.md` first for how deploys and the Substack sync work.

## The owner
- Prince Diop, product manager (not an engineer). Keep explanations plain and short; lead with the answer.
- Prince reviews copy closely. Change wording only where asked, and say exactly what changed.
- Never put a work email (`@kaiko.com`) in commits or the site. Commits use the personal GitHub no-reply address set in this repo's git config.

## Structure
- `site/index.html` is the entire site: HTML, CSS and one script block, no dependencies except Google Fonts and the Umami analytics tag. Give any new outbound link a `data-umami-event` name (see README, Analytics).
- `scripts/sync_substack.py` rewrites only the `post-data` JSON block from the Substack RSS feed. Keep that block valid JSON, newest post first, dates `YYYY-MM-DD`.
- `.github/workflows/deploy.yml` deploys `site/` to GitHub Pages on push to `main`, and weekly after the sync.

## Design rules (keep them)
- Editorial and sharp: near-white `#fbfbf9` / ink `#0d0d0c`, one accent `#ff3b1f`, dark theme via `light-dark()`.
- Type: Instrument Serif for headings, Inter Tight for body, JetBrains Mono only for small readouts (dates, coordinates, clock).
- The tech feel comes from motion, not decoration: the cursor-reactive dot field, headings that decode, the spinnable dotted globe, the hover preview in Work, the domain marquee, the contact headline swap.
- Every motion must have a still fallback under `prefers-reduced-motion`, and hover-only effects need a tap equivalent on touch screens.
- Check at 375px wide and on desktop before pushing: no sideways scroll.

## Content map
- Work entries: `const jobs`. Kaiko uses `intro` plus `axes` (three focus areas); the other roles use a short `intro` paragraph only.
- Globe: `const cities` (Dakar, Paris, London, Zurich, New York). Land dots are precomputed from Natural Earth 110m (`const LAND`); don't edit by hand.
- Domains: `const domains`. Explain what each domain is and tie it to experience without naming a company.

## History
- Designed in Claude as an artifact (editorial version) before this repo existed. An earlier retro-futurist version was set aside.
