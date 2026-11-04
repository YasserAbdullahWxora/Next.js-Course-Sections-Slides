import json, re, sys, html, os

deck_dir = sys.argv[1]
out_html = sys.argv[2]

deck = json.load(open(os.path.join(deck_dir, "deck.json")))

ICONS = {
    "CheckCircle": '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/>',
    "Search": '<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>',
    "Book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
    "Users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "PaperPlane": '<line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/>',
    "Wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "Database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/>',
    "Code": '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
    "Check": '<polyline points="20 6 9 17 4 12"/>',
    "Lock": '<rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "Settings": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.6 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.6a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/>',
    "Cloud": '<path d="M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"/>',
    "Globe": '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    "Star": '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
}

def style_val(style, prop, default=None):
    m = re.search(r'(?:^|;)\s*' + prop + r'\s*:\s*([^;]+)', style)
    return m.group(1).strip() if m else default

def icon(m):
    name, style = m.group(1), m.group(2)
    color = style_val(style, "color", "#0F1430")
    w = style_val(style, "width", "40px")
    h = style_val(style, "height", "40px")
    body = ICONS.get(name, '<circle cx="12" cy="12" r="10"/>')
    return (f'<svg viewBox="0 0 24 24" style="width:{w};height:{h};flex:none" fill="none" '
            f'stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')

def shape(m):
    kind, style = m.group(1), m.group(2)
    fill = style_val(style, "background", "#0F1430")
    w = style_val(style, "width", "48px")
    h = style_val(style, "height", "24px")
    if kind == "arrow-right":
        pts = "0,30 60,30 60,0 100,50 60,100 60,70 0,70"
    elif kind == "arrow-left":
        pts = "100,30 40,30 40,0 0,50 40,100 40,70 100,70"
    else:
        pts = "0,0 100,0 100,100 0,100"
    return (f'<svg viewBox="0 0 100 100" preserveAspectRatio="none" style="width:{w};height:{h};flex:none">'
            f'<polygon points="{pts}" fill="{fill}"/></svg>')

order = deck["order"]
if len(sys.argv) > 3:
    order = [order[int(sys.argv[3])]]
sections = []
for sid in order:
    s = open(os.path.join(deck_dir, "slides", sid + ".html"), encoding="utf-8").read()
    s = re.sub(r'<aside>.*?</aside>', '', s, flags=re.S)
    s = re.sub(r'<x-icon name="([^"]+)" style="([^"]*)"></x-icon>', icon, s)
    s = re.sub(r'<x-shape kind="([^"]+)" style="([^"]*)"></x-shape>', shape, s)
    sections.append(s)

links = "\n".join(f'<link rel="stylesheet" href="{html.escape(f["href"])}">' for f in deck["faces"].values() if "href" in f)

doc = f"""<!doctype html><html><head><meta charset="utf-8">{links}
<style>
@page {{ size: 1920px 1080px; margin: 0; }}
* {{ margin: 0; box-sizing: border-box; }}
html, body {{ background: #ffffff; }}
section {{ width: 1920px; height: 1080px; position: relative; overflow: hidden; break-after: page; font-family: 'Noto Sans', Arial, sans-serif; }}
div:not([style*="display"]) {{ display: flex; flex-direction: column; }}
h1, h2, h3, p, li {{ min-width: 0; }}
ul {{ padding-left: 1.2em; }}
svg {{ display: block; flex: none; }}
</style></head><body>
{''.join(sections)}
</body></html>"""
open(out_html, "w", encoding="utf-8").write(doc)
print("slides:", len(sections))
