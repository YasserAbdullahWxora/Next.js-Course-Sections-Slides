# Arabic text, RTL, and copy

The slide format has no `dir` attribute, so every paragraph renders LTR unless it is marked. Most visual bugs in these decks came from bidi, so check this page before writing copy.

## RTL marks (mandatory)

- Wrap every Arabic text run with `AR()`, which adds `&#8235;…&#8236;` (RLE…PDF). Every slidekit helper that takes Arabic already does this. Raw HTML you write yourself must use `AR()` too.
- **Two English items in a row** get swapped by the browser. Separate them with ` · ` and put `RLM` after the separator: `'Tailwind · ' + RLM + 'shadcn'`.
- `lint(project_dir)` flags Arabic text without marks, and «و» glued to English.

## Bidi traps (rephrase; don't fight them)

These render scrambled even inside RLE marks.

| Trap | Bad | Fix |
|---|---|---|
| Arabic line **starting** with English + `:` | `btn-primary: نفس الزرار…` | Move the code to `mono_line`, keep the text Arabic: `نفس الزرار ونفس اللون…` |
| English token with a leading/trailing symbol | `غيّر --destructive` · `dark: قبل` · `"use client"` at the end | `غيّر اللون مرة…` with the variable in `mono_line` · `حط dark قبل أي Class` · `بـ use client` (no quotes) |
| Quotes or `=` inside Arabic | `Button variant="destructive"` · `Tokens = A + B` | `زرار بـ Variant اسمها destructive` · `الـ Design System: Tokens · Components` |
| Leading `/` `?` or a number in a title | `/admin` · `?status=active` · `3 Routes` | `wazifa.app/admin` · `الـ Query String` · `تلات Routes` |
| `*` patterns | `bg-* · text-*` | Put them in `mono_line` / code |
| «و» glued to English | `وFooter` · `وLink` | `والـ Footer` · `· ` separator · rephrase |

Pure-English mono text (title boxes, chips, code, `mono_line`) needs no marks and has no traps.

## Copy rules

- Write in **Egyptian Arabic**, in the instructor's voice. Run titles and lines through the `arabic-humanizer` skill when it is available.
- **Technical terms stay English, never transliterated**: Feature, Bug, Hosting, Server, Browser, Database, Domain, Deploy, Component, Layout, Design System, Admin, …
- Everyday words stay plain Arabic: المستخدمين, الوظايف, الاستضافة.
- Use **Ship / Deploy**, never «تشحن».
- Student-facing labels are Arabic: «هتتعلم إيه؟», «اختبر نفسك».
- Titles are **hooks**, not labels: a question, a contrast, or one true detail from the source. Good examples:
  - «خلصت React… / وبعدين؟»
  - «الأحمر؟ أنهي أحمر؟ / اتفقوا على اسم»
  - «الـ Rule موجودة / بس مش بتشتغل؟»
- Banned patterns:
  - «من X لـ Y» and «رحلتك نحو».
  - Habitual «مش X… بس Y».
  - Press-release tone.
  - `الـ AI` (rephrase).
- One idea per line. Bars and subtitles are ≤ ~55 characters. Card text is ≤ 2–3 lines.
- Never invent facts, numbers or tools that the source didn't mention. Detail that doesn't fit goes in the speaker notes.
- **Speaker notes** (`notes=`) are Egyptian Arabic in the instructor's voice. They summarize what the source says for that slide: the steps, the gotchas, the commit names. They are plain text with no RTL marks, ≤ 4000 characters.
