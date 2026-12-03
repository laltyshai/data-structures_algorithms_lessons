---
name: alty-cute-design
description: Alty's personal visual style — light pastel pink, lavender (#BA98D1, #A899D1) and periwinkle (#999CD1) with cute decorations (hearts, flowers, sparkles, clouds), rounded pill shapes and soft shadows. Use whenever building anything visual for Alty — an HTML page, artifact, visualization or algorithm simulator, dashboard, app screen, chart, slides or UI component — unless they ask for a different style. Also use when they say "make it cute", "my colors", "pastel", or "my design".
---

# Alty Cute Design

Light, soft, pastel, cute. Always light theme. Never a dark mode.

Starter page with every component styled: `assets/template.html` (in this skill's folder).
Copy its whole `<style>` block, then build the page on top of it.
The original page this came from: an algorithm step-by-step simulator
(`Data_strctures_algorithms/data_structures/leetcodes/743-network-visual.html`).

## Colors

Use these exact values. Put them on `:root` and only use the variables.

| Token | Value | Use |
|---|---|---|
| `--bg` | `#fdf3f8` | page fallback |
| `--grad` | `linear-gradient(135deg, #fde8f1, #f3ecfa 50%, #eceefa)` | page background, `fixed` |
| `--panel` | `#fffcfe` | cards |
| `--text` | `#4b4166` | body text (dusky plum, never pure black) |
| `--ink` | `#3b3352` | text on pastel fills and gradient buttons |
| `--muted` | `#8a82a6` | labels, hints |
| `--border` | `#eadff2` | card and input borders |
| `--done` / `--done-soft` | `#eba3c3` / `#fde7f0` | **pastel pink**: finished / success / main highlight |
| `--accent` / `--accent-soft` | `#ba98d1` / `#f1e8f8` | **lavender**: current / active / headings |
| `--queue` / `--queue-soft` | `#999cd1` / `#ebecf8` | **periwinkle**: waiting / secondary |
| `#a899d1` | | extra lavender-blue for decorations |
| `--bad` / `--bad-soft` / `--bad-text` | `#bcb3cc` / `#f3f0f7` / `#c2739b` | errors, unreachable, missing |
| `--edge` / `--edge-faint` | `#c8bfe2` / `#ede9f6` | lines, arrows, inactive |
| `--code-bg` / `--code-hl` | `#fbf6fc` / `#fde7f0` | code block / highlighted line |
| `--btn` | `linear-gradient(135deg, #f4b9d3, #ba98d1 55%, #999cd1)` | primary buttons |
| `--shadow` | `0 8px 24px rgba(168,153,209,.18)` | cards |

Readability rules:
- Pastel colors are for fills, borders, icons and big titles. Never for body text.
- Bold words inside text: `#8d6aad` (deeper lavender), not `--accent`.
- Text on a pastel fill or the button gradient uses `--ink`.
- Add `color-scheme: light` on `:root`.

## Shapes and type

- Font: `ui-rounded, "SF Pro Rounded", "Nunito", "Quicksand", system-ui, sans-serif`. Code: `ui-monospace, Menlo, monospace`.
- Cards: `border-radius: 22px`, `2px solid var(--border)`, soft shadow, padding 16px.
- Buttons, inputs, selects, chips: pill shape (`border-radius: 999px`), 2px borders.
- Buttons lift 1px on hover with a lavender glow. Primary button uses `--btn` with `--ink` text, bold.
- Focus: lavender border plus a 3px `--accent-soft` ring.
- Range sliders: custom pastel gradient track (`#f4d3e3 → #e3d6f0 → #d9dbf2`), white round thumb with a lavender border. Never the browser's default dark track.
- Code block: radius 14px, dashed border; the active line gets `--code-hl` background, a pink left border and a small ♥ in the gutter.

## Cute decorations

Use the glyphs ♡ ♥ ✿ ✦ ✧ ⋆ ☆ ☁ ♛. No emoji pictures.

- **Floating background:** a fixed, `pointer-events: none` layer with about 12 glyphs scattered at the edges. Mix pink, lavender and `#a899d1`. Opacity about .6. Gentle 7s float/rotate animation with staggered negative delays.
- **Title:** gradient text (pink → lavender → periwinkle), flanked by a twinkling ✿ and ♡. Under it, a short muted subtitle and a divider line `♡ ✦ ☁ ✦ ♡`.
- **Cards:** a small glyph in the top-right corner (via `data-deco` + `::after`). Section titles are uppercase lavender with a pink icon in front (♡ ✦ ✿ ☁).
- **Chips:** finished items get `♥ `, the "next/top" item gets `✦ ` and a lavender ring.
- **Graphs / SVG:** nodes are circles with pastel fills and 2.5px strokes. Done nodes get a small pink ♥ at bottom-right and a pink pill badge (`--ink` text). The current node gets a lavender ✦. The winner/result gets ♛. The start node gets a dotted lavender ring. Edge labels sit in fully rounded pills. Important paths are pink, active edge lavender, the rest `--edge`.
- **Success text** starts with "♡ ". **Footer:** `made with ♥` (heart in pink).
- Respect `prefers-reduced-motion`: turn off the float and twinkle animations.

Keep it cute but calm: decorations sit at edges and corners, never on top of content.

## Checklist before finishing

- Light only, no dark-mode CSS.
- Only the tokens above. No leftover greens, oranges or pure black.
- Body text readable (plum `#4b4166` on near-white).
- Sliders, selects and inputs all styled, so no default grey browser parts.
- Works at phone width: 16px side padding, grid collapses to one column, no horizontal scroll.
- Screenshot it if a browser is available, and check that decorations don't cover content.
