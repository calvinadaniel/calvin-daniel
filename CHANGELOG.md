# Changelog

Updates to [calvindaniel.com](https://calvindaniel.com), newest first.

## [2026-12-24] — Service area: Delaware and Greater Philadelphia

The site now says where I primarily work, in the words people and AI tools search with.

### Search and AI answers

- Homepage, about, contact, and booking pages name Delaware and Greater Philadelphia.
- New FAQ: "What areas do you serve?"
- Structured data lists Delaware, Greater Philadelphia, and Philadelphia ahead of the United States.
- Clearer page titles for the homepage, about, contact, and work pages.
- llms.txt, llms-full.txt, and pricing.md include the service area.
- The site says I'm based in Delaware, and case studies name the client's location for Bachata Bakery, Gurvis Miner, Kool Energy, and MLJ Signature.
- Client count on the homepage corrected to 6.

## [2026-12-24] — New pricing

Every price on the site now matches the new rates, and each package says what moves the price.

**Live:** https://calvindaniel.com/#packages

### Pricing

- Site That Books from $2,400, Site + Automation from $4,500, Site & Booking Care $1,200/year.
- Reporting Automation is quoted after a scoped audit; most projects start around $2,500.
- Package cards, process step 2, and the cost FAQ explain that you get a fixed quote before work starts.
- Contact form budget ranges start at $2,400 and include a care-plan-only option.
- Structured data, pricing.md, and the agent summaries carry the same numbers, now including the care plan.

## [2026-12-14] — Kool Energy on the work page

The live Kool Energy Technology site is now a client study, in the slot visitors see after Bachata Bakery.

**Live:** https://calvindaniel.com/work/

### Work

- Added Kool Energy Technology: custom-coded commercial and residential HVAC site, with licensing up front and a service request that reaches the company.
- Moved MLJ Signature Contracting to the last client slot.
- Updated the work-page date and the agent summary of client work.

## [2026-11-12] — About story rewrite

Tell visitors who Calvin is — Bronx roots, creative-to-code path, marathon grit — so they trust they'll get hard work if they reach out.

**Live:** https://calvindaniel.com/about/

### About

- Replaced credential-first bio with a personal story: Bronx upbringing, art and learning, path through graphics/3D/effects/frontend into AI.
- Tied the don't-quit mindset to running (7 marathons in 4 years, 3 in 2026) and client work.
- Removed day-job framing so the page reads as the business, not a side project.
- Updated page subhead, meta/OG/Twitter descriptions, and Person schema to match.

### Also in this push

- Titan-ready HTML email signature with hosted icons (prior unpushed commit).

## 2026-10-21

### Booking (approve-before-confirm)

- Guests request a time on `/book/`; they see **Request received**, not an instant confirm.
- Worker creates a **tentative** Google Calendar hold (slot blocked for 48 hours).
- Host is emailed via Formspree with **Approve** / **Decline** links, plus a private review queue at `/book/review/`.
- **Approve** confirms the event and sends the guest a calendar invite.
- **Decline** or **48h expiry** releases the hold and emails the guest that the time could not be confirmed.
- Availability window extended from 14 to **30 days** (still Tue–Thu business hours).
- Worker live at `https://booking-api.calvindaniel.workers.dev` (KV holds, hourly expiry cron, Gmail send for decline/expiry).

### Booking foundation (earlier in this push)

- Custom `/book/` flow with Cloudflare Worker + Google Calendar freeBusy / events (replaced mailto-only scheduling).
- Documented local Worker secrets via `.dev.vars.example`.

### Site & content

- FAQ accordion with constrained desktop width.
- Bachata Bakery work-page screenshot updated.
- **Contact** added to main navigation across pages.
- AI SEO discovery: robots/sitemap/llms files, schema, contact & privacy pages, Search Console–ready homepage structure.

### Deploy note

- Hostinger is serving commit `4941e5f` (booking approval UI).
- This changelog entry covers commits from `805c96f` through `4941e5f` relative to `origin/master` at push time.
