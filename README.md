# AeroVale — Heating & Cooling | HVAC website concept
Original fictional HVAC website for Nice Digitals Templates, with a frosted-glass design. This repository contains only the HVAC website.

**Live website:** [Open AeroVale HVAC](https://sivaniceintractive123-dev.github.io/LawTQ/).

The GitHub Pages publishing source is `hvac-website` → `/docs`. All source and generated website files remain in this same branch.

## Run or customize
- Run `python build.py` to regenerate the 96 HTML pages into `docs/`.
- Serve the static `docs/` directory with your preferred web host. No framework or server dependency is required.
- Edit `site-config.json` for the company identity, colors, fonts, contact information, services, plans, stock image credits, team roles, project examples and articles.
- `docs/css/style.css`, `docs/css/theme.css`, `docs/css/fonts.css` and `docs/js/main.js` are shared across all pages.
- Khand headings and Inter body; locally optimized WebP images and responsive variants. Stock photo credits, the Unsplash License link and AI-generated hero and service-photo attribution are presented at image-credits.html.
- The service catalogue contains all 59 examples from the supplied master HVAC brief. Each service has its own distinct illustrative image and links to its own static detail page; `service-detail.html` is the reusable example.
- Includes nine sample projects, three plan examples, selectable team roles, 12 blog articles with page navigation, FAQs, service areas, a sample address map and validated contact form.
- No contact information is transmitted or stored by the form. Actual credentials, licenses, service locations, pricing, reviews, achievements, warranties and emergency availability require verification before a real launch. No stock image is an actual staff or completed company project. Indexing remains disabled until real content is approved.
- Preview responsiveness using the test HTML under `tests/`.

## Final QA
- 96 generated pages; all internal routes, image paths, anchors, and heading structure validated.
- All 96 pages checked in Chromium at the 12 requested widths (1152 checks).
- Service and project filters, FAQ single accordion, testimonial sidebar, carousel, blog pagination and local demo contact validation verified.
- Use the attached viewport audit under `tests/` for repeatable checks by copying it temporarily into the local served site directory.
