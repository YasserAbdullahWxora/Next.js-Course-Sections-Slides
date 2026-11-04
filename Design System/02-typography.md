# Typography

## Faces (Google Fonts, in `deck.json` → `faces`)

| Family | Role | Stack |
|---|---|---|
| **IBM Plex Sans Arabic** (400–700) | All Arabic text, and Latin words mixed into Arabic lines | `'IBM Plex Sans Arabic', Tahoma, sans-serif` (set on every `<section>`) |
| **Space Mono** (400, 700) | English titles in yellow boxes, labels, chips, domains, footer, big outlined numbers | `'Space Mono', 'Courier New', monospace` |

```json
"faces": {
  "ibm-plex-sans-arabic": {"family": "IBM Plex Sans Arabic", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap"},
  "space-mono": {"family": "Space Mono", "href": "https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap"}
}
```

## Type scale (px on 1920×1080)

| Role | Face | Size | Weight |
|---|---|---|---|
| Cover headline | Arabic | 150 / 116 | 700 |
| Lecture divider headline (2 lines, centered) | Arabic | 112 | 700, line 2 in yellow |
| Arabic slide heading | Arabic | 72–84 | 700 |
| English title box | Mono | 72 | 700 |
| Equation chips (`Next.js = React + Node.js`) | Mono | 56 | 700 |
| Card header (Arabic) | Arabic | 44 | 700 |
| Subtitle line under title | Arabic | 38 | 700 |
| Subtitle box / bottom bar | Arabic | 32–36 | 700 |
| Card header (English) | Mono | 28–40 | 700 |
| Body in cards | Arabic | 26–30 | 700 |
| Chips | Mono 28 / Arabic 28 | 700 |
| Top label, footer | Mono | 24 | 400, letter-spacing 2px |
| Dark-slide labels | Mono | 26–28 | 700, letter-spacing 4–8px, yellow |

## Rules

- Nothing below 24px.
- Arabic text is **Bold (700) only**, like the reference (IBM Plex Sans Arabic Bold). No 500/600.
- English inside Arabic sentences stays in the Arabic face (same weight). Standalone English terms use Space Mono.
- Space Mono is wide: ~0.6 × size per character. Size its boxes accordingly.
