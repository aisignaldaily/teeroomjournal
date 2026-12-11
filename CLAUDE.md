# Tee Room Journal (teeroomjournal.com)

Affiliate review site: home golf simulators, launch monitors, simulator packages, room/garage setup, indoor and backyard putting greens, and simulator software. Owner: Raheel. All site email (hello@teeroomjournal.com), notifications and questions go to raheelsohail@gmail.com. Timezone America/Chicago. Sister sites: stillwaterandsteam.com, lawnandpoolrobots.com (do not cross-link heavily).

## How the site works
- Static site. Edit sources, run `python3 build.py`, commit BOTH sources and `public/`, push to `main`.
- Cloudflare Pages serves `public/` (no build command). Pushing to `main` deploys in ~1 minute.
- `src/pages/*.html`: page bodies with front matter (title, description). `{{guides:<hub>}}`, `{{guides:all}}`, `{{latest:N}}` insert guide cards.
- `src/guides/<slug>.md`: articles. Front matter: title, description, hub (launch-monitors|simulators|room-setup|software), type (Buying guide|Comparison|How-to|Deals|Review), date, updated (YYYY-MM-DD), minutes, optional `draft: true`.
- `static/`: style.css, favicon, robots.txt, `_redirects` (affiliate short links `/go/<name>`). `ga_id.txt` holds the Google Analytics ID.
- `social/<slug>.md`: social kit per guide (not published).
- Commit as "Tee Room Journal" <aisignaldaily.news@gmail.com>; push with `git -c push.negotiate=true push origin HEAD:main`.

## Content rules (non-negotiable)
- Author byline is Raheel (real person). Never invent personas, testimonials, reviews, or claim hands-on testing that did not happen. Say "researched from specs, prices and owner feedback" unless Raheel tried it.
- No accuracy claims beyond what the brand states and independent sources report; attribute every accuracy figure.
- Every price, spec, subscription fee and room requirement is checked against its source on the day of writing; link sources.
- Safety: note ceiling height, side clearance, ball bounce-back and projector/heat notes where relevant.
- Affiliate links only through `/go/<name>` redirects once a program approves us; otherwise link to the brand or retailer page without tracking.
- Disclosure near the top of every page (template handles it). Discount codes only if provided by the brand or network. Never offer cashback or rebates from our commission.
- Never bid on brand names in paid ads (most programs forbid it).

## SEO / AEO checklist for every guide
Searcher-wording title and H2s; answer-first sentence under the title and every H2; one ORIGINAL cross-brand table (8-12 products, each row sourced); "Good for / Skip it if"; true multi-year cost math (hardware + subscriptions); FAQ in searcher wording; 3-5 internal links; visible updated date; sources. About one guide per day; never pad or duplicate.

## Affiliate programs (apply at 8-10 guides)
Putting greens (added 2026-12-08, hub room-setup): indoor putting mats and backyard synthetic greens sold online; many installed greens are dealer-led (no commission), so favour online kits and retailers (Shop Indoor Golf, Rain or Shine Golf, Carl's Place, PlayBetter sell putting greens).
Retailers first: Shop Indoor Golf (CJ/Affiliatly), Indoor Golf Outlet, Rain or Shine Golf, Carl's Place, PlayBetter. Brands: SkyTrak (CJ), Rapsodo (Impact), Uneekor, Bushnell, OptiShot. Garmin via retailers (brand program pays little). Amazon only as backup.

## Pain gaps (added 2026-12-11)
Before choosing a topic, read research/pain-gaps.md. Prefer its topics and add its table columns where they apply. It is not published (build.py only copies static/ and generated pages).

## Topic value check (Raheel's standing rule, added 2026-12-11)
Before writing ANY guide, pick the topic with the most search value, not just the next one on a list:
1. Pull Google and Bing autocomplete for 3-5 seeds around the candidate topics (affiliate-keyword-research skill: open the suggest URLs in the browser, or WebFetch them).
2. Prefer topics that appear on BOTH engines, show buying intent ("best", "vs", "worth it", "for [use]", "under $X"), and that a small site can win (specific, long-tail) over broad head terms.
3. Check that the topic is not already covered on the site (no duplicates; refresh instead).
4. Use the exact searcher wording in the title, H2s and FAQ questions, and answer each in the first sentence (for AI answers: Google AI Overviews, Bing Copilot, ChatGPT).
5. Record the chosen phrasing and the runner-up topics at the end of research/pain-gaps.md or research/topic-log.md so later runs skip them or pick them up.
