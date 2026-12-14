# PyLearn Memphis design system

These are the tokens and component specs for the PyLearn UI drawn on the **PyLearn Memphis UI design** canvas (`../design/project/*.dc.html`). The look: a cream ground, 3px ink outlines on everything, hard offset shadows with no blur, flat teal / coral / mustard / violet / sky fills, Bricolage Grotesque display type and DM Sans body type.

## Files
| File | What it is | Edit it? |
|---|---|---|
| `build_tokens.py` | **Source of truth.** Builds the three-layer token JSON | ✅ edit here |
| `design-tokens.json` | Primitive → semantic → component tokens, plus `dark` overrides | generated |
| `design-tokens.css` | CSS variables: `:root` (light) and `.dark` | generated |
| `tailwind-theme.css` | Tailwind v4 `@theme inline` block (`bg-primary`, `shadow-hard-lg`, `rounded-card`, `animate-drift`…) | generated |
| `tailwind-colors.cjs` | Stock v3-style colour map (the generator's default output; prefer `tailwind-theme.css`) | generated |
| `components.css` | `.m-btn`, `.m-card`, `.m-pill`, `.m-input`, `.m-nav`, `.m-mark`, `.m-bubble`, `.m-code`, `.m-confetti` | ✅ |
| `check_tokens.py` | WCAG contrast check (light and dark) + writes `tailwind-theme.css` | ✅ |

## Rebuild
```bash
cd design-system
python build_tokens.py
node <ui-ux-pro-max>/design-system/scripts/generate-tokens.cjs --config design-tokens.json -o design-tokens.css
node <ui-ux-pro-max>/design-system/scripts/generate-tokens.cjs --config design-tokens.json --format tailwind -o tailwind-colors.cjs
python check_tokens.py          # 0 contrast failures, writes tailwind-theme.css
node <ui-ux-pro-max>/design-system/scripts/validate-tokens.cjs --dir ../app   # once the Next.js app exists: no raw hex
```

## Use in the Next.js app (prompt 1)
```css
/* app/globals.css */
@import "tailwindcss";
@import "../design-system/design-tokens.css";
@import "../design-system/tailwind-theme.css";
@import "../design-system/components.css";
```
Load the fonts with `next/font/google` (Bricolage_Grotesque 700/800, DM_Sans 400/500/700, JetBrains_Mono 400/700) and set `--primitive-font-*` from their CSS variables. `next-themes` toggles dark mode with `attribute="class"`.

## Token layers
**Primitive:** the raw palette (`cream`, `ink`, `teal`, `coral`, `mustard`, `violet`, `sky`, `mint`, `night`, `dusk`), type scale (12 → 76px), 4px spacing grid, radii (6 / 12 / 14 / 18 / 22 / 999), strokes (2 / 3px), offsets (3 / 5 / 8px) and durations.

**Semantic** (what components use; the only layer `.dark` overrides):

| Token | Light | Dark | Purpose |
|---|---|---|---|
| `--color-background` | `#f5efe2` | `#1d1a12` | page |
| `--color-surface` | `#ffffff` | `#2a261b` | cards, inputs |
| `--color-foreground` | `#17140d` | `#f5efe2` | text |
| `--color-muted-foreground` | `#4a4438` | `#c9c0ab` | secondary text |
| `--color-outline` / `--color-shadow` | `#17140d` | `#f5efe2` | 3px borders and hard shadows (they flip in dark) |
| `--color-primary` | `#ff5b57` coral | same | primary CTA, fail state |
| `--color-accent` | `#12b3a4` teal | same | success, nav CTA, "runs in browser" |
| `--color-highlight` | `#ffc531` mustard | same | active nav or tab, marker, streak |
| `--color-veda` | `#6b5be6` violet | `#4a3bc4` | all Veda / AI elements |
| `--color-on-accent` | `#17140d` | `#17140d` | **label colour on any flat accent fill, in both themes** |
| `--color-success-text` / `--color-danger-text` | `#0b6b62` / `#a3201c` | `#5fe0d3` / `#ff8a87` | PASS / FAIL words on cards |
| `--color-*-soft` | pale tints | dusk tints | message boxes (error, success, demo banner) |
| `--color-unit-1…5` | violet, teal, coral, mustard, sky | same | unit badges, card top borders |
| `--color-code-*` | ink background, cream text, coral / sky / mint / mustard syntax | same | code blocks (always dark) |
| `--shadow-lg / md / sm` | `8px / 5px / 3px` offset, no blur, in `--color-shadow` | | depth |

**Component:** `--button-*`, `--card-*`, `--pill-*`, `--input-*`, `--nav-item-*`, `--sidebar-width`, `--marker-*`, `--chat-*`, `--code-*`, `--confetti-*`. These point at semantic variables, so dark mode cascades into them.

## Component specs
**Button `.m-btn`** (variants: `--secondary` white, `--accent` teal, `--highlight` mustard, `--veda` violet, `--lg`)

| Property | Default | Hover | Active | Focus-visible | Disabled |
|---|---|---|---|---|---|
| Background | `--button-bg` (coral) | same | same | same | same, 50% opacity |
| Text | `--button-fg` (ink) | same | same | same | same |
| Border | 3px `--color-outline` | same | same | + 3px violet focus ring, 2px offset | same |
| Shadow | 5px 5px 0 (`--lg`: 8px) | 3px 3px 0 | none | default | none |
| Transform | none | translate(2px, 2px) | translate(4px, 4px) | none | none |
| Height | 48px (`--lg`: 58px) | | | | |

**Card `.m-card`:** white surface, 3px outline, 22px radius, 8px hard shadow, 32px padding. `--interactive` presses in on hover (shadow 5px).

**Input `.m-input`:** 50px tall, 3px outline, 12px radius. Focus: no outline, 4px violet hard shadow. `aria-invalid="true"` gives a `--color-danger-soft` background (pair it with a text error message).

**Nav item `.m-nav`:** 46px tall. Hover: outline appears on the surface. `aria-current="page"`: mustard fill, outline, 4px shadow, bold.

**Pill `.m-pill`:** uppercase 12px bold, 0.08em tracking, 999px radius, 4px shadow. **Badge `.m-badge`:** a 2px-outline mini pill for difficulty, level and status.

**Marker `.m-mark`:** a 26px mustard bar (`--cool`: teal) behind one or two headline words, rotated -1.5deg. Never use it on a whole line.

**Chat `.m-bubble--user` / `--veda`:** user bubbles are mustard and right-aligned; Veda bubbles are surface-coloured with a violet "V" avatar. 18px radius with a 4px "tail" corner.

**Code `.m-code`:** always the dark palette, JetBrains Mono 14px / 1.75. Token classes: `.k` keyword, `.f` function, `.s` string, `.n` number, `.c` comment.

**Confetti `.m-confetti--drift / --spin / --bob`:** decorative inline SVGs (`aria-hidden="true"`), 4px ink stroke, one flat fill each, CSS-only motion (9s / 26s / 5s). They stop under `prefers-reduced-motion`. Use about 9 per hero and keep them behind the content.

## Rules
1. No raw hex or px in components: use tokens (`validate-tokens.cjs` enforces this).
2. Every interactive element has a 3px outline and a hard shadow. Never use blur or gradients.
3. Labels on coral, teal, mustard or sky fills use `--color-on-accent` (ink). White text is allowed only on violet or ink.
4. Touch targets are at least 44px. Every page has one `h1`. Focus is always visible.
5. Contrast is checked by `check_tokens.py`: 22 pairs in each theme, all at 4.5:1 or better (3:1 for outlines).
