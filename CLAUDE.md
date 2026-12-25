## Code Conventions
- Mobile-first CSS — base styles for small screens, media queries scale up
- Off-canvas nav for mobile (already implemented — do not replace with inline toggle)
- BEM-style class naming for components: .block__element--modifier
- No inline styles unless absolutely required for JS-driven dynamic values
- All animations use CSS transitions or the Web Animations API — no GSAP or similar
- JS: use const/let, no var; arrow functions preferred; DOM queries cached in variables
- Dark/light mode driven by a [data-theme] attribute on <html> — do not change this mechanism
- Images: use WebP where possible; always include width/height attributes to prevent CLS

## Default Method: Ponytail
Use the `ponytail` skill (level: full) for all web development tasks. If it is not installed, follow its core rules:
- Make the smallest change that fully solves the task; name anything skipped instead of building it
- Reuse what is in this codebase first, then native HTML/CSS/JS, before writing new code
- Never cut validation, error handling, security, accessibility, or anything asked for
- The other rules in this file still apply and win on conflict

## Active Audit Changes (Priority Order)
Work through these in sequence. Mark each done when complete.

1. [x] Fix broken hero counter JavaScript — counters show 0 on load; animation not firing
2. [x] Fix hero PR display — currently shows "3: 00", should show "3:54:23"
3. [x] Replace Unsplash stock photos on /projects/ with real screenshots of each project
4. [x] Replace mailto: contact link with embedded contact form (see spec below)
5. [x] Rewrite client descriptions to include outcomes, not just features
6. [x] Add Process section to index.html before Contact
7. [x] Remove BigQuery from skills list on /projects/ page
8. [x] Link GitHub buttons to specific repos (not profile) or remove if repos are private
9. [x] Compress running section — it should not exceed 20% of homepage scroll depth

## Contact Form Spec
Replace the mailto: link with an embedded HTML form. Required fields:
- Name (text)
- Email (email)
- Project Type (select: AI Workflow Audit / Automation Build / Data Dashboard / Other)
- Estimated Budget (select: $2,400 to $4,500 / $4,500 to $7,500 / $7,500+ / Care plan only ($1,200/year) / Not sure yet)
- Timeline (select: ASAP / 1–2 months / 3+ months / Just Exploring)
- Project Description (textarea, 500 char max)
- Submit button: "Send Message"
Form action: use Formspree or Netlify Forms — do not use PHP

## Brand Rules
- Primary email: info@calvindaniel.com (NOT calvin@calantdigital.com)
- Logo files: /images/primary-logo.png (light mode) and /images/dark-mode-logo.png
- Do not introduce new typefaces — match existing font stack
- Do not add third-party JS libraries without asking first

## Do Not Touch
- Off-canvas nav structure and hamburger animation
- Dark/light mode toggle mechanism
- Existing CSS custom property (variable) names
- The hero street-map animation (`#hero-town` SVG, `css/hero-town.css`, `js/hero-town.js`) — it replaced the old particle canvas; preserve it

## Testing Checklist Before Any Commit
- [ ] Test on mobile (375px viewport minimum)
- [ ] Test dark mode and light mode
- [ ] Validate all anchor links resolve correctly
- [ ] Check hero counters animate on load
- [ ] Confirm contact form submits without page reload
