# Design: theme, layout, slide types

Style: **Arabic-first neo-brutalism** (Yehia Tech). Warm cream paper, near-black ink, loud yellow and orange-red, 4px borders, hard offset shadows with no blur, English terms in Space Mono, dark cover and divider slides. `slidekit.py` already applies all of this. This page explains the rules so new slides stay consistent.

## Palette (only these)

| Token | Hex | Use |
|---|---|---|
| `PAPER` | `#EDE7D8` | Content slide background |
| `CARD` | `#F4F0E6` | Cards, subtitle boxes, cream text on dark |
| `INK` | `#121212` | Text, every border, hard shadows, dark slides |
| `Y` | `#FFD500` | Title boxes, header strips, highlights |
| `O` | `#FF4B1F` | The important or warning strip, accent shadows, the ship step |
| `PANEL` | `#1C1C1A` | Label plate on dark slides |
| `LABEL` | `#6E6A60` | Top-right label and footer (mono) |
| `SOFT` | `#A39F94` | Sub lines on dark slides |
| `OUT_LABEL` | `#C73A14` | Orange text on cream («هتتعلم إيه؟», URLs in trees) |
| `HAIR` | `#C9C2B0` | Hairlines between rows |

- Header strips rotate between yellow (the default), orange (the important one or the cost), and ink with yellow text (the rule or the escape hatch).
- One shadow color per box: ink by default, orange to make one box pop.
- Orange is a fill, never text on paper (use `#C73A14`). Color never carries meaning alone.

## Type

- **IBM Plex Sans Arabic, Bold 700 only** for all Arabic and for English words inside Arabic lines.
- **Space Mono 700** for English titles, labels, chips and code.
- Nothing below 24px. Scale used:
  - Cover headline: 150 (or 104–120 when long), then 116.
  - Divider headline: 112.
  - Arabic heading: 76–84.
  - English title box: 64.
  - Subtitle: 34.
  - Bar: 32.
  - Card body: 26–30.
  - Labels and footer: 24.
- Space Mono is wide (≈0.6 × size per character). A title box holds ≈22 characters, and a code line ≈60 characters at 26px.

## Canvas and chrome

- 1920×1080, inline styles only (the Slides artifact format).
- Content slides: paper background, `padding:110px 128px 130px`, everything **centered**, gap 30–36.
- Chrome on content slides:
  - Top-right: the `series` label.
  - Footer left: `brand`.
  - Footer right: `DAY 05 · L39`, or `AGENDA` / `RECAP`.
- Chrome on dark slides:
  - Top-left: a plate with a yellow left border (`plate`).
  - Top-right: the day tag.
  - Bottom-right: a faint frame.
- Usable height ≈ 820px. A typical stack:
  1. Title (≈110).
  2. Subtitle (≈55).
  3. One main structure (≤ 430).
  4. A bottom bar (≈90).

  Too much? Split the slide or cut text. Never shrink below 24px.

## Reading direction (RTL)

- Every row and sequence reads **right-to-left**. Item 1 and step 1 sit on the **right**, and arrows point **left**.
- `row2()`, `flow()` and `diagram()` already do this (`flex-direction:row-reverse`). Pass items in reading order.
- Text inside cards is right-aligned. Titles, subtitles and bars are centered.

## Deck structure

```
cover → agenda → [per lecture: divider + 1–2 core slides] → recap
```

- **cover** (dark):
  - Node graphic on the left with the main tool's logo on the yellow node.
  - A mono kicker (`DAY 05 · DESIGN SYSTEM`).
  - Two Arabic hook lines (cream, then yellow).
  - A grey summary line.
  - Three mono chips read right-to-left.
- **agenda**:
  - Arabic heading and a subtitle box.
  - One card per lecture with the header `LECTURE NN`, an Arabic title and an English mono subtitle. 3–4 per row, header colors alternating.
  - A yellow bottom bar with what you have at the end of the day.
- **divider** (dark, centered, no decoration):
  - A yellow pill `LECTURE NN / TOPIC`.
  - Two hook lines at 112px (cream, then yellow).
  - The English lecture title.
  - A «هتتعلم إيه؟» outcome box.
- **core** slides use a centered stack:
  1. Title (`title_box` for an English term, or `h2` for an Arabic heading).
  2. `sub` or `sub_box`.
  3. ONE main structure.
  4. An optional `bar`.
- **recap**:
  - Heading «اللي خدناه في …».
  - 3–4 takeaway cards; the last one is orange.
  - The next-day strip (done, then an arrow, then next).
  - A closing line.
  - The quiz chip, when a quiz link exists.

Target size: `2 + lectures × 2 + 1` slides. One lecture may take an extra core slide (code, a second diagram), but never more than 3 slides per lecture. Plan or recap lectures inside the source feed the agenda and recap; they don't get their own dividers.

## Main structures (pick one per core slide)

| Need | Blocks |
|---|---|
| Compare 2–3 things | `row2(card(...), card(...), card(...))` |
| Process / pipeline | `flow([tile(...), tile(...), tile(...)])` |
| Thing in the middle (proxy, AI, gateway) | `diagram(col(tile, tile), ARROW, gate(...), ARROW, tile(...))` |
| A + B = C | `diagram(tile, plus(), tile, ARROW, tile(dark=True))` |
| Code, commands, config | `row2(code(title, lines))`, or `row2(card, col(code, flex=2))` |
| Files, routes, folders | `row2(tree([(path, desc, hl, url), ...]))` |
| Good vs bad | `row2(panel(head, True, rows), panel(head, False, rows))` |
| Ordered steps | `col(step('01', ...), step('02', ...), ...)` |
| Tools in the stack | `tile(name, role, CARD, icon=logo(...))` inside `flow` or `row2` |
