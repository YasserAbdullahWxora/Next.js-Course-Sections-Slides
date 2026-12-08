---
name: yehia-tech-slides
description: Turn lecture transcripts, notes or any course content into a Yehia Tech style slide deck (Arabic-first neo-brutalism with cream paper, ink, yellow and orange, Space Mono and IBM Plex Sans Arabic). Use whenever the user wants slides, a deck, a lesson summary or a day recap made from transcripts or content, in Egyptian Arabic with English tech terms, or says "make slides like the Next.js 11 Days decks". It publishes a Slides artifact and exports a PDF.
---

# Yehia Tech slides

This skill builds a deck from source content. The output is a Slides artifact plus a PDF.

The theme, layout and components live in `scripts/slidekit.py`, so you write content, not CSS. The rules behind them are in `reference/`:

- `design.md`: the palette, type, canvas, deck structure, and which block to use for what.
- `rtl-and-copy.md`: Arabic RTL marks, the bidi traps, and the copy rules. **Read before writing any slide text.**
- `logos.md`: tool logos with their brand colors.

`<skill>` below means this skill's folder (the one this file is in).

## Inputs to settle first

Ask only for what the request and files don't already say:

1. **The source.** A folder of transcripts, pasted text, or documents. Read every source file **completely** before planning. When the transcripts have `.txt` and `_AUDIO.txt` duplicates, use the plain `.txt`.
2. **Labels.** Pass these to `setup()`:
   - `series`: the top-right label, e.g. `NEXT.JS 11 DAYS / PRODUCTION-FIRST`.
   - `plate`: the dark-slide plate, e.g. `YEHIA TECH // NEXT.JS 11 DAYS`.
   - `brand`: the footer, e.g. `YEHIA TECH`.
   - `day`: e.g. `DAY 05`.
   - `unit`: `LECTURE`, `LESSON` or `PART`.

   Reuse the labels of earlier decks in the same series.
3. **Extras.** A quiz link for the recap, what comes next (for the next-day strip), and where the PDF goes.

## Workflow

1. **Plan the outline.** Use `cover → agenda → per lecture (divider + 1–2 core) → recap` (see `design.md`).
   - For each lecture, write down its one or two core ideas, the tools that enter, and the ship step.
   - Pick one main structure per core slide from the table in `design.md`.
   - Plan and recap lectures in the source feed the agenda and recap slides.
2. **Write the deck script.**
   - Copy `<skill>/scripts/example_deck.py` to the scratchpad and replace its content.
   - Keep the `sys.path.insert` pointing at `<skill>/scripts`.
   - Write titles as hooks and follow `rtl-and-copy.md`.
   - Put the details from the source into `notes=` (Egyptian Arabic, instructor voice).
   - Never invent facts the source doesn't contain.
3. **Build and lint.** Run `python3 deck.py <root>`. This writes `<root>/project/deck.json` and `project/slides/*.html`, then prints `lint`. Fix every lint line.
4. **Look at it.** This step is required. These decks always had a few bidi or overflow bugs that only show when rendered.
   - Render the slides: `python3 <skill>/scripts/render.py <root>/project shots <root>/shots`.
   - Read each `sheet-N.png` and check for:
     - Mixed Arabic and English lines in the wrong order (see the trap table).
     - Text running out of a box.
     - Empty, top-heavy slides.
     - Arrows pointing the wrong way.
     - Icons drawn as plain circles (the icon name is unknown to `build_pdf.py`; use one that is listed there).
   - Fix the problems, rebuild, and re-render the slides you changed (`shots <dir> 3 7`).
5. **Publish as a Slides artifact.**
   - Get the Slides type: run `Artifact` `action:"quickstart"`, `intent:"slides"`, or reuse a known `type_url`.
   - Create the deck with `type_url`, a `title` and `auto_open:"after_first_write"`. Pass no files.
   - Publish with the reply's `url`, `root:"<root>"`, `file_path:"<root>/project/deck.json"`, and `files` mapping each `project/slides/<id>.html` to the same path.
   - Never publish `index.html`, `SKILL.md` or anything under `artifact-type/`.
6. **Export the PDF.** Run `python3 <skill>/scripts/render.py <root>/project pdf "<out.pdf>"`. Check the page count. The quiz URL text should be in the PDF.
7. **Report.** Give the artifact link (add `#slide-N` when you name a slide) and the PDF path. Say that the deck is private until shared from the page's Share menu.

## Revising an existing deck

The user often edits a deck in the page.

- Before changing a deck, `Artifact` `read` its `project/deck.json` and the slide files you'll touch, using `paths` with no `prompt`.
- Edit those saved copies, and publish only the changed files with the same `url` and a `root` that holds them.
- If a publish is refused because of a newer version, re-read, merge your change, and publish again.
- Re-export the PDF from the files you just read, not from your old scratch copy.
- Rules that apply to the whole deck (labels, the agenda format, a quiz chip) go into every deck of the series. Update the deck script as well, so the next deck gets the fix.

## slidekit at a glance

```python
setup(series=..., plate=..., brand=..., day='DAY 05', unit='LECTURE', unit_short='L')
cover(kicker, line1, line2, summary, [chip1, chip2, chip3], notes, center_logo=('nextdotjs', INK), line1_size=150)
agenda(heading, subtitle, [(n, ar, en), ...], bottom, notes, per_row=4)
divider(sid, n, TOPIC, line1, line2, english_title, outcome, notes)
content(sid, body, tag('L39'), notes, gap=30)        # body = blocks joined with '\n'
recap(sid, heading, [takeaways], 'DAY 5', ar, 'DAY 6', ar, line=..., quiz=url, notes=...)
# blocks: title_box h2 sub sub_box bar soft_bar card tile flow row2 col gate diagram plus code tree panel step logo
# RTL: AR(text), RLM; colors: PAPER CARD INK Y O
write_deck(root + '/project', title, slides, {key: (description, start_id)}); lint(root + '/project')
```

The docstrings in `slidekit.py` give every parameter.

## Project preset: Next.js 11 Days (wazifa.app)

- Sources: `Courses/Next.js 11 Days/Transcripts/Day N/*.txt`.
- Labels: as in `example_deck.py`.
- Artifact title: `Next.js 11 Days — Day N: <theme>`.
- The PDF goes to `Courses/Next.js 11 Days/Slides/Day N - <theme>.pdf`, and nothing else goes in `Slides/`.
- Each recap carries that day's yehia.tech quiz link when the user gives one.
- Repo link when needed: https://github.com/yaya1426/job-board.
