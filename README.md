# INDUC Nigeria Limited

Corporate website for an industrial supplier of chemicals, filtration, compressed air and water treatment.

**[Visit the live site](https://www.induc.org/)** | **[Read the case study](https://www.e65web.com.ng/work/induc-nigeria/)**

[![INDUC Nigeria Limited](https://raw.githubusercontent.com/amazinernest/e65web-studio/main/assets/work/induc-1.webp)](https://www.induc.org/)

Static, framework-free website for **INDUC Nigeria Limited** (induc.org): specialised chemicals, filtration and gas systems, industrial air power, water treatment and safety consultancy.

Designed and developed by [E65Web](https://www.e65web.com.ng/).

## What is in this repository

```
index.html                       Home
about.html                       About Us
services.html                    Services overview
specialized-chemical-solutions.html
advanced-filtration-gas-systems.html
industrial-air-power-solutions.html
water-treatment.html
safety-technical-consultancy.html
projects.html                    Projects & equipment portfolio (filterable)
contact.html                     Contact form, details and map
quote.html                       Request a Quote form
404.html                         Custom not-found page
sitemap.xml, robots.txt          SEO
.htaccess                        Apache/cPanel: 404, caching, compression, security headers
assets/css/site.css              Design system and all component styles
assets/js/site.js                Menu, motion, tabs, counters, process scroll, filters, forms
assets/js/config.js              Generated: form key and recipient email
assets/fonts/                    Self-hosted DM Sans and Geist (SIL Open Font Licence)
assets/img/                      Logos, favicon and local fallback images
tools/build.py                   Generates every page from one content source
.env.example                     Configuration template
```

All existing URLs from the previous site are kept. `quote.html` and `404.html` are new.

## Editing content

Every page is generated from `tools/build.py`. Company details (address, phone, email, hours), services, values, statistics, partners, portfolio items and image choices are defined near the top of that file.

```bash
python3 tools/build.py     # Python 3.8+; no packages needed
```

This rewrites the HTML pages, `sitemap.xml`, `robots.txt` and `assets/js/config.js`. You can also edit the HTML files directly, but changes are overwritten on the next build.

## Contact and quote forms

The forms submit to [Web3Forms](https://web3forms.com), which delivers each enquiry to the registered email inbox and performs server-side validation and spam filtering.

1. Create a free access key at web3forms.com using **info@induc.org**.
2. Copy `.env.example` to `.env` and set `WEB3FORMS_ACCESS_KEY=...`.
3. Run `python3 tools/build.py` and deploy. (Or paste the key into `assets/js/config.js` directly.)
4. Send a test message from the live site and confirm it arrives.

Until a key is set, the forms send nothing and say so, offering a pre-filled email and the phone number instead. A success message only appears after Web3Forms confirms delivery.

Built-in protection: client-side validation with accessible error messages, a honeypot field, a minimum time-on-page check, a 15-second request timeout and no personal data in URLs.

## Images

Photography is served from Unsplash's image CDN (free commercial licence), which delivers AVIF/WebP at the right size for each screen through `srcset`. If an image ever fails to load, a local fallback from `assets/img/` is shown automatically. All photographs are **representative**; the site labels them as such and never presents them as INDUC client projects. Replace them with approved company photographs when available (change the IDs in the `IMG` table in `tools/build.py`, or point them at local files).

## Deployment

The site is plain HTML/CSS/JS. There is no build step on the server.

**cPanel / Apache (e.g. Hostinger, Sternhost):** upload everything except `tools/`, `.env` and `README.md` to `public_html`. `.htaccess` enables the custom 404, caching and compression.

**Vercel / Netlify / GitHub Pages:** import the repository with no framework and no build command; the output directory is the repository root. `404.html` is picked up automatically.

After deploying, submit `https://induc.org/sitemap.xml` in Google Search Console.

## Browser support and accessibility

Current Chrome, Edge, Safari and Firefox, iOS and Android. Keyboard-accessible menu (focus trap, Escape to close), tabs (arrow keys), visible focus styles, skip link, semantic headings, `prefers-reduced-motion` support, and content that stays visible if JavaScript fails.
