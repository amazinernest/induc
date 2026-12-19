# Testing & performance report — December 2026

Tested locally with headless Chromium (Playwright) and Lighthouse 12. The test environment could not reach images.unsplash.com or Google Maps, so photographs were substituted with the local fallback images during testing; layout and behaviour are unaffected. All 26 Unsplash image URLs used on the site were separately confirmed to load (1080×720 crops) in a normal browser.

## Responsive layout
All 12 pages checked at 320, 375, 390, 430, 768, 1024, 1280, 1440, 1920 and 2560 px:
no horizontal overflow, no clipped headings, no JavaScript or console errors (other than the blocked external hosts above).

## Functional checks (all passed)
- Full-screen menu: opens/closes, focus moves to Close, Tab is trapped inside, Escape closes and returns focus, active page marked.
- Core values tabs: click and arrow-key navigation, synchronised image and text.
- Rolling counters, services sticky image, pinned horizontal process (desktop) / swipe (mobile), portfolio filters including `projects.html#water` deep links.
- Contact & quote forms: required/email/phone/length validation with accessible messages; honeypot and timing checks; with no key configured, nothing is sent and an email/phone fallback is shown; with a mocked successful Web3Forms response a success message appears; with a mocked failure an error appears and no success is claimed.
- `quote.html?service=<slug>` preselects the service.
- Internal links and asset references: none missing. No duplicate IDs.
- `prefers-reduced-motion` and JavaScript disabled: all content visible; page curtain removed or lifted by CSS.

## Lighthouse (local server, no HTTP compression/caching)
| Page | Mobile P / A / BP / SEO | Desktop P / A / BP / SEO |
|---|---|---|
| Home | 92–94 / 100 / 96 / 100 | 100 / 100 / 96 / 100 |
| About | 94 / 100 / 96 / 100 | 100 / 100 / 96 / 100 |
| Services | 94 / 100 / 96 / 100 | 100 / 100 / 96 / 100 |
| Water Treatment | 95 / 100 / 96 / 100 | 100 / 100 / 96 / 100 |
| Projects | 95 / 100 / 96 / 100 | 100 / 100 / 96 / 100 |
| Contact | 95 / 100 / 96 / 100 | 100 / 100 / 96 / 100 |
| Quote | 93 / 100 / 96 / 100 | 100 / 100 / 96 / 100 |

CLS is 0 on every page. Best Practices is 96 only because the blocked image host logged console errors in the test sandbox; expect 100 in production (the contact page's Google Maps embed may set third-party cookies). Re-measure on the live host after deployment, since real image downloads affect mobile LCP.

## Not verifiable here
- Email delivery (needs a Web3Forms key registered to info@induc.org).
- Map pin accuracy for 12 Albert Ogbodu Close, Alapere, Ketu.
- Statistics (500+, 40+, 12+) and partner authorisation wording, carried over from the previous site.
