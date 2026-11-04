# Arabic & RTL

The slide format has no `dir` attribute and no `direction` CSS, and browsers render every paragraph left-to-right by default. That puts Arabic punctuation on the wrong end and reorders mixed English words. The fix is invisible Unicode embedding marks.

## The rule (mandatory)

Wrap the **text content** of every `h1/h2/h3/p` that contains Arabic in RLE…PDF:

```html
<p style="…;text-align:right">&#8235;تشرح ليه Next.js مناسب لمشروعنا النهارده.&#8236;</p>
```

- `&#8235;` = U+202B RIGHT-TO-LEFT EMBEDDING, `&#8236;` = U+202C POP DIRECTIONAL FORMATTING.
- With it, English product names, numbers, `؟` and `.` all land in the right place, even when the line starts with an English word (`&#8235;Next.js للإنتاج؟&#8236;`).
- **Two English items next to each other** (`Tailwind · shadcn`, `Frontend. Next.js`) get swapped by the browser. Put `&#8207;` (RLM) right after the separator before the second item: `Tailwind · &#8207;shadcn`. Multi-word terms with only a space (`Server Actions`, `Static Generation`) stay as they are. Better still, put an Arabic word between them (`Frontend، لكن Next.js`).
- Not needed for pure-English mono text. Not used inside `<aside>` speaker notes.
- Elements with inline children (`<b>`, `<span>`): put the marks just inside the opening and closing tag.

## Alignment

| Element | Alignment |
|---|---|
| Titles, subtitles, bars on content slides | `text-align:center` |
| Text inside cards and panels | `text-align:right` |
| Dark slide text block | right-aligned (`align-items:end`) |

## Wording

**Run every Arabic line through the `arabic-humanizer` skill** (`.claude/skills/arabic-humanizer/`): billboard-simple, sounds like the instructor talking, one true detail beats a slogan.

- No «من X لـ Y» / «رحلتك نحو» lines, no «مش X… بس Y» contrasts as a habit, no press-release tone.

- Write in Egyptian Arabic (the instructor's voice).
- **Technical terms are always written in English, never transliterated in Arabic letters**: Feature, Bug, Hosting, localhost, Forms, Browser, Server, Frontend, Backend, Data, Database, Domain, Validation, Caching, Routing, Repo, Branches, Service, Design System, Scaling, Error, Tradeoff, Tutorial, CV, Admin, E-commerce, Framework, Components, Filter, Live.
- **Never glue «و» to an English word** (`وZod`, `وshadcn`). Separate English items with ` · ` (`Tailwind · shadcn`, `SEO · Caching · Static Generation`), or rephrase.
- Use **Ship** / **Deploy**, never «تشحن / اشحن / بشحن».
- Labels the student reads are Arabic: «هتتعلم إيه؟» instead of “Learning Outcome”.
- Everyday words become plain Arabic instead (اليوزرز → المستخدمين، البيئة، الاستضافة، الوظايف). Common words like كود and موبايل can stay Arabic.
- Prefer an Arabic word for generic English words (Production → الإنتاج).
- Avoid `الـ` + English (`الـ AI`): write `تقييم AI` or rephrase.
- One idea per line; ≤ ~55 characters for bars and subtitles.
