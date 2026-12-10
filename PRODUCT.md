# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Primary: hiring managers and recruiters evaluating Cheon Jiyoung (천지영) as a product designer. They skim quickly, decide whether a case study is worth opening, and judge on problem, role and result. Korean is the primary language; English and Japanese AI-translated pages exist for international readers.

## Product Purpose

A personal portfolio and work log for a product designer. It exists to show, with real evidence, how the designer structures complex products and uses AI in design work, so that the reader can judge fit for a role. Success: a reader understands the designer's strengths from the home page and case-study summaries, and finds the proof inside each case study.

## Positioning

Open decision: still being refined. Current working line (`_data/i18n.yml` `pitch`): "정책이 복잡한 글로벌 커머스·운영 제품을 구조화하고, AI로 팀의 디자인 판단을 확장합니다." Treat it as the current copy, not a settled claim.

## Operating Context

- Jekyll site built by GitHub Pages from `main`; no plugins outside the Pages whitelist.
- Three top-level sections: `works` (case studies, `_work/` without `kind`), `lab` (AI side projects, `kind: lab`), `resume`.
- Case studies carry a three-line TL;DR (problem, role, result) and card descriptions focused on outcomes.
- Korean originals in `_work/`; AI translations in `_work_en/`, `_work_ja/` (noindex except resume). UI strings live in `_data/i18n.yml` for ko/en/ja.
- Some case studies are edited in Claude Docs drafts first, then applied to the markdown.

## Capabilities and Constraints

- Keep the existing Figma-blog grid tokens in `assets/css/portfolio.css` (`--shell` 1632px, `--col` 804px, `--unit` 390px, `--gutter` 24px, figure max 1218px wide / 80svh tall).
- All styles live in the single file `assets/css/portfolio.css`.
- Content extensions only through kramdown IAL and `_includes/*.html`.
- Tables are real HTML (`ds-table`), never screenshots; interactive demos are iframes from `assets/work/ds/`.
- Images are never shown larger than their source resolution.

## Brand Commitments

- Name shown as "CHEON JIYOUNG" / "Cheon Jiyoung", role "Product Designer".
- Voice: plain, specific Korean; avoid phrasing that reads as AI-written.

## Evidence on Hand

Real case studies in `_work/`: Makestar design system and UX writing, winners announcement, global address input, Third (삼분의일) design system and online showroom, Sleepcube app, internal review system, Robot Jiyoung, plus lab projects (Luckydraw Maker, 한 문장 칭찬, Emoji Studio, Digging Club, photobooth — hidden). Only numbers already stated and sourced in these case studies may be used; do not invent metrics, testimonials, clients or results.

## Product Principles

1. Evidence over claims: every outcome shown must trace back to a case study.
2. Respect the reader's time: problem, role and result are readable at a glance before the full story.
3. Show the thinking, not only the screens: decisions, trade-offs and failures are part of the proof.
4. Korean first; translations follow once the Korean is settled.
