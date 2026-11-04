"""slidekit: build Yehia Tech neo-brutalist Arabic slide decks for the Slides artifact type.

Usage from a deck script:

    import sys; sys.path.insert(0, '<skill>/scripts')
    from slidekit import *
    setup(series='NEXT.JS 11 DAYS / PRODUCTION-FIRST', plate='YEHIA TECH // NEXT.JS 11 DAYS',
          brand='YEHIA TECH', day='DAY 05')
    slides = [cover(...), agenda(...), divider(...), content(...), recap(...)]
    write_deck('<root>/project', 'Deck title', slides, sections)

Every helper returns an HTML string. Slide helpers (cover, divider, content, agenda, recap)
return a whole <section>; the rest return blocks to put inside content().
"""
import os, re, json, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
LOGOS = os.path.join(HERE, '..', 'assets', 'logos')

# ---------- theme tokens ----------
PAPER, CARD, INK, Y, O = '#EDE7D8', '#F4F0E6', '#121212', '#FFD500', '#FF4B1F'
PANEL, LABEL, SOFT, OUT_LABEL, HAIR = '#1C1C1A', '#6E6A60', '#A39F94', '#C73A14', '#C9C2B0'
MONO = "font-family:'Space Mono', 'Courier New', monospace"
ARABIC = "font-family:'IBM Plex Sans Arabic', Tahoma, sans-serif"
FACES = {
    "ibm-plex-sans-arabic": {"family": "IBM Plex Sans Arabic", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap"},
    "space-mono": {"family": "Space Mono", "href": "https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap"},
}

# ---------- RTL ----------
AR = lambda t: '&#8235;' + t + '&#8236;'   # wrap EVERY Arabic text run
RLM = '&#8207;'                            # put after " · " before a second English item

# ---------- deck labels (set once per deck) ----------
CFG = {'series': 'NEXT.JS 11 DAYS / PRODUCTION-FIRST', 'plate': 'YEHIA TECH // NEXT.JS 11 DAYS',
       'brand': 'YEHIA TECH', 'day': 'DAY 01', 'unit': 'LECTURE', 'unit_short': 'L'}

def setup(**kw):
    """series: top-right label on content slides. plate: top-left plate on dark slides.
    brand: footer-left. day: e.g. 'DAY 05' (footer + dark tag). unit: 'LECTURE' / 'LESSON' / 'PART'."""
    CFG.update(kw)

def tag(suffix):
    return f"{CFG['day']} · {suffix}"

# ---------- logos ----------
def logo(slug, color, label, size=56):
    """Inline Simple Icons logo from assets/logos/<slug>.svg (see reference/logos.md for colors)."""
    d = re.search(r'<path d="([^"]+)"', open(os.path.join(LOGOS, slug + '.svg')).read()).group(1)
    return (f'<svg aria-label="{label} logo" width="24" height="24" viewBox="0 0 24 24" '
            f'style="width:{size}px;height:{size}px"><path fill="{color}" d="{d}"/></svg>')

# ---------- chrome ----------
def _top():
    return f'<p style="position:absolute;right:96px;top:40px;width:1100px;text-align:right;{MONO};font-size:24px;letter-spacing:2px;color:{LABEL}">{CFG["series"]}</p>'

def _foot(t):
    return (f'<p style="position:absolute;left:96px;bottom:40px;width:500px;{MONO};font-size:24px;letter-spacing:2px;color:{LABEL}">{CFG["brand"]}</p>\n'
            f'<p style="position:absolute;right:96px;bottom:40px;width:600px;text-align:right;{MONO};font-size:24px;letter-spacing:2px;color:{LABEL}">{t}</p>')

def _plate():
    return f'<div style="position:absolute;left:58px;top:32px;width:860px;background:{PANEL};border-left:8px solid {Y};padding:18px 36px"><p style="{MONO};font-size:26px;font-weight:700;letter-spacing:6px;color:{Y}">{CFG["plate"]}</p></div>'

FRAME = '<div style="position:absolute;left:1560px;top:880px;width:360px;height:200px;border:3px solid #2A2926"></div>'

def _notes(n):
    return f'<aside>{n}</aside>\n' if n else ''

# ---------- slides ----------
def content(sid, body, foot_tag, notes='', gap=34):
    """Paper content slide. body = blocks joined with '\\n'. foot_tag e.g. tag('L39')."""
    return (f'<section id="{sid}" data-transition="fade" style="background:{PAPER};color:{INK};{ARABIC};padding:110px 128px 130px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:{gap}px">\n'
            + _top() + '\n' + body + '\n' + _foot(foot_tag) + '\n' + _notes(notes) + '</section>\n')

def divider(sid, n, topic, line1, line2, en, outcome, notes=''):
    """Dark lecture divider. n='39', topic='TAILWIND', two hook lines (line2 yellow), English subtitle, outcome sentence."""
    return f'''<section id="{sid}" data-transition="fade" style="background:{INK};color:{CARD};{ARABIC};padding:128px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:28px">
{_plate()}
<p style="position:absolute;right:96px;top:48px;width:500px;text-align:right;{MONO};font-size:28px;letter-spacing:4px;color:{CARD}">{tag(CFG['unit_short'] + n)}</p>
<p style="{MONO};font-size:30px;font-weight:700;letter-spacing:6px;color:{INK};background:{Y};padding:8px 28px">{CFG['unit']} {n} / {topic}</p>
<h1 style="font-size:112px;font-weight:700;line-height:1.2;color:{CARD};text-align:center">{AR(line1)}</h1>
<h1 style="font-size:112px;font-weight:700;line-height:1.2;color:{Y};text-align:center">{AR(line2)}</h1>
<p style="{MONO};font-size:30px;color:{SOFT};text-align:center">{en}</p>
<div style="width:1100px;display:flex;flex-direction:column;align-items:center;gap:8px;background:{CARD};border:4px solid {CARD};box-shadow:12px 12px 0px {O};padding:24px 40px">
<p style="font-size:28px;font-weight:700;color:{OUT_LABEL};text-align:center">{AR('هتتعلم إيه؟')}</p>
<p style="font-size:32px;font-weight:700;line-height:1.45;color:{INK};text-align:center">{AR(outcome)}</p>
</div>
{FRAME}
{_notes(notes)}</section>
'''

NODES = ('<svg aria-label="Network of nodes flowing from an idea to production" width="760" height="440" viewBox="0 0 760 440" style="position:absolute;left:120px;top:250px;width:760px;height:440px">'
         '<g stroke="#2E2D2A" stroke-width="3"><line x1="260" y1="20" x2="700" y2="20"/><line x1="340" y1="60" x2="760" y2="60"/><line x1="300" y1="100" x2="640" y2="100"/><line x1="420" y1="150" x2="760" y2="150"/></g>'
         '<g stroke="#6B675E" stroke-width="4"><line x1="80" y1="80" x2="276" y2="146"/><line x1="80" y1="220" x2="276" y2="146"/><line x1="80" y1="356" x2="276" y2="296"/><line x1="276" y1="146" x2="276" y2="296"/><line x1="276" y1="146" x2="486" y2="64"/><line x1="276" y1="146" x2="486" y2="226"/><line x1="276" y1="296" x2="486" y2="226"/><line x1="276" y1="296" x2="682" y2="330"/><line x1="486" y1="64" x2="486" y2="226"/><line x1="486" y1="64" x2="682" y2="134"/><line x1="486" y1="226" x2="682" y2="134"/><line x1="486" y1="226" x2="682" y2="330"/></g>'
         '<g fill="#121212" stroke="#A39F94" stroke-width="5"><circle cx="80" cy="80" r="17"/><circle cx="80" cy="220" r="17"/><circle cx="80" cy="356" r="17"/><circle cx="276" cy="146" r="17"/><circle cx="276" cy="296" r="17"/><circle cx="486" cy="64" r="17"/><circle cx="682" cy="134" r="17"/><circle cx="682" cy="330" r="17"/></g>'
         '<circle cx="486" cy="226" r="46" fill="#FFD500"/></svg>')

def cover(kicker, line1, line2, summary, chips, notes='', center_logo=('nextdotjs', INK), line1_size=150,
          left_label='IDEA', right_label='PRODUCTION'):
    """Dark cover. kicker: 'DAY 05 · DESIGN SYSTEM' (mono). line1 cream / line2 yellow (Arabic hooks).
    summary: grey line (e.g. 'ملخص اليوم الخامس'). chips: 3 mono words read right-to-left (first on the right).
    line1_size: 150 for short lines, ~104-120 for long ones. center_logo=None hides the logo on the yellow node."""
    lg = ''
    if center_logo:
        lg = logo(center_logo[0], center_logo[1], center_logo[0], 64).replace('style="', 'style="position:absolute;left:574px;top:444px;', 1)
    fills = [(INK, CARD, '4px solid #D8D2C2', '14px 40px'), (INK, Y, 'none', '18px 44px'), (CARD, O, 'none', '18px 44px')]
    parts = []
    for i, c in enumerate(chips):
        fg, bg, bd, pad = fills[min(i, 2)]
        b = f'border:{bd};' if bd != 'none' else ''
        parts.append(f'<p style="{MONO};font-size:36px;font-weight:700;color:{fg};background:{bg};{b}padding:{pad}">{c}</p>')
    arrow = f'\n<p style="{MONO};font-size:40px;font-weight:700;color:{Y}">←</p>\n'
    return f'''<section id="cover" data-transition="fade" style="background:{INK};color:{CARD};{ARABIC};padding:128px 128px 120px;display:flex;flex-direction:column;justify-content:end;align-items:center">
{NODES}
{lg}
<p style="position:absolute;left:140px;top:640px;width:120px;text-align:center;{MONO};font-size:24px;font-weight:700;color:{Y}">{left_label}</p>
<p style="position:absolute;left:712px;top:618px;width:180px;text-align:center;{MONO};font-size:24px;font-weight:700;color:{O}">{right_label}</p>
{_plate()}
<p style="position:absolute;right:96px;top:48px;width:400px;text-align:right;{MONO};font-size:28px;letter-spacing:4px;color:{CARD}">{CFG['day']}</p>
<div style="position:absolute;right:128px;top:220px;width:960px;display:flex;flex-direction:column;align-items:end;gap:8px">
<p style="{MONO};font-size:28px;letter-spacing:8px;color:{Y};text-align:right">{kicker}</p>
<h1 style="font-size:{line1_size}px;font-weight:700;line-height:1.1;color:{CARD};text-align:right">{AR(line1)}</h1>
<h1 style="font-size:116px;font-weight:700;line-height:1.15;color:{Y};text-align:right">{AR(line2)}</h1>
<p style="font-size:56px;font-weight:700;color:#D8D2C2;text-align:right">{AR(summary)}</p>
</div>
<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:28px">
{arrow.join(parts)}
</div>
{FRAME}
{_notes(notes)}</section>
'''

def agenda_card(n, ar, en, hdr=Y):
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:{CARD};border:4px solid {INK};box-shadow:8px 8px 0px {INK}">'
            f'<p style="{MONO};font-size:38px;font-weight:700;text-align:center;background:{hdr};border-bottom:4px solid {INK};padding:6px">{CFG["unit"]} {n}</p>'
            f'<div style="display:flex;flex-direction:column;gap:8px;padding:16px 22px"><p style="font-size:30px;font-weight:700;text-align:right">{AR(ar)}</p>'
            f'<p style="{MONO};font-size:24px;color:{LABEL};text-align:right">{en}</p></div></div>')

def agenda(heading, subtitle, lectures, bottom='', notes='', per_row=4):
    """lectures = [(n, arabic_title, english_title), ...] in order; first card sits on the right.
    Rows of per_row (3-4 fit; 5 needs short titles). Header strips alternate yellow / orange."""
    cards = [agenda_card(n, ar, en, Y if i % 2 == 0 else O) for i, (n, ar, en) in enumerate(lectures)]
    rows = [row2(*cards[i:i + per_row], gap=26) for i in range(0, len(cards), per_row)]
    body = h2(heading, 80) + '\n' + sub_box(subtitle) + '\n' + '\n'.join(rows)
    if bottom:
        body += '\n' + bar(bottom, Y)
    return content('agenda', body, tag('AGENDA'), notes, 30)

def takeaway(n, t, hl=False):
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:{CARD};border:4px solid {INK};box-shadow:8px 8px 0px {INK}">'
            f'<p style="{MONO};font-size:30px;font-weight:700;text-align:center;background:{O if hl else Y};border-bottom:4px solid {INK};padding:8px">{n}</p>'
            f'<p style="font-size:30px;font-weight:700;line-height:1.4;text-align:right;padding:18px 22px">{AR(t)}</p></div>')

def next_strip(cur, cur_ar, nxt, nxt_ar):
    """Done box (right) → orange arrow → next box (left)."""
    return ('<div style="display:flex;flex-direction:row-reverse;align-items:center">\n'
            f'<div style="display:flex;flex-direction:row-reverse;align-items:center;background:{CARD};border:4px solid {INK};box-shadow:8px 8px 0px {INK}">'
            f'<div style="display:flex;align-items:center;justify-content:center;width:110px;height:130px;background:{Y};border-left:4px solid {INK}"><x-icon name="CheckCircle" style="color:{INK};width:64px;height:64px"></x-icon></div>'
            f'<div style="display:flex;flex-direction:column;align-items:center;padding:12px 40px"><p style="{MONO};font-size:44px;font-weight:700">{cur}</p><p style="font-size:28px;font-weight:700">{AR(cur_ar)}</p></div></div>\n'
            f'<x-shape kind="arrow-left" style="background:{O};border:4px solid {INK};width:220px;height:104px"></x-shape>\n'
            f'<div style="display:flex;flex-direction:column;align-items:center;background:{INK};border:4px solid {INK};box-shadow:8px 8px 0px {O};padding:14px 52px"><p style="{MONO};font-size:44px;font-weight:700;color:{Y}">{nxt}</p><p style="font-size:28px;font-weight:700;color:{CARD}">{AR(nxt_ar)}</p></div>\n</div>')

def quiz_chip(url, label='اختبر نفسك'):
    """Yellow linked chip for the day's quiz. Shown text = url without https://."""
    shown = re.sub(r'^https?://', '', url)
    return (f'<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:20px;background:{Y};border:4px solid {INK};box-shadow:8px 8px 0px {INK};padding:14px 30px">'
            f'<p style="font-size:30px;font-weight:700">{AR(label)}</p><x-icon name="CheckCircle" style="color:{INK};width:44px;height:44px"></x-icon>'
            f'<p style="{MONO};font-size:26px;font-weight:700"><a href="{url}"><span style="color:{INK}">{shown}</span></a></p></div>')

def recap(sid, heading, takeaways, cur, cur_ar, nxt, nxt_ar, line='', quiz='', notes=''):
    """takeaways = 3-4 short Arabic lines (the last one orange). line = one closing sentence.
    quiz = quiz URL or ''. With a quiz the closing line turns cream so the yellow chip stands out."""
    tks = [takeaway(f'{i + 1:02d}', t, i == len(takeaways) - 1) for i, t in enumerate(takeaways)]
    body = h2(heading, 84) + '\n' + row2(*tks, gap=26) + '\n' + next_strip(cur, cur_ar, nxt, nxt_ar)
    if line:
        body += '\n' + (soft_bar(line) if quiz else bar(line, Y))
    if quiz:
        body += '\n' + quiz_chip(quiz)
    return content(sid, body, tag('RECAP'), notes, 32 if quiz else 36)

# ---------- blocks ----------
def title_box(t, size=64):
    """Yellow English mono title (main title of a core slide). ≤ ~22 characters."""
    return f'<p style="{MONO};font-size:{size}px;font-weight:700;line-height:1.15;background:{Y};border:4px solid {INK};box-shadow:12px 12px 0px {INK};padding:6px 44px">{t}</p>'

def h2(t, size=76):
    return f'<h2 style="font-size:{size}px;font-weight:700;line-height:1.1;text-align:center">{AR(t)}</h2>'

def sub(t):
    return f'<p style="font-size:34px;font-weight:700;text-align:center">{AR(t)}</p>'

def sub_box(t):
    return f'<p style="font-size:34px;font-weight:700;text-align:center;background:{CARD};border:4px solid {INK};box-shadow:10px 10px 0px {O};padding:12px 40px">{AR(t)}</p>'

def bar(t, bg=O):
    """Bottom bar: one closing line. bg O (orange) or Y (yellow)."""
    return f'<p style="font-size:32px;font-weight:700;text-align:center;background:{bg};border:4px solid {INK};box-shadow:10px 10px 0px {INK};padding:12px 44px">{AR(t)}</p>'

def soft_bar(t):
    return f'<p style="font-size:32px;font-weight:700;text-align:center;background:{CARD};border:4px solid {INK};box-shadow:10px 10px 0px {O};padding:12px 44px">{AR(t)}</p>'

def card(head_en, head_ar, text, hdr=Y, dark=False, mono_line=''):
    """Card with a header strip: English mono label (left) + Arabic label (right), Arabic body,
    optional mono_line (code/value) under it. hdr Y / O, or INK with dark=True."""
    hc = f'color:{Y}' if dark else ''
    ac = f'color:{CARD}' if dark else ''
    ar = f'<p style="font-size:28px;font-weight:700;{ac}">{AR(head_ar)}</p>' if head_ar else ''
    ml = f'<p style="{MONO};font-size:24px;font-weight:700;color:{LABEL};text-align:right;padding:0px 26px 18px;white-space:nowrap">{mono_line}</p>' if mono_line else ''
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:{CARD};border:4px solid {INK};box-shadow:8px 8px 0px {INK}">\n'
            f'<div style="display:flex;flex-direction:row-reverse;align-items:center;justify-content:space-between;background:{hdr};border-bottom:4px solid {INK};padding:12px 22px"><p style="{MONO};font-size:30px;font-weight:700;{hc}">{head_en}</p>{ar}</div>\n'
            f'<p style="font-size:28px;font-weight:700;line-height:1.45;text-align:right;padding:18px 26px 10px">{AR(text)}</p>\n{ml}</div>')

def tile(head, ar, bg=Y, icon='', dark=False):
    """Centered tile: optional icon/logo, mono head, Arabic line. Use in flow() or row2()."""
    c = CARD if dark else INK
    b = INK if dark else bg
    return (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:8px;background:{b};border:4px solid {INK};box-shadow:8px 8px 0px {INK};padding:18px 12px">'
            + icon +
            f'<p style="{MONO};font-size:28px;font-weight:700;color:{Y if dark else INK};white-space:nowrap">{head}</p>'
            f'<p style="font-size:26px;font-weight:700;text-align:center;color:{c}">{AR(ar)}</p></div>')

ARROW = f'<x-shape kind="arrow-left" style="background:{INK};width:48px;height:24px"></x-shape>'

def flow(tiles):
    """Process read right-to-left: tiles[0] on the right, arrows point left."""
    return ('<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:16px;align-self:stretch">\n'
            + ARROW.join(tiles) + '\n</div>')

def row2(*items, gap=34):
    """Horizontal row, first item on the right."""
    return f'<div style="display:flex;flex-direction:row-reverse;gap:{gap}px;align-self:stretch">\n' + '\n'.join(items) + '\n</div>'

def col(*items, flex=1, gap=20):
    return f'<div style="flex:{flex};display:flex;flex-direction:column;gap:{gap}px">' + ''.join(items) + '</div>'

def gate(head, ar, icon='Lock'):
    """Dark center box with an icon (for 'thing in the middle' diagrams). icon must be one build_pdf knows."""
    return (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;background:{INK};border:4px solid {INK};box-shadow:8px 8px 0px {O};padding:36px 16px">'
            f'<x-icon name="{icon}" style="color:{Y};width:60px;height:60px"></x-icon><p style="{MONO};font-size:32px;font-weight:700;color:{Y}">{head}</p>'
            f'<p style="font-size:26px;font-weight:700;color:{CARD};text-align:center">{AR(ar)}</p></div>')

def diagram(*parts):
    """Free row of tiles / cols / gates with ARROW between them (pass ARROW yourself), right-to-left."""
    return '<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:18px;align-self:stretch">' + ''.join(parts) + '</div>'

def code(title, lines, flex=1, size=26):
    """Dark terminal/code window. lines = [(text, highlighted_bool), ...]. Escapes < > & and keeps indentation.
    Keep lines ≤ ~60 chars at 26px (≤ ~70 at 24px) or they overflow."""
    out = []
    for ln, hl in lines:
        if '&lt;' not in ln:
            ln = ln.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        n = len(ln) - len(ln.lstrip(' '))
        ln = '&#160;' * n + ln[n:]
        if ln == '':
            out.append(f'<p style="{MONO};font-size:20px;line-height:1.0;color:{INK}">.</p>')
        elif hl:
            out.append(f'<p style="{MONO};font-size:{size}px;line-height:1.5;color:{Y};border-left:6px solid {Y};padding:0px 0px 0px 14px;white-space:nowrap">{ln}</p>')
        else:
            out.append(f'<p style="{MONO};font-size:{size}px;line-height:1.5;color:{CARD};padding:0px 0px 0px 20px;white-space:nowrap">{ln}</p>')
    fx = f'flex:{flex};' if flex else ''
    return (f'<div style="{fx}display:flex;flex-direction:column;gap:4px;background:{INK};border:4px solid {INK};box-shadow:10px 10px 0px {O};padding:22px 28px">'
            f'<div style="display:flex;align-items:center;gap:12px;padding:0px 0px 10px"><div style="width:20px;height:20px;background:{O}"></div><div style="width:20px;height:20px;background:{Y}"></div><div style="width:20px;height:20px;background:{CARD}"></div>'
            f'<p style="{MONO};font-size:24px;color:{SOFT};padding:0px 0px 0px 10px">{title}</p></div>' + ''.join(out) + '</div>')

def rrow(p, d, hl=False, url='', last=False):
    bg = Y if hl else CARD
    b = '' if last else f'border-bottom:2px solid {HAIR};'
    if re.search('[\u0600-\u06FF]', url):
        url = AR(url)
    u = f'<p style="{MONO};font-size:26px;font-weight:700;color:{OUT_LABEL};white-space:nowrap">{url}</p>' if url else ''
    return (f'<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:22px;{b}padding:12px 0px">'
            f'<p style="{MONO};font-size:26px;font-weight:700;background:{bg};border:3px solid {INK};padding:4px 14px;white-space:nowrap">{p}</p>'
            f'<p style="flex:1;font-size:26px;font-weight:700;text-align:right">{AR(d)}</p>{u}</div>')

def tree(rows, flex=1):
    """File/route list. rows = [(path, arabic_desc, highlighted, url_or_''), ...]."""
    inner = ''.join(rrow(*r, last=(i == len(rows) - 1)) for i, r in enumerate(rows))
    return f'<div style="flex:{flex};display:flex;flex-direction:column;background:{CARD};border:4px solid {INK};box-shadow:10px 10px 0px {INK};padding:8px 28px">{inner}</div>'

def _row(t, last=False):
    b = '' if last else f'border-bottom:2px solid {HAIR};'
    return f'<p style="font-size:30px;font-weight:700;text-align:right;{b}padding:0px 0px 10px">{AR(t)}</p>'

def panel(head, ok, rows):
    """Good (ok=True, yellow + check) / bad (ok=False, orange + ×) panel with Arabic rows."""
    hdr = Y if ok else O
    mark = (f'<div style="display:flex;align-items:center;justify-content:center;width:56px;height:56px;background:{INK}"><x-icon name="Check" style="color:{Y};width:40px;height:40px"></x-icon></div>' if ok else
            f'<p style="{MONO};font-size:40px;font-weight:700;line-height:1.0;background:{CARD};border:3px solid {INK};padding:0px 14px">×</p>')
    inner = '\n'.join(_row(t, i == len(rows) - 1) for i, t in enumerate(rows))
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:{CARD};border:4px solid {INK};box-shadow:10px 10px 0px {INK}">\n'
            f'<div style="display:flex;flex-direction:row-reverse;align-items:center;justify-content:space-between;background:{hdr};border-bottom:4px solid {INK};padding:14px 24px"><h3 style="font-size:40px;font-weight:700">{AR(head)}</h3>{mark}</div>\n'
            f'<div style="display:flex;flex-direction:column;gap:12px;padding:24px 32px">\n{inner}\n</div>\n</div>')

def step(n, ar, mono='', hl=False):
    """Numbered step row (stack several in col()). hl=True for the ship/important step."""
    bg = O if hl else Y
    m = f'<p style="{MONO};font-size:24px;font-weight:700;color:{LABEL};padding:0px 0px 0px 20px;white-space:nowrap">{mono}</p>' if mono else ''
    return (f'<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:20px;background:{CARD};border:4px solid {INK};box-shadow:6px 6px 0px {INK}">'
            f'<p style="{MONO};font-size:28px;font-weight:700;background:{bg};border-left:4px solid {INK};padding:12px 16px">{n}</p>'
            f'<p style="flex:1;font-size:28px;font-weight:700;text-align:right">{AR(ar)}</p>{m}</div>')

def plus(sym='+'):
    return f'<p style="{MONO};font-size:56px;font-weight:700">{sym}</p>'

# ---------- write ----------
def write_deck(project_dir, title, slides, sections):
    """slides: list of <section> strings in order. sections: {key: (description, start_slide_id)}.
    Writes project/deck.json + project/slides/<id>.html. Returns the order."""
    os.makedirs(os.path.join(project_dir, 'slides'), exist_ok=True)
    order = []
    for s in slides:
        sid = re.search(r'<section id="([^"]+)"', s).group(1)
        assert sid not in order, 'duplicate slide id ' + sid
        order.append(sid)
        open(os.path.join(project_dir, 'slides', sid + '.html'), 'w', encoding='utf-8').write(s)
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    deck = {"v": 4, "createdOnFiles": {"v": 1, "at": now}, "lists": "css", "title": title, "order": order,
            "sections": {k: {"description": d, "start": st} for k, (d, st) in sections.items()},
            "faces": FACES, "designSystems": []}
    json.dump(deck, open(os.path.join(project_dir, 'deck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    return order

def lint(project_dir):
    """Print visible-text problems: «و» glued to English, Arabic text outside RTL marks."""
    probs = []
    for f in sorted(os.listdir(os.path.join(project_dir, 'slides'))):
        s = open(os.path.join(project_dir, 'slides', f), encoding='utf-8').read()
        s = re.sub(r'<aside>.*?</aside>', '', s, flags=re.S)
        for m in re.finditer(r'.{0,25}[ ;‫]و[A-Za-z].{0,15}', s):
            probs.append(f'{f}: glued و → {m.group(0)}')
        for m in re.finditer(r'>([^<>]*[؀-ۿ][^<>]*)<', s):
            t = m.group(1)
            if not t.startswith('&#8235;') and '‫' not in t:
                probs.append(f'{f}: Arabic without RTL marks → {t[:40]}')
    print('\n'.join(probs) if probs else 'lint: ok')
    return probs
