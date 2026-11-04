# Layout

## Canvas

- Fixed **1920 × 1080**, all styles inline.
- **Content slides:** `background:#EDE7D8; padding:120px 128px 140px; display:flex; flex-direction:column; justify-content:center; align-items:center; gap:30–40px`. Everything is **centered**, like the references.
- **Cover:** `background:#121212`, node graphic left, text block right-aligned.
- **Lecture dividers:** solid `#121212`, everything **centered**, no decoration.

## Fixed chrome

| Element | Where | Style |
|---|---|---|
| Top label (content) | pinned `right:96px; top:40px; width:1100px; text-align:right` | Mono 24, `#6E6A60`: `NEXT.JS 11 DAYS / PRODUCTION-FIRST` |
| Footer left | pinned `left:96px; bottom:40px` | Mono 24, `#6E6A60`: `YEHIA TECH` |
| Footer right | pinned `right:96px; bottom:40px; text-align:right` | Mono 24, `#6E6A60`: `DAY 00 · L01` (or `AGENDA`, `RECAP`) |
| Label plate (dark) | pinned `left:58px; top:32px` | panel `#1C1C1A`, 8px yellow left border, Mono 26 yellow: `YEHIA TECH // NEXT.JS 11 DAYS` |
| Day tag (dark) | pinned `right:96px; top:48px` | Mono 28 cream: `DAY 00 · L01` |

## Reading direction

- Text is RTL (see 07-arabic-rtl.md).
- **Sequences of cards** that the reader scans in order (agenda lectures, panels where the first item matters) use `flex-direction:row-reverse` so item 1 is on the **right**.
- **Numbered steps and process flows read right-to-left**: step 1 / the first stage sits on the **right**, arrows point **left** (`arrow-left`, `flex-direction:row-reverse`). In a 2-column grid, the right column holds 01–03. (User correction, Day 1.)
- Icon + text rows inside Arabic cards: `flex-direction:row-reverse` so the icon sits on the right of the text.

## Vertical budget

Usable height on content slides ≈ 820px. Typical stack:
title (≈110) + subtitle (≈55–85) + main structure (≤ 430) + bottom bar (≈90) + gaps. Too much? Split the slide or cut text.
