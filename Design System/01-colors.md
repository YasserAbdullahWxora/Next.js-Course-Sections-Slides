# Colors

Use only these hex values.

## Core palette

| Token | Hex | Use |
|---|---|---|
| `paper` | `#EDE7D8` | Content slide background |
| `card` | `#F4F0E6` | Cards, subtitle boxes, chips, cream text on dark |
| `ink` | `#121212` | Text, every border, hard shadows, dark slide background |
| `yellow` | `#FFD500` | Title boxes, card header strips, highlights, outlined numbers |
| `orange` | `#FF4B1F` | Warning/“key” header strips, bottom bars, accent shadows, SHIP step |
| `panel` | `#1C1C1A` | Top-left label plate on dark slides |
| `line-dark` | `#2E2D2A` / `#2A2926` | Faint lines and decorative frames on dark slides |

## Text tones

| Token | Hex | Where |
|---|---|---|
| `text` | `#121212` | Everything on paper/card/yellow/orange |
| `text-soft` | `#4A463E` | Secondary text on cards (roles, descriptions) |
| `label` | `#6E6A60` | Top-right label + footer (mono) |
| `on-dark` | `#F4F0E6` | Headings on dark slides |
| `on-dark-soft` | `#D8D2C2` / `#A39F94` | Sub lines on dark slides |
| `outcome-label` | `#C73A14` | "LEARNING OUTCOME" label on cream (orange dark enough for text) |
| `divider` | `#C9C2B0` | Hairlines between rows inside cards |
| `chip-muted` | `#E2DBC9` | Neutral chips (e.g. tutorial-mode flow) |

## Rules

- Paper background for content; **ink** background for cover and lecture dividers.
- Shadows are either ink (default) or orange (to make one box pop). Never both on one box.
- Header strips rotate: yellow (default) · orange (warning / the “cost” / the important one) · ink with yellow text (the “rule” / escape hatch).
- Orange is a background color, not a text color on paper (use `#C73A14` if orange text is needed).
- Color never carries meaning alone: “×”/✓ boxes and words go with it.
