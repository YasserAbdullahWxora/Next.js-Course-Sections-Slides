# Next.js 11 Days — Slides Design System (v2 · Yehia Tech style)

The rules every day's deck follows. Based on the reference PDFs in `References/` (Yehia Tech lesson resources) and implemented in the Day 0 deck (artifact https://claude.ai/artifact/RQ8seQuVFepjWZxx1FNcVm, PDF in `Courses/Next.js 11 Days/Slides/`).

Style: **Arabic-first neo-brutalism**. Warm cream paper, near-black ink, loud yellow + orange-red, thick 4px borders, hard offset shadows (no blur), English terms set in a mono typeface inside yellow boxes, dark cover/divider slides.

> **Skill:** this design system is packaged as the Claude skill [`yehia-tech-slides/`](yehia-tech-slides/SKILL.md): `slidekit.py` (theme + layout + components), `render.py` (screenshots + PDF), `example_deck.py`, and `reference/` (the up-to-date rules). Copies live in `~/.claude/skills/` and the project `.claude/skills/`, so any Claude Code session can use it. New decks should use it; the numbered files below are the original notes.

| File | What it covers |
|---|---|
| [01-colors.md](01-colors.md) | Palette tokens and where each one is used |
| [02-typography.md](02-typography.md) | Fonts, type scale, weights |
| [03-layout.md](03-layout.md) | Canvas, chrome (top label + footer), centering, vertical budget |
| [04-components.md](04-components.md) | Copy-paste HTML for every building block |
| [05-slide-templates.md](05-slide-templates.md) | Cover, agenda, lecture divider, core, recap map |
| [06-logos.md](06-logos.md) | Tool logos: source, brand colors, tiles |
| [07-arabic-rtl.md](07-arabic-rtl.md) | RTL embedding marks, alignment, mixed English words |
| [08-content-rules.md](08-content-rules.md) | How a day's content is sourced, condensed and structured |

## Quick checklist for a new day

- [ ] Read every lecture `.txt` for the day and any matching reference in `References/`.
- [ ] One deck per day: cover → agenda → per lecture (dark divider + 1–2 core slides) → reference-map recap.
- [ ] Core ideas only, one idea per slide.
- [ ] Slide text is **Egyptian Arabic**; tool names and key terms stay English in **Space Mono**.
- [ ] Every Arabic text element is wrapped in `&#8235;…&#8236;` (see 07). No exceptions.
- [ ] Every content slide: a title (yellow mono box *or* big Arabic heading) + a subtitle line/box + one main structure + optional bottom bar.
- [ ] Tool logos wherever a tool is the subject.
- [ ] Speaker notes in Egyptian Arabic.
- [ ] Only palette colors; nothing under 24px; 4px borders and hard shadows everywhere.
- [ ] Export the PDF to `Courses/<Course>/Slides/` (PDF only).
