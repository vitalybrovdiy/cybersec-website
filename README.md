# CYBERSEC — Portfolio & Security Learning Platform

Personal cybersecurity portfolio and learning platform of **Vitalii Brovdii**, a cybersecurity student at Lviv State University of Life Safety (Cybersecurity and Information Protection).

The site is a static, GitHub Pages–compatible project: no build step, no backend, no trackers, no secrets. Everything that can run locally runs in the browser.

- Live site: <https://vitalybrovdiy.github.io/cybersec-website/>
- Repository: <https://github.com/vitalybrovdiy/cybersec-website>
- Author: <https://github.com/vitalybrovdiy>

## Positioning

This is **not** a commercial security company. There are no invented services, prices, certificates, work experience, statistics or testimonials.

- Role: Cybersecurity Student | Aspiring SOC Analyst
- Focus: SOC fundamentals, network security, Wi-Fi security, incident response, threat intelligence
- Contact: GitHub only. No public email, phone number or postal address.

Missing project facts are explicitly marked **TODO** instead of being invented.

## Pages

| Page | File | Purpose |
| --- | --- | --- |
| Home | `index.html` | Hero, about preview, skills, 6 featured projects, Security Lab preview, latest articles, contact CTA |
| About Me | `about.html` | Education, technical interests, current learning, career goals |
| Skills | `skills.html` | Learning/practice skills with links to evidence |
| Projects | `projects.html` | Six projects in a consistent structure (Overview, Problem, Technologies, Implementation, Results, GitHub) |
| Security Lab | `tools.html` | Categorised browser tools with status, usage instructions and simulator labels |
| Learning | `learning.html` | Eight learning tracks plus CTF and quiz entry points |
| Blog | `blog.html` | 25 articles with search, category filters, reset and empty state |
| Resources | `resources.html` | Practical checklists, incident guide, risk template, links, privacy and terms |
| Contact | `contacts.html` | GitHub, prefilled GitHub-issue contact form, disclosure that there is no backend |
| Moved | `services.html` | Redirect notice to the projects page (no commercial services) |

Individual articles live in `blog-*.html`. Interactive tools have their own pages (`subnet-port-calculator.html`, `header-analyzer.html`, `jwt-decoder.html`, `hash-generator.html`, `cve-feed.html`, `cvss-calculator.html`, `scanner.html`, `security-quiz.html`, `ctf-challenges.html`).

## Security Lab tools

Working locally in the browser:

- **Subnet & Port Reference** — IPv4 subnet maths and a common-ports reference.
- **HTTP Header Analyzer / Security Headers Checker** — checks CSP, HSTS, X-Frame-Options, Referrer-Policy and server version leaks.
- **JWT / Base64 Decoder** — auto-detects JWTs, decodes header/payload and warns that signatures are not verified.
- **Hash Generator** — SHA-1/256/384/512 for text or files.
- **Password Checker** — local strength, entropy and approximate crack-time estimate.
- **CVSS Calculator** — CVSS v3.1 base score and vector string.
- **Security Quiz** and **CTF Challenges** — learning exercises.

Live with fallback:

- **CVE Search** — queries the public NVD API and clearly shows when it falls back to a local demo dataset.

Simulator (clearly labelled, not a real scanner):

- **URL scanner** (`scanner.html`).

Planned tools are shown as disabled cards with an explicit status and a TODO-style plan: IP Lookup, Whois Lookup, Subdomain Finder, Password Generator, CWE Reference.

## Languages

Ukrainian (default), English and German.

- The switcher writes `cybersec-language` to `localStorage`, so the choice persists across pages and reloads.
- Translatable content uses `data-uk` / `data-en` / `data-de` attributes; placeholders use `data-*-placeholder`, labels use `data-*-aria-label`.
- When adding content, keep the translated element a leaf node: `applyLanguage()` replaces `textContent`.

## SEO, accessibility and performance

- Unique `<title>` and meta description per page, canonical URLs, Open Graph and Twitter cards.
- `sitemap.xml` and `robots.txt`; favicon at `assets/favicon.svg`; social preview at `assets/og-cover.png`.
- Semantic HTML5 landmarks (header/nav/main/footer), skip link, one `h1` per page, `aria-current`, `aria-pressed`, visible focus states.
- Blog images use `loading="lazy"`, `decoding="async"` and CSS aspect ratio to limit layout shift.
- `prefers-reduced-motion` disables the background animation and transitions.
- No external JavaScript libraries; fonts are the only third-party request (Google Fonts).

## Project structure

```
.
├── index.html, about.html, skills.html, projects.html
├── tools.html, learning.html, blog.html, resources.html, contacts.html
├── blog-*.html                 # 25 articles
├── subnet-port-calculator.html, header-analyzer.html, jwt-decoder.html
├── hash-generator.html, cve-feed.html, cvss-calculator.html
├── scanner.html, security-quiz.html, ctf-challenges.html
├── services.html               # moved-page notice
├── style.css                   # design tokens + components + responsive layer
├── script.js                   # language, navigation, tools, search, forms
├── assets/                     # favicon, Open Graph cover, blog illustrations
├── sitemap.xml
└── robots.txt
```

## Run locally

Any static server works. From the repository root:

```bash
python -m http.server 8000
```

Open <http://localhost:8000/>. Opening `index.html` directly with `file://` mostly works, but a local server is recommended so relative assets and fetch calls behave like production.

## Link and structure check

`scripts/validate.py` is a dependency-free checker for pages, internal links, metadata and encoding:

```bash
python scripts/validate.py
```

It reports missing files, broken internal links, duplicate IDs, missing meta/canonical/favicon, mojibake and unclosed tags. Exit code is non-zero when errors are found, so it can run in CI.

## Deploy to GitHub Pages

1. Commit the changes to the `main` branch.
2. Push to GitHub.
3. In the repository: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `(root)`**.
4. Wait for the deployment and open <https://vitalybrovdiy.github.io/cybersec-website/>.

The site needs no build step. Keep `index.html` at the repository root and use relative links.

## Testing

Checked during the redesign:

- All 44 HTML pages parse; no duplicate IDs, no broken internal links, no mojibake.
- Language switching UA/EN/DE on every main page, persistence across navigation and reload.
- Mobile navigation opens, closes on Escape and outside click, updates `aria-expanded`.
- Blog search, category filter, reset and empty state hide cards correctly.
- Contact form validates input, then opens a prefilled GitHub issue; it never claims automatic delivery.
- Tools: subnet calculator, header analyzer, JWT/Base64 decoder, hash generator, password checker, CVSS calculator, CVE feed (live + fallback), quiz.
- Layouts at 375, 768, 1024 and 1440 px with no horizontal overflow and no console errors.

## Remaining work

- Fill the **TODO** fields on the projects page when real repositories, results and measurements exist.
- Publish repositories for ARP Sentinel and the other projects, then replace the "not published" notices with real links.
- Implement the planned tools (IP Lookup, Whois, Subdomain Finder, Password Generator, CWE Reference).
- Add a real email or LinkedIn only when an actual account exists; until then GitHub is the single public channel.
- Article body copy is templated in places; rewriting it with concrete, case-specific detail would improve usefulness and SEO.

## License and use

Educational project. Do not use the tools against systems you do not own or have permission to test. Simulators are demonstrations, not security assessments.
