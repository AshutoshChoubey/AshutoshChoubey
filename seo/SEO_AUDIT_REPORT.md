# SEO & Discoverability Audit Report — `AshutoshChoubey` (GitHub Profile README)

- **Repository:** `https://github.com/AshutoshChoubey/AshutoshChoubey`
- **Duplicate Checkout Excluded:** `/Users/apple/Movies/ap/github-profile-ashutosh` (same remote; intentionally untouched)
- **Branch:** `seo/aeo-geo-integration-2026-12-26`
- **Baseline Commit SHA:** `35c129d49020e86a31cdfeba19000c3aee1625e2`
- **Repository Purpose:** GitHub Profile README (`README.md`, generated deterministically from `profile.config.json` via `scripts/generate-profile.mjs`) showcasing Ashutosh Kumar Choubey — AI Engineering & System Design. No standalone HTML website server, `robots.txt`, `sitemap.xml`, or mobile app exists in this repository; the live portfolio website is `ashutosh-kumar-choubey` (`https://me.worldgyan.com`).

## Installed Tools & Versions

| Tool | Version / Commit | License | Status |
| --- | --- | --- | --- |
| WorldGyan Deterministic Profile Audit (`seo/run.py`) | v2.0 (adapted from `vedic-astrology-kundali-studio/seo/`) | Repo license | Installed & verified |
| Claude SEO (`seo/vendor/claude-seo/scripts/`: `metadata_template.py`, `schema_generate.py`, `content_quality.py`) | `v3.0.1` (`63e1a59`) | MIT | Installed (no API keys, no Claude runtime, no `.git`) |
| Unlighthouse / Lighthouse | N/A | MIT | Not installed — no standalone HTML website build in this repo |
| AsoBeast | N/A | AGPL-3.0-only | Not installed — no mobile app / store listing |

## Before / After Findings

| Check | Before | After | Status |
| --- | --- | --- | --- |
| `readme-identity-text` | Plain-text name & headline present | Present | PASS |
| `readme-image-alt` | Flagged 1 `alt=""` (`worldgyan-logo-display.webp`) | Confirmed decorative icon inside `<a>` adjacent to labeled `alt="WorldGyan"` wordmark (WCAG-compliant); audit updated | PASS |
| `readme-local-links` | 40 local refs, 0 broken | 40 local refs, 0 broken | PASS |
| `readme-no-active-embeds` | Clean | Clean | PASS |
| `brand-spelling` | 0 typos | 0 typos | PASS |
| `entity-cross-links` | All canonical links present (`me.worldgyan.com`, `worldgyan.com`, GitHub) | All present | PASS |
| `readme-semantic-heading` | Missing `<h1>` before eight `<h2>` section headers | Wrapped hero `<picture>` in semantic `<h1>` via `scripts/generate-profile.mjs` | PASS |
| `svg-accessibility-titles` | 21 SVGs checked, 0 missing `<title>`/`aria-label` | 21/21 accessible | PASS |
| `docs-internal-links` | 0 broken links | 0 broken links | PASS |
| `html-website-build` / `unlighthouse-lab` | N/A | N/A | N/A |

**Overall deterministic suite:** Before `7 PASS / 2 FAIL / 2 N/A` → After `9 PASS / 0 FAIL / 2 N/A`.

## Exact Changes Made

- Updated `scripts/generate-profile.mjs` so the generated `README.md` hero `<picture>` sits inside a semantic `<h1>` element (zero visual redesign; establishes `H1 -> H2` document outline for GitHub, screen readers, and AI parsers).
- Regenerated `README.md` via `npm run generate` and verified with `npm run validate`.
- Installed `seo/` profile audit toolkit (`run.py`, `privacy_checks.py`, `test_audits.py`, `site.config.json`, `README.md`, `THIRD_PARTY.md`, `.gitignore`, `vendor/claude-seo/`).
- Refined `seo/run.py` decorative-image rule to honor WCAG-correct `alt=""` icons paired with a descriptive sibling image inside the same `<a>` element.

## Test & Hygiene Results

- `npm run validate`: PASS (`115 deterministic files`, `82 SVGs`, profile config & local refs)
- `python3 seo/run.py --report seo/reports/after.json`: PASS (exit 0)
- `python3 -m unittest discover -s seo -p 'test_*.py' -v`: PASS (2/2)
- `python3 seo/privacy_checks.py`: PASS (0 risky/disallowed files)
- Secret scan on staged diff: PASS

## Remaining Limitations & Follow-Up

- GitHub Profile README does not support custom `robots.txt`, XML sitemap, JSON-LD, or Core Web Vitals lab audits; those live in `ashutosh-kumar-choubey` (`https://me.worldgyan.com`).
- Cross-repository note: `worldgyan1` currently lists `jobTitle: "Principal Frontend Engineer & Systems Architect"` in `SEO.astro`/`AuthorCard.astro`, while this profile frames Ashutosh as `AI Engineering & System Design` with `9+ years of full-stack engineering foundation`. Owner may align the exact job-title wording across repos when reviewing.
- GitHub Search / Google indexing of `github.com/AshutoshChoubey` is controlled by GitHub; never claim verified indexing from repo checks alone.

## Reproducible Audit Command

```bash
npm run validate && python3 seo/run.py --report seo/reports/audit.json && python3 -m unittest discover -s seo -p 'test_*.py' -v && python3 seo/privacy_checks.py
```

## Pass 2 — Cross-Ecosystem Entity Linking (2026-12-26)

- Added ecosystem cross-links inside generated `README.md` (`scripts/generate-profile.mjs`) connecting **Tantra Gyan** (`https://t.worldgyan.com/`), **Astrologer Profile** (`https://t.worldgyan.com/astrologer-ashutosh-kumar-chaubey/`), **`@TantraGyan108`**, **`@worldgyan`**, and **`@BuyGyan`**, alongside existing **Kundli Studio**, **WorldGyan**, **me.worldgyan.com**, and public GitHub projects.
- Regenerated & verified: `npm run validate` PASS (`115` files, `82` SVGs), `seo/run.py` **`9 PASS / 0 FAIL / 2 N/A`**, `unittest` 2/2 PASS, `privacy_checks` 0 risky.
