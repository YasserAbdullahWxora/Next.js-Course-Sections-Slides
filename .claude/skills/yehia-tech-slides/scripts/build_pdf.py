import json, re, sys, html, os

deck_dir = sys.argv[1]
out_html = sys.argv[2]

deck = json.load(open(os.path.join(deck_dir, "deck.json")))

ICONS = {
    "Chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "Lightning": '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
    "Lightbulb": '<path d="M9 18h6"/><path d="M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>',
    "Home": '<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
    "Key": '<circle cx="7.5" cy="15.5" r="5.5"/><path d="M21 2l-9.6 9.6"/><path d="M15.5 7.5l3 3L22 7l-3-3"/>',
    "Play": '<polygon points="5 3 19 12 5 21 5 3"/>',
    "Warning": '<path d="M10.3 3.9L1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/>',
    "Link": '<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',
    "Clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "Tool": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
    "GraduationCap": '<path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
    "Activity": '<polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>',
    "Chart": '<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/>',
    "ThumbsUp": '<path d="M7 10v12"/><path d="M15 5.9L14 10h5.8a2 2 0 0 1 2 2.3l-1.4 8A2 2 0 0 1 18.4 22H7V10l4-8a3 3 0 0 1 4 3.9z"/>',
    "Verified": '<path d="M12 2l2.4 1.8 3-.2.9 2.9 2.5 1.7-1 2.8 1 2.8-2.5 1.7-.9 2.9-3-.2L12 22l-2.4-1.8-3 .2-.9-2.9-2.5-1.7 1-2.8-1-2.8 2.5-1.7.9-2.9 3 .2z"/><polyline points="9 12 11 14 15 10"/>',
    "Trust": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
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
