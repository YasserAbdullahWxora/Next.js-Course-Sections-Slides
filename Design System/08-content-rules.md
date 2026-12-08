# Content rules

## Sources

1. `Courses/<Course>/Transcripts/…/*.txt`: the lecture transcripts (Egyptian Arabic). Main source of truth.
   Ignore the `_AUDIO.txt` duplicates unless the plain `.txt` is missing or broken.
2. `References/*.pdf`: the visual style reference (Yehia Tech lesson resources). Copy their look, not their topic.
3. Never invent facts, numbers or tools that the lecture didn't mention.

## Condensing

- Take the **core** of each lecture only: the one or two ideas a student must leave with.
- One idea per slide. Turn lists into cards, grids, flows or tables.
- Short lines: card text ≤ 2–3 lines, subtitles and bars 1 line.
- Detail that doesn't fit goes in the speaker notes, not on the slide.

## Per-lecture structure

- 1 dark divider slide + 1–2 core slides. Max 3 slides per lecture.
- Lecture order = file number order (`1-…`, `2-…`).
- Plan / Recap lectures inside a day (e.g. "Day (2) Plan", "Recap Day 2") feed the **agenda** and **day recap** slides instead of getting their own title slides.

## Language

- Slides: **Arabic-first** (Egyptian). English only for tool names, key terms and mono title boxes (`PRODUCTION READY`, `SPIRAL + SHIP`).
- Every Arabic line wrapped in RTL marks (07-arabic-rtl.md).
- Speaker notes: Egyptian Arabic, in the instructor's voice, summarizing what the transcript says for that slide.
- Tool names always in English with their logo.

## Every day's deck must show

- What the day builds and ships (cover + agenda).
- Each lecture's core idea.
- Which tools enter that day (logos).
- The day's ship step (push / deploy) and what to verify live.
- A recap checklist and the next day.

## Output

- One Slides artifact per day, titled `Next.js 11 Days — Day N: <theme>`.
- A PDF export saved to `Courses/<Course>/Slides/<Deck name>.pdf` (PDF only, no HTML/JSON files).
