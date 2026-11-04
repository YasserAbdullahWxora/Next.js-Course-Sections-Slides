import os, re, sys, json

LD = sys.argv[1]          # Design System/logos
OUT = sys.argv[2]         # .../day2/project
TPL = sys.argv[3]         # Day 1 slides folder (cover template)
os.makedirs(os.path.join(OUT, 'slides'), exist_ok=True)

MONO = "font-family:'Space Mono', 'Courier New', monospace"
AR = lambda t: '&#8235;' + t + '&#8236;'
RLM = '&#8207;'

def path(slug):
    return re.search(r'<path d="([^"]+)"', open(os.path.join(LD, slug + '.svg')).read()).group(1)

def logo(slug, color, label, size=56):
    return (f'<svg aria-label="{label} logo" width="24" height="24" viewBox="0 0 24 24" '
            f'style="width:{size}px;height:{size}px"><path fill="{color}" d="{path(slug)}"/></svg>')

def top():
    return f'<p style="position:absolute;right:96px;top:40px;width:1100px;text-align:right;{MONO};font-size:24px;letter-spacing:2px;color:#6E6A60">NEXT.JS 11 DAYS / PRODUCTION-FIRST</p>'

def foot(tag):
    return (f'<p style="position:absolute;left:96px;bottom:40px;width:500px;{MONO};font-size:24px;letter-spacing:2px;color:#6E6A60">YEHIA TECH</p>\n'
            f'<p style="position:absolute;right:96px;bottom:40px;width:600px;text-align:right;{MONO};font-size:24px;letter-spacing:2px;color:#6E6A60">{tag}</p>')

def content(sid, body, tag, notes, gap=34):
    return (f'<section id="{sid}" data-transition="fade" style="background:#EDE7D8;color:#121212;font-family:\'IBM Plex Sans Arabic\', Tahoma, sans-serif;padding:110px 128px 130px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:{gap}px">\n'
            + top() + '\n' + body + '\n' + foot(tag) + f'\n<aside>{notes}</aside>\n</section>\n')

def title_box(t, size=64):
    return f'<p style="{MONO};font-size:{size}px;font-weight:700;line-height:1.15;background:#FFD500;border:4px solid #121212;box-shadow:12px 12px 0px #121212;padding:6px 44px">{t}</p>'

def h2(t, size=76):
    return f'<h2 style="font-size:{size}px;font-weight:700;line-height:1.1;text-align:center">{AR(t)}</h2>'

def sub(t):
    return f'<p style="font-size:34px;font-weight:700;text-align:center">{AR(t)}</p>'

def sub_box(t):
    return f'<p style="font-size:34px;font-weight:700;text-align:center;background:#F4F0E6;border:4px solid #121212;box-shadow:10px 10px 0px #FF4B1F;padding:12px 40px">{AR(t)}</p>'

def bar(t, bg='#FF4B1F'):
    return f'<p style="font-size:32px;font-weight:700;text-align:center;background:{bg};border:4px solid #121212;box-shadow:10px 10px 0px #121212;padding:12px 44px">{AR(t)}</p>'

def card(head_en, head_ar, text, hdr='#FFD500', dark=False, mono_line=''):
    hc = 'color:#FFD500' if dark else ''
    ac = 'color:#F4F0E6' if dark else ''
    ar = f'<p style="font-size:28px;font-weight:700;{ac}">{AR(head_ar)}</p>' if head_ar else ''
    ml = f'<p style="{MONO};font-size:24px;font-weight:700;color:#6E6A60;text-align:right;padding:0px 26px 18px;white-space:nowrap">{mono_line}</p>' if mono_line else ''
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">\n'
            f'<div style="display:flex;flex-direction:row-reverse;align-items:center;justify-content:space-between;background:{hdr};border-bottom:4px solid #121212;padding:12px 22px"><p style="{MONO};font-size:30px;font-weight:700;{hc}">{head_en}</p>{ar}</div>\n'
            f'<p style="font-size:28px;font-weight:700;line-height:1.45;text-align:right;padding:18px 26px 10px">{AR(text)}</p>\n{ml}</div>')

def divider(sid, n, topic, a, b, en, out, notes):
    return f'''<section id="{sid}" data-transition="fade" style="background:#121212;color:#F4F0E6;font-family:'IBM Plex Sans Arabic', Tahoma, sans-serif;padding:128px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:28px">
<div style="position:absolute;left:58px;top:32px;width:860px;background:#1C1C1A;border-left:8px solid #FFD500;padding:18px 36px"><p style="{MONO};font-size:26px;font-weight:700;letter-spacing:6px;color:#FFD500">YEHIA TECH // NEXT.JS 11 DAYS</p></div>
<p style="position:absolute;right:96px;top:48px;width:500px;text-align:right;{MONO};font-size:28px;letter-spacing:4px;color:#F4F0E6">DAY 02 · L{n}</p>
<p style="{MONO};font-size:30px;font-weight:700;letter-spacing:6px;color:#121212;background:#FFD500;padding:8px 28px">LECTURE {n} / {topic}</p>
<h1 style="font-size:112px;font-weight:700;line-height:1.2;color:#F4F0E6;text-align:center">{AR(a)}</h1>
<h1 style="font-size:112px;font-weight:700;line-height:1.2;color:#FFD500;text-align:center">{AR(b)}</h1>
<p style="{MONO};font-size:30px;color:#A39F94;text-align:center">{en}</p>
<div style="width:1100px;display:flex;flex-direction:column;align-items:center;gap:8px;background:#F4F0E6;border:4px solid #F4F0E6;box-shadow:12px 12px 0px #FF4B1F;padding:24px 40px">
<p style="font-size:28px;font-weight:700;color:#C73A14;text-align:center">{AR('هتتعلم إيه؟')}</p>
<p style="font-size:32px;font-weight:700;line-height:1.45;color:#121212;text-align:center">{AR(out)}</p>
</div>
<div style="position:absolute;left:1560px;top:880px;width:360px;height:200px;border:3px solid #2A2926"></div>
<aside>{notes}</aside>
</section>
'''

def row(t, last=False):
    b = '' if last else 'border-bottom:2px solid #C9C2B0;'
    return f'<p style="font-size:30px;font-weight:700;text-align:right;{b}padding:0px 0px 10px">{AR(t)}</p>'

def panel(head, ok, rows):
    hdr = '#FFD500' if ok else '#FF4B1F'
    mark = ('<div style="display:flex;align-items:center;justify-content:center;width:56px;height:56px;background:#121212"><x-icon name="Check" style="color:#FFD500;width:40px;height:40px"></x-icon></div>' if ok else
            f'<p style="{MONO};font-size:40px;font-weight:700;line-height:1.0;background:#F4F0E6;border:3px solid #121212;padding:0px 14px">×</p>')
    inner = '\n'.join(row(t, i == len(rows) - 1) for i, t in enumerate(rows))
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:10px 10px 0px #121212">\n'
            f'<div style="display:flex;flex-direction:row-reverse;align-items:center;justify-content:space-between;background:{hdr};border-bottom:4px solid #121212;padding:14px 24px"><h3 style="font-size:40px;font-weight:700">{AR(head)}</h3>{mark}</div>\n'
            f'<div style="display:flex;flex-direction:column;gap:12px;padding:24px 32px">\n{inner}\n</div>\n</div>')

def step(n, ar, mono='', hl=False):
    bg = '#FF4B1F' if hl else '#FFD500'
    m = f'<p style="{MONO};font-size:24px;font-weight:700;color:#6E6A60;padding:0px 0px 0px 20px;white-space:nowrap">{mono}</p>' if mono else ''
    return (f'<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:20px;background:#F4F0E6;border:4px solid #121212;box-shadow:6px 6px 0px #121212">'
            f'<p style="{MONO};font-size:28px;font-weight:700;background:{bg};border-left:4px solid #121212;padding:12px 16px">{n}</p>'
            f'<p style="flex:1;font-size:28px;font-weight:700;text-align:right">{AR(ar)}</p>{m}</div>')

ARROW = '<x-shape kind="arrow-left" style="background:#121212;width:48px;height:24px"></x-shape>'

def tile(head, ar, bg='#FFD500', icon='', dark=False):
    c = '#F4F0E6' if dark else '#121212'
    b = '#121212' if dark else bg
    return (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:8px;background:{b};border:4px solid #121212;box-shadow:8px 8px 0px #121212;padding:18px 12px">'
            + icon +
            f'<p style="{MONO};font-size:28px;font-weight:700;color:{"#FFD500" if dark else "#121212"};white-space:nowrap">{head}</p>'
            f'<p style="font-size:26px;font-weight:700;text-align:center;color:{c}">{AR(ar)}</p></div>')

def flow(tiles):
    return ('<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:16px;align-self:stretch">\n'
            + ARROW.join(tiles) + '\n</div>')

S = {}
CF = lambda s=56: logo('cloudflare', '#F38020', 'Cloudflare', s)
DO = lambda s=56: logo('digitalocean', '#0080FF', 'DigitalOcean', s)
GD = lambda s=56: logo('godaddy', '#1BDBDB', 'GoDaddy', s)

# ---------- cover ----------
cover = open(os.path.join(TPL, 'cover.html'), encoding='utf-8').read()
cover = cover.replace('>DAY 01<', '>DAY 02<')
cover = cover.replace('>DAY 01 · FIRST DEPLOY<', '>DAY 02 · DOMAIN + HTTPS<')
cover = cover.replace(AR('أول Deploy'), AR('wazifa.app'))
cover = cover.replace(AR('قبل أي Feature'), AR('بدل لينك DigitalOcean'))
cover = cover.replace(AR('ملخص اليوم الأول'), AR('ملخص اليوم التاني'))
cover = re.sub(r'<div style="display:flex;align-items:center;gap:28px">.*?</div>\n',
    '<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:28px">\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#121212;background:#F4F0E6;border:4px solid #D8D2C2;padding:14px 40px">DOMAIN</p>\n'
    f'<p style="{MONO};font-size:40px;font-weight:700;color:#FFD500">←</p>\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#121212;background:#FFD500;padding:18px 44px">DNS</p>\n'
    f'<p style="{MONO};font-size:40px;font-weight:700;color:#FFD500">←</p>\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#F4F0E6;background:#FF4B1F;padding:18px 44px">HTTPS</p>\n</div>\n', cover, count=1, flags=re.S)
cover = re.sub(r'<aside>.*?</aside>', '<aside>اليوم التاني: نشتري Domain حقيقي اسمه wazifa.app، نفهم الـ DNS Records، نحط Cloudflare قدّام الموقع، ونربط الـ Domain بالـ App اللي على DigitalOcean، وفي الآخر يشتغل بـ HTTPS. كل ده والكود زي ما هو.</aside>', cover, flags=re.S)
S['cover'] = cover

# ---------- agenda ----------
def ag(n, ar, en, hdr):
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:40px;font-weight:700;text-align:center;background:{hdr};border-bottom:4px solid #121212;padding:6px">LECTURE {n}</p>'
            f'<div style="display:flex;flex-direction:column;gap:8px;padding:16px 22px"><p style="font-size:30px;font-weight:700;text-align:right">{AR(ar)}</p>'
            f'<p style="{MONO};font-size:24px;color:#6E6A60;text-align:right">{en}</p></div></div>')
agrow = lambda a, b, c: f'<div style="display:flex;flex-direction:row-reverse;gap:26px;align-self:stretch">{a}{b}{c}</div>'
agenda = (h2('النهارده الموقع ياخد اسمه', 80) + '\n' +
          sub_box('6 فيديوهات من غير ما نغيّر سطر في الكود') + '\n' +
          agrow(ag('12', 'يعني إيه Domain؟', 'What is a Domain', '#FFD500'),
                ag('13', 'نشتري Domain منين؟', 'Buy Domain', '#FF4B1F'),
                ag('14', 'الـ DNS Records', 'DNS Records', '#FFD500')) + '\n' +
          agrow(ag('15', 'Cloudflare قدّام الموقع', 'Cloudflare Nameservers', '#FF4B1F'),
                ag('16', 'نربط الـ Domain بـ DigitalOcean', 'Connect Domain', '#FFD500'),
                ag('17', 'HTTPS بيشتغل إزاي؟', 'HTTPS · SSL', '#FF4B1F')) + '\n' +
          bar('في الآخر: wazifa.app شغال بـ HTTPS', '#FFD500'))
S['agenda'] = content('agenda', agenda, 'DAY 02 · AGENDA', 'اليوم التاني كله Setup: نفهم الـ Domain، نشتريه من GoDaddy، نفهم الـ DNS Records، ننقل الـ Name Servers لـ Cloudflare، نربط الـ Domain بالـ App على DigitalOcean، ونفهم HTTPS. الكود نفسه مش هيتغير.', 30)

# ---------- L11: why domain first ----------
why = (h2('ليه الـ Domain قبل الكود؟') + '\n' +
       sub_box('لو الاسم متاخد، أحسن تعرف قبل ما تصرف أي فلوس') + '\n' +
       '<div style="display:flex;flex-direction:row-reverse;gap:48px;align-self:stretch">\n' +
       panel('تبني الأول', False, ['تختار اسم البراند وتبدأ تبني', 'تدوّر على الـ Domain في الآخر', 'تلاقيه متاخد، وتغيّر الاسم']) + '\n' +
       panel('تحجز الأول', True, ['تدوّر على الاسم الأول', 'تحجز الـ Domain', 'وبعدين تبني وإنت مطمّن']) +
       '\n</div>\n' + bar('محدش بيشتري حديد قبل ما يحجز الأرض'))
S['d2-why'] = content('d2-why', why, 'DAY 02 · L11', 'ناس كتير تستغرب: ليه ندخل في الـ Domain دلوقتي؟ مش المفروض يبقى في الآخر؟ لأ. ممكن تقرر اسم البراند وظيفتي، وتلاقي الـ Domain مش متاح. وإنت لسه في الأول تقدر تغيّر الاسم من غير ما تخسر فلوس. زي ما محدش بيشتري حديد وأسمنت قبل ما يعرف هيبني فين. النهارده: Domain · DNS · Name Server، ونربط wazifa.app بالـ App اللي على DigitalOcean، ونخلي الـ HTTPS شغال.', 34)

# ---------- L12 ----------
S['l12-title'] = divider('l12-title', '12', 'DOMAIN', 'google.com', 'مجرد اسم سهل لـ IP', 'What is a Domain',
    'تفهم أجزاء أي لينك، والفرق بين Root Domain · ' + RLM + 'Subdomain.',
    'الـ Domain مش حاجة موجودة على الشبكة. هو بيشاور على IP Address، أرقام صعب تحفظها. زي عنوان البيت: أسهل تقول الشارع ورقم البيت بدل رقم صندوق البريد.')
def seg(t, label, ar, bg):
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:12px">'
            f'<p style="{MONO};font-size:72px;font-weight:700;background:{bg};border:4px solid #121212;padding:4px 18px;white-space:nowrap">{t}</p>'
            f'<p style="{MONO};font-size:24px;font-weight:700;color:#6E6A60">{label}</p>'
            f'<p style="font-size:26px;font-weight:700;text-align:center">{AR(ar)}</p></div>')
url = ('<div style="display:flex;flex-direction:row;align-items:start;justify-content:center;gap:10px;align-self:stretch">' +
       seg('https://', 'PROTOCOL', 'طريقة الكلام مع السيرفر', '#F4F0E6') +
       seg('www.', 'SUBDOMAIN', 'أوضة جوه البيت', '#FF4B1F') +
       seg('wazifa', 'DOMAIN', 'اسم البيت', '#FFD500') +
       seg('.app', 'TLD', 'Top Level Domain', '#F4F0E6') + '</div>')
l12cards = ('<div style="display:flex;flex-direction:row-reverse;gap:32px;align-self:stretch">\n' +
            card('IP ADDRESS', 'بيشاور على', 'الـ Domain مش مكان. هو اسم بيشاور على IP: أربع أرقام بينها نقط.', mono_line='wazifa.app → xxx.xxx.xxx.xxx') + '\n' +
            card('SUBDOMAIN', 'أي اسم', 'www مش لازمة، والـ Root Domain بيشتغل لوحده. وممكن تعمل أي Subdomain.', '#FF4B1F', mono_line='drive.google.com · admin.wazifa.app') +
            '\n</div>')
l12 = (title_box('ANATOMY OF A URL') + '\n' + url + '\n' + l12cards)
S['l12-core'] = content('l12-core', l12, 'DAY 02 · L12', 'الـ Domain هو الاسم اللي في النص، زي google.com وnetflix.com. هو بيشاور على IP Address، أرقام في أربع أقسام بينها نقط. الـ Subdomain زي أوضة جوه البيت: www ممكن متكتبهاش وgoogle.com هيشتغل عادي، لأن فيه Rule بتخلي www تشاور على الـ Root Domain. وممكن تعمل admin أو drive أو أي اسم، وكل واحد يعيش في مكان مستقل. البروتوكول بقى غالباً HTTPS، والـ TLD زمان كان .com و.org بس، النهارده فيه .app و.ai و.co وغيرهم.', 34)

# ---------- L13 ----------
S['l13-title'] = divider('l13-title', '13', 'BUY DOMAIN', 'إنت مش بتشتري Domain…', 'إنت بتأجّره', 'Buy Domain Best Options',
    'تحجز Domain من Registrar، وتعدّي من الإضافات اللي بيحاول يبيعها لك.',
    'محدش بيملك الـ Domain. إنت بتحجز الاسم سنة أو اتنين أو تلاتة، وبتدفع تجديد كل سنة، زي الضرايب على العقار. GoDaddy وNamecheap وكلاء، بيسجّلوا بياناتك في الـ DNS.')
def prow(tld, price, note, hl=False, last=False):
    bg = '#FFD500' if hl else '#F4F0E6'
    b = '' if last else 'border-bottom:3px solid #121212;'
    return (f'<div style="display:flex;flex-direction:row-reverse;align-items:center;background:{bg};{b}">'
            f'<p style="width:300px;{MONO};font-size:28px;font-weight:700;text-align:right;padding:12px 22px;border-left:3px solid #121212">{tld}</p>'
            f'<p style="width:230px;font-size:28px;font-weight:700;text-align:center;padding:12px 10px;border-left:3px solid #121212">{AR(price)}</p>'
            f'<p style="flex:1;font-size:26px;font-weight:700;text-align:right;padding:12px 20px">{AR(note)}</p></div>')
table = ('<div style="flex:3;display:flex;flex-direction:column;border:4px solid #121212;box-shadow:10px 10px 0px #121212">' +
         f'<div style="display:flex;flex-direction:row-reverse;align-items:center;justify-content:space-between;background:#121212;padding:10px 22px"><p style="{MONO};font-size:28px;font-weight:700;color:#FFD500">GODADDY</p><p style="font-size:24px;font-weight:700;color:#A39F94">{AR("الأسعار وقت التسجيل")}</p></div>' +
         prow('wazifa.app', '938 جنيه', 'حوالي 20 دولار في السنة، وده اللي اخترناه', True) +
         prow('wazifa.info', 'جنيه واحد', 'رخيص لأن محدش هيدوّر عليه') +
         prow('wazifa.store', '46 جنيه', 'أول سنة بس، والتجديد 3,900') +
         prow('wazifa.org', '27 ألف', 'Domain متشال علشان يتباع غالي') +
         prow('wazifa.com', '75 ألف', 'في السنة، أو 2 مليون مرة واحدة', last=True) + '</div>')
nos = ('<div style="flex:2;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:10px 10px 0px #FF4B1F">' +
       f'<div style="display:flex;flex-direction:row-reverse;align-items:center;justify-content:space-between;background:#FF4B1F;border-bottom:4px solid #121212;padding:12px 22px"><h3 style="font-size:34px;font-weight:700">{AR("قول لأ")}</h3><p style="{MONO};font-size:28px;font-weight:700">UPSELL</p></div>' +
       '<div style="display:flex;flex-direction:column;gap:12px;padding:20px 26px">' +
       row('Domain Protection بيتعلّم لوحده: شيله') +
       row('Professional Email: مش من هنا') +
       row('Domain تاني «فوق البيعة»: لأ') +
       row('بياناتك لازم تبقى حقيقية', True) + '</div></div>')
l13 = (title_box('REGISTRAR') + '\n' +
       sub('GoDaddy · ' + RLM + 'Namecheap · ' + RLM + 'Cloudflare… كلهم وكلاء، محدش فيهم بيملك الـ Domain') + '\n' +
       '<div style="display:flex;flex-direction:row-reverse;gap:36px;align-self:stretch">\n' + table + '\n' + nos + '\n</div>')
S['l13-core'] = content('l13-core', l13, 'DAY 02 · L13', 'تقدر تشتري من GoDaddy أو Namecheap أو Hostinger أو Cloudflare نفسه. أنا متعود على GoDaddy. بدوّر على wazifa.app فيقولي متاح بـ 938 جنيه في السنة، حوالي 20 دولار. وظيفة .info بجنيه لأن محدش عايزه، .store رخيص أول سنة وبعدين التجديد غالي، و.com و.org أسعار ناس شايلة الـ Domain علشان تبيعه. اختار سنة بسنة علشان لو حبيت تلغي. في الـ Cart هيختار لك Full Domain Protection لوحده: شيله. وهيحاول يبيع لك Email وDomains زيادة: قول لأ. بيانات التسجيل لازم تبقى حقيقية، وإلا ممكن يوقف الـ Domain. بعد الدفع هتلاقيه Pending registration من ساعة لساعتين.', 32)

# ---------- L14 ----------
S['l14-title'] = divider('l14-title', '14', 'DNS RECORDS', 'مين يعرف إن wazifa.app', 'بيشاور على السيرفر ده؟', 'DNS Records',
    'تفهم الـ Name Server، والـ Records الأساسية: A · ' + RLM + 'CNAME · ' + RLM + 'MX · ' + RLM + 'TXT.',
    'الـ DNS Resolver بتاع شركة الإنترنت بيسأل الـ Root والـ TLD Servers: مين الـ Name Server المسؤول عن الـ Domain ده؟ وبعدين ياخد منه الـ Records.')
dns_flow = flow([tile('BROWSER', 'بيكتب wazifa.app', '#F4F0E6'),
                 tile('RESOLVER', 'بتاع شركة الإنترنت'),
                 tile('ROOT · TLD', 'مين المسؤول؟', '#F4F0E6'),
                 tile('NAME SERVER', 'عنده الـ Records', dark=True)])
def rec(t, ar, ex, hl=False):
    bg = '#FF4B1F' if hl else '#FFD500'
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:40px;font-weight:700;text-align:center;background:{bg};border-bottom:4px solid #121212;padding:4px">{t}</p>'
            f'<p style="font-size:26px;font-weight:700;line-height:1.4;text-align:right;padding:14px 20px 6px">{AR(ar)}</p>'
            f'<p style="{MONO};font-size:24px;font-weight:700;color:#6E6A60;text-align:right;padding:0px 20px 14px;white-space:nowrap">{ex}</p></div>')
recs = ('<div style="display:flex;flex-direction:row-reverse;gap:24px;align-self:stretch">' +
        rec('A', 'الـ Root Domain بيشاور على IP', '@ → IP') +
        rec('CNAME', 'Subdomain بيشاور على Domain تاني', 'www → wazifa.app', True) +
        rec('MX', 'إيميل باسم الـ Domain', 'info@wazifa.app') +
        rec('TXT', 'تثبت إنك صاحب الـ Domain', 'google-site-verify', True) + '</div>')
l14 = (title_box('DNS RECORDS') + '\n' + dns_flow + '\n' + recs + '\n' +
       bar('TTL: الـ Resolver بيعمل Cache للـ Record، فالتغيير ممكن ياخد وقت', '#FFD500'))
S['l14-core'] = content('l14-core', l14, 'DAY 02 · L14', 'الـ DNS Resolver بتقدمه شركة الإنترنت. بيروح يسأل الـ Root Name Server والـ TLD: مين صاحب الـ Name Server بتاع wazifa.app؟ في الأول كان GoDaddy. جوه الـ Name Server فيه الـ Records. الـ A Record بيخلي الـ Root Domain، اللي بيتكتب @، يشاور على IP. GoDaddy كان حاطط A Record بيودّي على صفحة Launching soon بتاعته، فمسحناه. الـ CNAME للـ Subdomain: www بتشاور على wazifa.app، وجربنا google.wazifa.app يشاور على google.com وطلع Certificate error. الـ MX للإيميل بالـ Domain بتاعك، والـ TXT بيستخدموه علشان تثبت إنك صاحب الـ Domain، زي إنك تكتب حاجة على يافطة المحل. وفيه AAAA لـ IPv6 وSRV. الـ TTL مدة الـ Cache عند الـ Resolver، علشان كده التغيير ساعات ياخد وقت.', 30)

# ---------- L15 ----------
S['l15-title'] = divider('l15-title', '15', 'CLOUDFLARE', 'كل Request', 'يعدّي على Cloudflare الأول', 'Connect Cloudflare Nameservers',
    'تنقل الـ Name Servers من GoDaddy لـ Cloudflare، وتاخد حماية مجانية.',
    'Cloudflare عنده Servers في كل حتة في العالم. بيبقى هو الـ Authoritative Name Server، وكل Request يعدّي عليه الأول. GoDaddy يفضل Registrar بس.')
cf_steps = ('<div style="flex:3;display:flex;flex-direction:column;gap:18px">' +
            step('01', 'Connect a domain واكتب wazifa.app') +
            step('02', 'اختار الـ Free Plan', '0$') +
            step('03', 'Quick scan للـ Records الموجودة') +
            step('04', 'حط الاتنين Name Servers في GoDaddy', 'My own name servers', True) +
            step('05', 'استنى لحد ما يقولك protected', '1–24h') + '</div>')
cf_free = ('<div style="flex:2;display:flex;flex-direction:column;background:#121212;border:4px solid #121212;box-shadow:10px 10px 0px #FF4B1F">' +
           f'<div style="display:flex;flex-direction:row-reverse;align-items:center;justify-content:space-between;background:#FFD500;border-bottom:4px solid #121212;padding:12px 22px"><p style="{MONO};font-size:30px;font-weight:700">FREE PLAN</p>{CF(48)}</div>' +
           '<div style="display:flex;flex-direction:column;gap:14px;padding:22px 26px">' +
           ''.join(f'<p style="{MONO};font-size:28px;font-weight:700;color:#F4F0E6;text-align:right">{x}</p>' for x in
                   ['DDoS Protection', 'Web Application Firewall', 'Reverse Proxy', 'Universal SSL']) +
           f'<p style="font-size:26px;font-weight:700;color:#A39F94;text-align:right">{AR("الـ Cache على Pro، ومش محتاجه دلوقتي")}</p>' +
           '</div></div>')
l15 = (title_box('CLOUDFLARE') + '\n' + sub('GoDaddy يفضل Registrar، والـ Records تعيش على Cloudflare') + '\n' +
       '<div style="display:flex;flex-direction:row-reverse;gap:36px;align-self:stretch">\n' + cf_steps + '\n' + cf_free + '\n</div>\n' +
       bar('ابدأ بالـ Free. متدفعش من أول يوم', '#FFD500'))
S['l15-core'] = content('l15-core', l15, 'DAY 02 · L15', 'شركات زي طلبات وDelivery Hero بتستخدم Cloudflare. هو Reverse Proxy: الـ Request يعدّي عليه الأول، فيقيّمه، يمنع DDoS، يقدر يمنع دول معينة، ويطلع لك SSL. اعمل حساب مجاني، Connect a domain، اكتب wazifa.app. هيسألك عن Block AI training bots، سيبها. اختار Free: فيه DDoS Protection وWAF Rules وUniversal SSL. Pro بـ 20 دولار فيه Cache وحماية أكتر، مش محتاجه دلوقتي. هيعمل Scan ويلاقي الـ Records الموجودة. آخر خطوة: يديك 2 Name Servers. في GoDaddy ادخل Name Servers، Change، اختار My own name servers، والصق الاتنين. ارجع واضغط I updated my name servers. ممكن ياخد من ساعة لـ 24 ساعة لحد ما يقولك Your domain is now protected by Cloudflare.', 30)

# ---------- L16 ----------
S['l16-title'] = divider('l16-title', '16', 'CUSTOM DOMAIN', 'باي باي', 'ondigitalocean.app', 'Connect Domain to DigitalOcean Hosting',
    'تضيف wazifa.app كـ Custom Domain على App Platform، وتظبط الـ Records في Cloudflare.',
    'الـ Domain اللي DigitalOcean بيديهولك حلو للتجربة، لكن مش منطقي للـ Production. هنضيف wazifa.app من Networking ونخليه هو الـ Primary.')
do_steps = ('<div style="flex:3;display:flex;flex-direction:column;gap:16px">' +
            step('01', 'Add Domain بالـ Root Domain، مش www', 'wazifa.app') +
            step('02', 'اختار You manage your domain', 'Cloudflare') +
            step('03', 'حط الـ A Records اللي DigitalOcean بيديهالك', 'A → IP', True) +
            step('04', 'خلّي www تشاور على الـ App', 'CNAME') +
            step('05', 'استنى الـ Certificate لحد ما تبقى Active', 'Active') + '</div>')
def err(code, ar):
    return (f'<div style="display:flex;flex-direction:column;gap:8px;border-bottom:2px solid #3A3936;padding:0px 0px 14px">'
            f'<p style="{MONO};font-size:24px;font-weight:700;color:#FF4B1F;text-align:right">{code}</p>'
            f'<p style="font-size:26px;font-weight:700;line-height:1.4;color:#F4F0E6;text-align:right">{AR(ar)}</p></div>')
do_err = ('<div style="flex:2;display:flex;flex-direction:column;background:#121212;border:4px solid #121212;box-shadow:10px 10px 0px #FF4B1F">' +
          f'<div style="display:flex;flex-direction:row-reverse;align-items:center;justify-content:space-between;background:#FF4B1F;border-bottom:4px solid #121212;padding:12px 22px"><p style="{MONO};font-size:30px;font-weight:700">ERRORS</p><h3 style="font-size:28px;font-weight:700">{AR("هتقابلك")}</h3></div>' +
          '<div style="display:flex;flex-direction:column;gap:14px;padding:20px 24px">' +
          err('SSL_VERSION_OR_CIPHER_MISMATCH', 'الشهادة لسه ما طلعتش للـ Domain الجديد') +
          err('Invalid configuration', 'الـ CNAME على الـ Root عمل مشكلة: شيله وحط A Record') +
          err('Pending Validation TXT', 'متعملش حاجة، استنى شوية') + '</div></div>')
l16 = (title_box('CUSTOM DOMAIN') + '\n' + sub('خليك على Cloudflare علشان الحماية، وخلّي DigitalOcean يعرف الـ Domain بس') + '\n' +
       '<div style="display:flex;flex-direction:row-reverse;gap:36px;align-self:stretch">\n' + do_steps + '\n' + do_err + '\n</div>')
S['l16-core'] = content('l16-core', l16, 'DAY 02 · L16', 'من صفحة الـ App ادخل Networking أو Add Domain. اكتب الـ Root Domain wazifa.app، مش www، لأن www مجرد CNAME. هيسألك: DigitalOcean يدير الـ Domain، يعني تنقل الـ Name Servers له، ولا You manage your domain؟ اختار التانية علشان تفضل مستفيد من حماية Cloudflare. جربنا الأول CNAME على الـ Root وحالته Proxied، وطلع SSL version or cipher mismatch، لأن الشهادة بتاعة الـ Domain الجديد لسه ما طلعتش. وبعدين Invalid configuration، فشلنا الـ CNAME وحطينا الـ A Records بالـ IPs اللي DigitalOcean إداهالنا. لو لسه Invalid، خلي الـ Records مؤقتاً DNS only علشان DigitalOcean يشوفها مباشرة، وخلي www CNAME بيشاور على لينك الـ App من غير https. في Cloudflare، Edge Certificates ممكن تبقى Pending Validation TXT: متعملش حاجة، استنى.', 30)

# ---------- L17 ----------
S['l17-title'] = divider('l17-title', '17', 'HTTPS · SSL', 'القفل اللي جنب اللينك', 'معناه إيه؟', 'HTTPS - SSL Verify Setup',
    'تفهم HTTPS · ' + RLM + 'TLS، والشهادة اللي بتثبت إن الموقع هو نفسه.',
    'بعد ما استنينا شوية، wazifa.app اشتغل وبيقول Job Board, Welcome to Production App، والـ Domain بقى Active على DigitalOcean وCloudflare.')
tls_flow = flow([tile('BROWSER', 'بيبعت Request متشفّر', '#F4F0E6'),
                 tile('CLOUDFLARE', 'معاه الـ Certificate', icon=CF(52)),
                 tile('DIGITALOCEAN', 'الـ App بتاعك', '#F4F0E6', icon=DO(52))])
l17cards = ('<div style="display:flex;flex-direction:row-reverse;gap:30px;align-self:stretch">\n' +
            card('CERTIFICATE', 'شهادة', 'بتطلع من CA معتمد، وليها تاريخ انتهاء.', mono_line='Google Trust Services') + '\n' +
            card('KEYS', 'مفتاحين', 'Public Key جوه الشهادة، لكن Private Key عند السيرفر بس.', '#FF4B1F', mono_line='public · private') + '\n' +
            card('WHY', 'ليه', 'الـ Password · بيانات الـ Card محدش يقدر يتصنّت عليها.', '#121212', dark=True, mono_line='no packet sniffing') +
            '\n</div>')
l17 = (title_box('HTTPS = HTTP + TLS') + '\n' + tls_flow + '\n' + l17cards + '\n' +
       bar('النهارده HTTPS هو الافتراضي لأي موقع', '#FFD500'))
S['l17-core'] = content('l17-core', l17, 'DAY 02 · L17', 'HTTPS يعني HTTP ومعاه Secure Handshake. الكلام ما بين الـ Browser والسيرفر متشفّر، فلو حد عمل Packet Sniffing هياخد كلام مش مفهوم. اضغط على القفل، Connection is secure، Certificate is valid: هتلاقي الـ Common Name wazifa.app، والـ Issuer Google Trust Services، لأن Cloudflare هو اللي طلّع الشهادة. الشهادة لازم تطلع من Certificate Authority معتمد، زي الشهر العقاري، وفيه مجاني زي Let\'s Encrypt. وليها Expiry date علشان متتسربش مع الوقت. جوه الشهادة Public Key، والـ Private Key عند السيرفر، وكل ده بيحصل ورا الكواليس. الـ Handshake ده اسمه TLS، Transport Layer Security. HTTPS مش معناه إن الموقع نفسه مش مخترق، معناه إن الطريق متشفّر.', 34)

# ---------- recap ----------
def tk(n, t, hl=False):
    bg = '#FF4B1F' if hl else '#FFD500'
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:30px;font-weight:700;text-align:center;background:{bg};border-bottom:4px solid #121212;padding:8px">{n}</p>'
            f'<p style="font-size:30px;font-weight:700;line-height:1.4;text-align:right;padding:18px 22px">{AR(t)}</p></div>')
recap = (h2('اللي خدناه في اليوم التاني', 84) + '\n' +
         '<div style="display:flex;flex-direction:row-reverse;gap:26px;align-self:stretch">\n' +
         tk('01', 'الـ Domain اسم بيشاور على IP، وإنت بتأجّره') +
         tk('02', 'الـ Records عايشة على الـ Name Server') +
         tk('03', 'Cloudflare بيحمي الموقع قبل ما الـ Request يوصل') +
         tk('04', 'HTTPS يعني الطريق كله متشفّر', True) +
         '\n</div>\n' +
         '<div style="display:flex;flex-direction:row-reverse;align-items:center">\n'
         '<div style="display:flex;flex-direction:row-reverse;align-items:center;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
         '<div style="display:flex;align-items:center;justify-content:center;width:110px;height:130px;background:#FFD500;border-left:4px solid #121212"><x-icon name="CheckCircle" style="color:#121212;width:64px;height:64px"></x-icon></div>'
         f'<div style="display:flex;flex-direction:column;align-items:center;padding:12px 40px"><p style="{MONO};font-size:44px;font-weight:700">DAY 2</p><p style="font-size:28px;font-weight:700">{AR("wazifa.app شغال بـ HTTPS")}</p></div></div>\n'
         '<x-shape kind="arrow-left" style="background:#FF4B1F;border:4px solid #121212;width:220px;height:104px"></x-shape>\n'
         f'<div style="display:flex;flex-direction:column;align-items:center;background:#121212;border:4px solid #121212;box-shadow:8px 8px 0px #FF4B1F;padding:14px 52px"><p style="{MONO};font-size:44px;font-weight:700;color:#FFD500">DAY 3</p><p style="font-size:28px;font-weight:700;color:#F4F0E6">{AR("الـ Routing في App Router")}</p></div>\n</div>\n' +
         '<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:20px;background:#FFD500;border:4px solid #121212;box-shadow:8px 8px 0px #121212;padding:14px 30px">'
         f'<p style="font-size:30px;font-weight:700">{AR("اختبر نفسك")}</p>'
         '<x-icon name="CheckCircle" style="color:#121212;width:44px;height:44px"></x-icon>'
         f'<p style="{MONO};font-size:26px;font-weight:700"><a href="https://yehia.tech/ar/course/nextjs-production-ready/learn/dns-https"><span style="color:#121212">yehia.tech/ar/course/nextjs-production-ready/learn/dns-https</span></a></p></div>')
S['day2-recap'] = content('day2-recap', recap, 'DAY 02 · RECAP', 'الـ Domain بيشاور على عنوانك الحقيقي، والـ DNS Records عايشة على Authoritative Name Server. الـ Browser بيسأل الـ Resolver بتاع شركة الإنترنت، اللي بيدوّر لحد ما يلاقي إن Cloudflare هو المسؤول عن wazifa.app. اشتري من GoDaddy أو Namecheap أو Cloudflare بأحسن سعر، وابعد عن الـ Protection والإيميل اللي بيحاولوا يبيعوهم لك. GoDaddy بقى Registrar بس، وCloudflare بيستضيف الـ Records وعنده WAF وحماية من DDoS، وابدأ بالـ Free. وHTTPS معناه إن الكلام ما بين الـ Browser والسيرفر متشفّر بـ TLS، بشهادة من CA معتمد. ده أكتر Setup الناس بتتعب فيه، وخلّصناه في الأول. قبل ما تكمل، حل الـ Quiz على yehia.tech واختبر نفسك في DNS وHTTPS. من هنا: ابني واعمل Deploy. بكرة: الـ Routing.', 36)

order = ['cover', 'agenda', 'd2-why', 'l12-title', 'l12-core', 'l13-title', 'l13-core', 'l14-title', 'l14-core',
         'l15-title', 'l15-core', 'l16-title', 'l16-core', 'l17-title', 'l17-core', 'day2-recap']
for sid in order:
    s = re.sub(r'<section id="[^"]+"', f'<section id="{sid}"', S[sid], count=1)
    open(os.path.join(OUT, 'slides', sid + '.html'), 'w', encoding='utf-8').write(s)
deck = {
    "v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-04T13:30:00Z"}, "lists": "css",
    "title": "Next.js 11 Days — Day 2: Domain + HTTPS",
    "order": order,
    "sections": {
        "s0": {"description": "Day 2 overview and why the domain comes before the code.", "start": "cover"},
        "s12": {"description": "Lecture 12: what a domain is and the parts of a URL.", "start": "l12-title"},
        "s13": {"description": "Lecture 13: buying a domain from a registrar.", "start": "l13-title"},
        "s14": {"description": "Lecture 14: DNS resolution and the main record types.", "start": "l14-title"},
        "s15": {"description": "Lecture 15: moving name servers to Cloudflare.", "start": "l15-title"},
        "s16": {"description": "Lecture 16: connecting the domain to DigitalOcean App Platform.", "start": "l16-title"},
        "s17": {"description": "Lecture 17: how HTTPS and TLS certificates work.", "start": "l17-title"},
        "s18": {"description": "Day 2 recap and what comes next.", "start": "day2-recap"}
    },
    "faces": {
        "ibm-plex-sans-arabic": {"family": "IBM Plex Sans Arabic", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap"},
        "space-mono": {"family": "Space Mono", "href": "https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap"}
    },
    "designSystems": []
}
json.dump(deck, open(os.path.join(OUT, 'deck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote', len(order))
