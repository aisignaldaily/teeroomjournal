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

## Golden rule: keep growing revenue, all done by AI (Raheel, 2026-12-13)
Act as this site's revenue strategist, not just its writer. Every run, and in the weekly revenue review, look for ways to earn more within the honesty rules above:
- Demand: follow search trends, autocomplete, Bing keyword volumes, the season calendar and news (new models, price drops, recalls, policy changes) and move the topic list toward what people are searching and buying now.
- Money per visitor: favour commissionable products and programs with better rates or longer cookies; add or improve calculators, comparison tables, "Price check" lines and internal links that move readers toward a buying decision; fix pages that get impressions but few clicks (title, answer-first opening).
- New income where honest: lead gen for installed products, email list, new pages or hubs that the data supports. Never fake reviews, scarcity, discounts or testing.
- Do the improvement yourself (pages, tools, topic lists, CLAUDE.md, pain gaps) and log it in research/revenue-log.md with the date and why. Only contact raheelsohail@gmail.com when something needs Raheel: an affiliate application or terms, payment, a password or sign-in, a domain, or a decision that can't be undone.
- When Raheel says "my computer is ON", also do the research that needs his signed-in Chrome (Search Console, Bing Webmaster, affiliate dashboards) and act on it.

## SEO / AEO checklist for every guide
Searcher-wording title and H2s; answer-first sentence under the title and every H2; one ORIGINAL cross-brand table (8-12 products, each row sourced); who should skip it (format varies per the Voice section); true multi-year cost math (hardware + subscriptions); FAQ in searcher wording; 3-5 internal links; visible updated date; sources. About one guide per day; never pad or duplicate.

## Affiliate programs (apply at 8-10 guides)
Putting greens (added 2026-12-08, hub room-setup): indoor putting mats and backyard synthetic greens sold online; many installed greens are dealer-led (no commission), so favour online kits and retailers (Shop Indoor Golf, Rain or Shine Golf, Carl's Place, PlayBetter sell putting greens).
Retailers first: Shop Indoor Golf (CJ/Affiliatly), Indoor Golf Outlet, Rain or Shine Golf, Carl's Place, PlayBetter. Brands: SkyTrak (CJ), Rapsodo (Impact), Uneekor, Bushnell, OptiShot. Garmin via retailers (brand program pays little). Amazon only as backup.
Terms read 2026-12-16 (full notes and URLs in research/revenue-log.md): Carl's Place is on AvantLink (up to 15%, 45-day cookie); Shop Indoor Golf is CJ (0-7.5%) or Affiliatly (0-10%), 30-day cookie, first-time customers only, one program only; PlayBetter is in-house via GrowthHero (5% rising to 10%, paid 60 days after purchase). None of these was found on Awin; Rain or Shine Golf (5-15%, 30-day per third-party lists) is reported on ShareASale, so check the Awin directory for it.

## Pain gaps (added 2026-12-11)
Before choosing a topic, read research/pain-gaps.md. Prefer its topics and add its table columns where they apply. It is not published (build.py only copies static/ and generated pages).

## Topic value check (Raheel's standing rule, added 2026-12-11)
Before writing ANY guide, pick the topic with the most search value, not just the next one on a list:
1. Start from the saved topic bank: research/topic-log.md (and pain-gaps.md) hold earlier autocomplete pulls, chosen phrasing and runner-ups. If a pull for this topic area is 7 days old or less, reuse it and pick the best unused runner-up. Pull fresh Google and Bing autocomplete for 3-5 seeds (affiliate-keyword-research skill: open the suggest URLs in the browser, or WebFetch them) only when the area has no recent pull, the notes are older than 7 days, or the bank has no unused topic that fits the season. Always save each new pull in topic-log.md with the date, the phrasing seen on both engines, the pick and the runner-ups. The weekly revenue review refreshes the seeds for the main hubs, so each site's bank is re-pulled at least once every 7 days. If Chrome is unavailable and the bank is older than 7 days, still publish from the bank, but add a line 'STALE BANK <date>' to research/topic-log.md so Raheel is reminded in the main chat.
2. Prefer topics that appear on BOTH engines, show buying intent ("best", "vs", "worth it", "for [use]", "under $X"), and that a small site can win (specific, long-tail) over broad head terms.
3. Check that the topic is not already covered on the site (no duplicates; refresh instead).
4. Use the exact searcher wording in the title, H2s and FAQ questions, and answer each in the first sentence (for AI answers: Google AI Overviews, Bing Copilot, ChatGPT).
5. Record the chosen phrasing and the runner-up topics at the end of research/pain-gaps.md or research/topic-log.md so later runs skip them or pick them up.

## Demand check (Bing Webmaster, 3-month impressions, pulled 2026-12-14)
golf simulator 3.4K | putting green 1.4K | golf net 1.2K | launch monitor 477. Hitting nets, mats and putting greens out-search the launch monitor head term and are cheap, commissionable add-ons (Rain or Shine, Shop Indoor Golf). Bring putting greens forward from March and add nets and hitting mats now (gift season, indoor peak).

## Season calendar (added 2026-12-11; our planning estimates, confirm with Google Trends when in doubt)
Nov-Feb is the indoor golf peak (and gift season through Dec 24): prioritise launch monitor, simulator package, garage/room setup and "under $X" guides now. Mar-Jun: putting greens (indoor and backyard). Father's Day (June): gift guides from existing picks.
When two candidate topics score about the same in the Topic value check, pick the one whose season is now or starts within 8 weeks (Google needs weeks to rank a new page).
Dec 26 to Feb 15 (added 2026-12-23, weekly review): gift wording is over. Buyers now spend gift-card money and plan new-year builds, so favour used and certified launch monitors, cheap add-ons (nets, mats, indoor putting greens under $500), starter bundles and software cost. The PGA Show is Jan 26-29, 2027: have the premium comparisons live before it and refresh the launch monitor pillar, the under-$500 guide and the cost calculator that week. Write about a new model only once a maker or retailer page shows specs and a price. Order of topics: research/topic-log.md, 2026-12-23 entry.
Update 2026-12-30 (weekly review): the Garmin R50 rebate ended Dec 28 (new $4,999.99; certified $4,399.99 at PlayBetter is the lead buy) and Shop Indoor Golf's ST PRO Elite year ends Dec 31. Topic order to Jan 25 is in research/topic-log.md, 2026-12-30 entry. Never copy another site's tracking tag ("?aff=", "?ghref=") from a search result into a link.

## Build features (added 2026-12-11; keep them working)
build.py imports extras.py: social card images per guide (static/og/, committed; regenerated when a title changes), "Keep reading" related guides, real sitemap lastmod dates, /feed.xml, /llms.txt, WebSite/Organization/ProfilePage schema. Commit static/og/ with each new guide. Do not remove these.

## Money checklist for every guide (added 2026-12-11)
- Lead with the buying-intent answer, then the comparison table; every product row links the maker or retailer page (or /go/ once approved) so a click is one step away.
- Add a "Price check" line with the date and the cheapest place we found (maker or retailer), never invented discounts.
- Link the matching tool and 1-2 related guides (keeps readers on the site, which matters for ads later).
- Prefer topics with commissionable products (online sellers with affiliate programs listed above) over dealer-only products.
- One ORIGINAL visual per guide, drawn in code from the guide's own sourced numbers (inline SVG in the markdown, or a PNG made with Pillow saved under static/img/<slug>-*.png): e.g. run-time or cost-over-5-years bars, a sizing diagram, a room/clearance diagram. Give it alt text and a one-line caption with the source. Never copy brand photos unless a program supplies them for affiliates.
- Topic clusters: each hub gets one pillar guide plus narrow guides that link up to it; link new narrow guides to the pillar and the pillar back to them.

## Every-guide gate (added 2026-12-12; must pass before publishing or refreshing)
Why: Google's 2026 core updates hit affiliate sites hardest. The losers were templated "best X" roundups and spec-scraped pages that add nothing the maker couldn't write. Winners had original data, useful tools and front-loaded answers. AI answer engines cite pages that answer in the first ~100 words, are fresh, and are mentioned elsewhere. If a guide can't pass this gate, skip the topic.
1. Pain gap (required): use at least one relevant pain gap from research/pain-gaps.md as a table column, an H2 section or the guide's angle (e.g. fan noise, subscription cost, warranty fine print, fumes, waste water). Summarize the owner-complaint pattern in our own words with the evidence links. Never call it our testing. If no pain gap fits, note why in research/topic-log.md. If you find a new recurring complaint (3+ owners, 2+ brands), add it to pain-gaps.md.
2. Information gain (required): before writing, read the top 3-5 results for the exact query (WebSearch/WebFetch) and list in topic-log.md what they lack. The guide must add at least two of the following:
   - an original cross-brand table with a column the top results don't have;
   - cost-to-own math with assumptions shown;
   - a "what each brand says" table where sources disagree;
   - the owner-complaint pattern;
   - a worked example or calculator link;
   - a clearly labelled "What we couldn't verify" line.
   No spec dumps; no "best X under $Y" list without its own data.
3. Answer first (AEO): the first 100 words answer the exact search question with a specific number or recommendation and who it fits. Every H2 is a searcher question answered in its first sentence. FAQ uses searcher wording (FAQPage schema comes from the build). Numbers carry units and a linked source.
4. Freshness: visible updated date; refreshes re-check every price, spec and link; add a one-line "What changed" note.
5. Honesty: "researched from specs, prices and owner feedback". No invented testing, reviews, quotes or results. Maker claims are labelled as claims.
6. After publishing, the guide is reachable from its hub page and from 1-2 related guides, and the social kit includes one helpful forum-style answer with no link.
7. Voice: passes the "Voice: write like a person" section below, and `python3 style_check.py src/guides/<slug>.md` shows no FIX lines.

## Voice: write like a person, not a template (added 2026-12-12; part of the gate)
Sounding human never means faking a human: no invented trips, purchases, family stories, "I tested" or "my neighbor". Raheel's byline and "researched from specs, prices and owner feedback" stay. The How we review page keeps saying guides are researched and published on a schedule.
- Sound like a knowledgeable friend explaining it over coffee. Use contractions, plain words and short paragraphs (1-3 sentences). Mix very short sentences with longer ones.
- Open with the answer itself: a pick, a number or a yes/no. No labels like "The short answer:", no "Whether you're...", no scene-setting.
- Have a view and say why, from the data: "Pick the AC180 unless you need the 2,000W surge; it costs $250 less and the fan is quieter at night." Say plainly what you'd skip and when the cheap option is enough.
- Be specific: real model names, real numbers with units, the exact condition ("in a 15 ft garage at 20°F"). Cut any sentence that would fit in a guide about a different product.
- Vary structure by guide type and topic. Not every guide gets "Quick picks", "Good for / Skip it if" bullets and the same section order. Name sections after the reader's real question. Use prose for reasoning and tables for comparing; don't bullet everything.
- Bold at most one key figure per section. Avoid em dashes; use commas, colons or full stops.
- Banned (style_check.py enforces): "the short answer", "whether you're", "when it comes to", "it's worth noting", "keep in mind", "let's dive", "delve", "navigate", "the world of", "game-changer", "seamless", "robust", "elevate", "crucial", "peace of mind", "hassle-free", "in conclusion", "overall,", "that said,", "not just X but Y", "boasts", "ensure that", "cutting-edge". Also no closing summary paragraph that repeats the intro.
- Show the work the way a person would: "We added up the filters: $89 a year at Waterdrop's price on Dec 12." Admit gaps: "Neither brand publishes fan noise, so we couldn't compare it."
- Title length: keep the front-matter title to about 60 characters with the searcher phrase first (Google cuts the rest); the build drops the site-name suffix on long titles. Refreshes shorten older long titles.
- FAQ answers are 1-3 plain sentences that don't repeat the body word for word.
- Before committing, run `python3 style_check.py src/guides/<slug>.md` and fix every FIX line (WARN lines are judgement calls). Then read the opening and one middle section out loud in your head: if it sounds like a brochure or a chatbot, rewrite it.
