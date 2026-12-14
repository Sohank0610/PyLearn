---
name: pylearn-memphis-design
description: "Apply PyLearn's Memphis / postmodern UI style (cream ground, thick black outlines, hard offset shadows, flat teal/coral/mustard/violet/sky palette, Bricolage Grotesque + DM Sans, animated CSS-only geometric confetti, marker-highlight headline words) to any PyLearn screen or to the Next.js build. Use for 'PyLearn design', 'Memphis style', 'restyle PyLearn', 'make it look like the design canvas'."
---

# PyLearn Memphis design system

Reference designs (12 screens): `design/project/*.dc.html` in the PyLearn project, also published as the "PyLearn Memphis UI design" canvas on claude.ai.
Screens: Main (landing), Login, Learn (syllabus), Dashboard, Topic (5 tabs), Playground, Bank (interview bank), Veda (tutor chat), Interview (setup + live), Report (report card), Teacher (+ admin usage), Profile.

## Tokens (these replace the indigo tokens in prompt 1 when this look is chosen)
| Token | Value | Use |
|---|---|---|
| ground | `#f5efe2` cream | page background |
| ink | `#17140d` | text, every outline, every shadow |
| muted | `#4a4438` | body copy on cream or white |
| teal | `#12b3a4` | success, passed, nav CTA, "runs in browser" |
| coral | `#ff5b57` | primary CTA, fail state, Unit III |
| mustard | `#ffc531` | active nav or tab, highlights, streak |
| violet | `#6b5be6` | Veda (everything AI), eyebrow pills, Unit I |
| sky | `#3aa0ff` | Unit V, charts |
| Units | I violet · II teal · III coral · IV mustard · V sky | badges, card top borders |

Rules: solid fills only (no gradients); **3px ink outline** on every button, card, chip and shape; **hard offset shadow** `8px 8px 0 #17140d` (hero, cards) or `5px 5px 0` (small), no blur ever; buttons press in on hover (`translate(2px,2px)`, shadow 3px). Radii: cards 22px, buttons 14px, pills 999px.

**Accessibility deviation from the original Memphis brief:** text on coral, teal, mustard and sky is **ink**, not white (white fails 4.5:1 there). White text is only allowed on violet and ink.

## Type
Bricolage Grotesque 700/800 (display, tight tracking -0.03em): hero 76px / line-height .98 (52px on mobile), section headings 46px, card titles 21–24px. DM Sans 400/500/700 for UI and body (15–19px). JetBrains Mono for code and emails.

## Signature components
- **Marker highlight**: `.mk::after` is a mustard or teal bar 26px tall behind 1–2 headline words, rotated -1.5deg, z-index -1.
- **Confetti**: about 9 inline SVGs (triangle, quarter-arc, dotted ring, plus, squiggle, half-circle, dot, zigzag, striped circle), each `aria-hidden`, `pointer-events:none`, animated with CSS only (drift, spin 26s, bob, sway), switched off with `prefers-reduced-motion`. Set `overflow-x:hidden` on the body.
- **App shell**: a 248px sidebar with a 3px right rule; the active item is mustard with an outline and a 4px shadow; it stacks on mobile.
- **Code blocks**: ink background, cream text, keyword coral-light `#ff8a87`, function `#7cc4ff`, string `#5fe0d3`, number mustard.
- **Veda**: violet avatar circle with "V", user bubbles mustard, Veda bubbles white or cream, the floating "Ask Veda" pill at the bottom right.

## How to apply in the Next.js build
1. Put the tokens above into `app/globals.css` as CSS variables and the Tailwind theme (prompt 1 §2), replacing the indigo palette.
2. Load the fonts with `next/font/google` (Bricolage_Grotesque, DM_Sans, JetBrains_Mono).
3. Make `.btn`, `.card`, `.pill`, `.mk` and the confetti a shared `components/memphis/` set, and port each screen from `design/project/<Screen>.dc.html`.
4. Keep the copy and structure from prompts 1–8; only the look changes.

## Token system (built with the ui-ux-pro-max design-system skill)
`design-system/` in the project holds the code version of this look: `build_tokens.py` (the source), `design-tokens.json` and `.css` (primitive → semantic → component, light and `.dark`), `tailwind-theme.css` (Tailwind v4 `@theme`), `components.css` (`.m-btn`, `.m-card`, `.m-nav`…) and `check_tokens.py` (WCAG contrast in both themes, all passing). Import those three CSS files in `app/globals.css` instead of hand-writing the tokens. Rules and state tables are in `design-system/README.md`.
