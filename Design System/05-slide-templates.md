# Slide templates

Reference: the Day 0 deck (artifact https://claude.ai/artifact/RQ8seQuVFepjWZxx1FNcVm, PDF in `Courses/Next.js 11 Days/Slides/`).

## 1. Cover (`cover`) — dark
- Label plate top-left, `DAY 0N` top-right.
- Left: node-network SVG (grey nodes/lines, one yellow center node with the Next.js logo), small `IDEA` (yellow) / `PRODUCTION` (orange) mono labels.
- Right block, right-aligned: mono yellow tracking line (`A PRODUCTION-FIRST COURSE`), `Next.js` cream 150, Arabic yellow headline 116, Arabic grey summary line 56.
- Bottom center: `IDEA → BUILD → SHIP` chips (cream / yellow / orange).
- Faint frame bottom-right.

## 2. Agenda (`agenda`)
- Arabic heading `خطة اليوم …` + subtitle box.
- One card per lecture in a `row-reverse` row: mono number in a header strip (yellow/orange alternating), Arabic title + English mono subtitle.
- Bottom bar (yellow).

## 3. Lecture divider (`lN-title`) — dark, solid, centered
- Solid `#121212`, no graphics (no outlined numbers). Only the label plate, day tag and a faint frame bottom-right.
- Centered stack: yellow mono pill `LECTURE 01 / TOPIC` → two-line Arabic headline 112px (line 1 cream, line 2 yellow) → English mono subtitle (grey) → centered learning-outcome box (orange shadow).
- The headline is a hook, not a label: a question, a contrast or a true detail (e.g. «خلصت React… / وبعدين؟», «شغال على جهازك. / طب هيستحمل ناس حقيقية؟»). Never «من X لـ Y».

## 4. Core content (`lN-core`, `lN-<topic>`)
- Centered stack: title (yellow mono box or Arabic heading) → subtitle (line or box) → ONE main structure → optional bottom bar.
- Main structures used so far: 2 good/bad panels · 4×2 card grid · 5-step icon flow · equation chips + 3 cards · 3 header cards + dark statement · 6×2 logo grid · 3-column architecture diagram · 2 icon-row panels.
- 1–2 per lecture, max 3.

## 5. Day recap (`dayN-recap`) — “Reference Map”
- Yellow mono title `DAY N REFERENCE MAP`, cream box `ملخص اليوم …`, one Arabic line.
- Two rows of mono chips joined by arrows, in the order the day taught them.
- Next-day strip.

## Ids, order, size

```
cover, agenda, l1-title, l1-core, l2-title, l2-…, …, dayN-recap
```
Target `2 + lectures × (2–3) + 1` slides. Day 0 = 16.
