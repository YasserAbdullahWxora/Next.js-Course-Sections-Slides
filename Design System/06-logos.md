# Tool logos

## Source

Official brand marks from **Simple Icons** (CC0), v11.14.0:
`https://cdn.jsdelivr.net/npm/simple-icons@11.14.0/icons/<slug>.svg`

Copies are saved in [`logos/`](logos/). Each is a single `<path>` on a `0 0 24 24` viewBox, drawn inline in the slide (no image upload needed):

```html
<svg aria-label="React logo" width="24" height="24" viewBox="0 0 24 24" style="width:56px;height:56px"><path fill="#61DAFB" d="…path from logos/react.svg…"/></svg>
```

## Brand colors used

| Tool | File | Fill | Tile background |
|---|---|---|---|
| Next.js | `nextdotjs.svg` | `#121212` | cream `#F4F0E6` or yellow |
| React | `react.svg` | `#61DAFB` | **dark `#20232A`** (orange shadow) |
| Node.js | `nodedotjs.svg` | `#5FA04E` | cream |
| TypeScript | `typescript.svg` | `#3178C6` | cream |
| JavaScript | `javascript.svg` | `#F7DF1E` | **dark `#20232A`** (orange shadow) |
| HTML5 | `html5.svg` | `#E34F26` | cream |
| CSS3 | `css3.svg` | `#1572B6` | cream |
| Tailwind CSS | `tailwindcss.svg` | `#06B6D4` | cream |
| shadcn/ui | `shadcnui.svg` | `#121212` | cream |
| Zod | `zod.svg` | `#3E67B1` | cream |
| MongoDB | `mongodb.svg` | `#47A248` | cream |
| DigitalOcean | `digitalocean.svg` | `#0080FF` | cream |
| Cloudflare | `cloudflare.svg` | `#F38020` | cream |
| OpenAI | `openai.svg` | `#121212` | cream |
| GitHub | `github.svg` | `#181717` (cream on ink) | cream |
| Git | `git.svg` | `#F05032` | cream |
| GoDaddy | `godaddy.svg` | `#1BB8B8` | cream |
| Docker | `docker.svg` | `#2496ED` | cream |

Need a new tool? Download its slug from the same URL into `logos/` and add a row here.

## Tile sizes

| Use | Tile | Logo |
|---|---|---|
| Cover strip | 88×88 | 52 |
| Inline strip (prereqs) | 96×96 | 56 |
| Stack grid tile (with name + role) | 6 across, padding 28px 14px | 72 |
| Equation chips (`Next.js = React + Node.js`) | auto, padding 22px 32px | 72 + 40px name |
| Inside a list row | none | 44–48 |

Tile = `display:flex;align-items:center;justify-content:center;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212`. Name in Space Mono 26/700, role in Arabic 26/600 `#4A463E`.

## Rules

- Show a logo whenever a tool is the subject of the slide; skip it for passing mentions.
- Never recolor a logo into the deck palette (Next.js / OpenAI / shadcn are black → ink `#121212`).
- Light brand colors (React cyan, JS yellow) always sit on a dark tile.
