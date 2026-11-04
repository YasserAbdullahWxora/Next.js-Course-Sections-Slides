import os, re, sys, json

LD = sys.argv[1]          # Design System/logos
OUT = sys.argv[2]         # .../day1/project
os.makedirs(os.path.join(OUT, 'slides'), exist_ok=True)

MONO = "font-family:'Space Mono', 'Courier New', monospace"
AR = lambda t: '&#8235;' + t + '&#8236;'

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

def content(sid, body, tag, notes, gap=36):
    return (f'<section id="{sid}" data-transition="fade" style="background:#EDE7D8;color:#121212;font-family:\'IBM Plex Sans Arabic\', Tahoma, sans-serif;padding:120px 128px 140px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:{gap}px">\n'
            + top() + '\n' + body + '\n' + foot(tag) + f'\n<aside>{notes}</aside>\n</section>\n')

def title_box(t):
    return f'<p style="{MONO};font-size:72px;font-weight:700;line-height:1.15;background:#FFD500;border:4px solid #121212;box-shadow:12px 12px 0px #121212;padding:6px 48px">{t}</p>'

def h2(t, size=76):
    return f'<h2 style="font-size:{size}px;font-weight:700;line-height:1.1;text-align:center">{AR(t)}</h2>'

def sub(t):
    return f'<p style="font-size:38px;font-weight:700;text-align:center">{AR(t)}</p>'

def sub_box(t):
    return f'<p style="font-size:34px;font-weight:700;text-align:center;background:#F4F0E6;border:4px solid #121212;box-shadow:10px 10px 0px #FF4B1F;padding:12px 40px">{AR(t)}</p>'

def bar(t, bg='#FF4B1F'):
    return f'<p style="font-size:34px;font-weight:700;text-align:center;background:{bg};border:4px solid #121212;box-shadow:10px 10px 0px #121212;padding:14px 48px">{AR(t)}</p>'

def card(head_en, head_ar, text, hdr='#FFD500', dark=False, extra=''):
    hc = 'color:#FFD500' if dark else ''
    ac = 'color:#F4F0E6' if dark else ''
    ar = f'<p style="font-size:28px;font-weight:700;{ac}">{AR(head_ar)}</p>' if head_ar else ''
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">\n'
            f'<div style="display:flex;align-items:center;justify-content:space-between;background:{hdr};border-bottom:4px solid #121212;padding:12px 22px"><p style="{MONO};font-size:30px;font-weight:700;{hc}">{head_en}</p>{ar}{extra}</div>\n'
            f'<p style="font-size:30px;font-weight:700;line-height:1.45;text-align:right;padding:20px 26px">{AR(text)}</p>\n</div>')

def divider(sid, n, topic, a, b, en, out, notes):
    return f'''<section id="{sid}" data-transition="fade" style="background:#121212;color:#F4F0E6;font-family:'IBM Plex Sans Arabic', Tahoma, sans-serif;padding:128px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:28px">
<div style="position:absolute;left:58px;top:32px;width:860px;background:#1C1C1A;border-left:8px solid #FFD500;padding:18px 36px"><p style="{MONO};font-size:26px;font-weight:700;letter-spacing:6px;color:#FFD500">YEHIA TECH // NEXT.JS 11 DAYS</p></div>
<p style="position:absolute;right:96px;top:48px;width:500px;text-align:right;{MONO};font-size:28px;letter-spacing:4px;color:#F4F0E6">DAY 01 · L{n}</p>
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

S = {}
NEXT = logo('nextdotjs', '#121212', 'Next.js')
GH = logo('github', '#181717', 'GitHub')
DO = logo('digitalocean', '#0080FF', 'DigitalOcean')

# ---------- cover ----------
cover = open(os.path.join(sys.argv[3], 'cover.html'), encoding='utf-8').read()
cover = cover.replace('>DAY 00<', '>DAY 01<')
cover = cover.replace(AR('من الصفر للإنتاج'), AR('قبل أي Feature'))
cover = cover.replace('>Next.js</h1>', '>' + AR('أول Deploy') + '</h1>')
cover = cover.replace(AR('ملخص اليوم صفر'), AR('ملخص اليوم الأول'))
cover = cover.replace('>A PRODUCTION-FIRST COURSE<', '>DAY 01 · FIRST DEPLOY<')
cover = re.sub(r'<aside>.*?</aside>', '<aside>اليوم الأول: هنعمل Project جديد بـ Next.js، نغيّر أول صفحة، نرفع الكود على GitHub، ونطلع أول Release على DigitalOcean. كل ده والمشروع لسه فاضي، علشان نشيل الـ Deployment من دماغنا من بدري.</aside>', cover, flags=re.S)
cover = cover.replace('>IDEA</p>\n<p style="font-family:\'Space Mono\', \'Courier New\', monospace;font-size:40px', '>CREATE</p>\n<p style="font-family:\'Space Mono\', \'Courier New\', monospace;font-size:40px', 1)
cover = cover.replace('>BUILD</p>', '>GITHUB</p>').replace('>SHIP</p>', '>DEPLOY</p>')
S['cover'] = cover

# ---------- agenda ----------
def ag_card(n, ar, en, hdr):
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:10px 10px 0px #121212">\n'
            f'<p style="{MONO};font-size:48px;font-weight:700;text-align:center;background:{hdr};border-bottom:4px solid #121212;padding:10px">{n}</p>\n'
            f'<div style="display:flex;flex-direction:column;gap:12px;padding:24px"><p style="font-size:32px;font-weight:700;line-height:1.35;text-align:right">{AR(ar)}</p>'
            f'<p style="{MONO};font-size:24px;color:#6E6A60;text-align:right">{en}</p></div>\n</div>')
agenda = (h2('النهارده هنطلع Live', 84) + '\n' +
          sub_box('4 فيديوهات، وفي الآخر لينك حقيقي تقدر تبعته لأي حد') + '\n' +
          '<div style="display:flex;flex-direction:row-reverse;gap:28px;align-self:stretch">\n' +
          ag_card('06', 'نعمل Project جديد', 'Create Next.js App', '#FFD500') +
          ag_card('07', 'نغيّر أول صفحة', 'Simple Page', '#FF4B1F') +
          ag_card('08', 'نرفع الكود على GitHub', 'GitHub Repo', '#FFD500') +
          ag_card('09', 'أول Deploy على DigitalOcean', 'First Release', '#FF4B1F') +
          '\n</div>\n' + bar('كل ده والمشروع لسه فاضي، وده مقصود', '#FFD500'))
S['agenda'] = content('agenda', agenda, 'DAY 01 · AGENDA', 'أربع فيديوهات في اليوم الأول: نعمل Project جديد، نغيّر الصفحة الرئيسية، نرفع الكود على GitHub، ونعمل أول Deploy على DigitalOcean App Platform. في آخر اليوم هيبقى معاك لينك Live تديه لأي حد.', 40)

# ---------- why deploy first ----------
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
why = (h2('ليه نعمل Deploy قبل ما نبني؟') + '\n' +
       sub_box('علشان كل مشكلة تبان أول بأول، مش كلها مرة واحدة في الآخر') + '\n' +
       '<div style="display:flex;flex-direction:row-reverse;gap:48px;align-self:stretch">\n' +
       panel('الطريقة المعتادة', False, ['تبني كل حاجة على جهازك', 'تعمل Deploy في الآخر خالص', 'المشاكل كلها تطلع مرة واحدة']) + '\n' +
       panel('طريقة الـ Production', True, ['تجهّز بيئة الـ Deploy من أول يوم', 'كل Feature تتجرب على Server', 'كل مشكلة تتحل لوحدها بدري']) +
       '\n</div>\n' + bar('«شغال على جهازي» مش حجة. العميل مش هيستخدم جهازك'))
S['d1-why'] = content('d1-why', why, 'DAY 01 · WHY', 'الطريقة المعتادة إنك تبني البروجيكت على جهازك وتعمل Deploy في الآخر. طريقة الـ Production إنك تجهز بيئة التشغيل الأول، وكل خطوة تطلع تتجرب على السيرفر. ممكن npm run dev يشتغل زي الفل عندك، وفوق تلاقي مشكلة. Divide and conquer: حل المشكلة أول بأول. والعميل مش هيستخدم الأبليكيشن على جهازك.', 36)

# ---------- L06 ----------
S['l6-title'] = divider('l6-title', '06', 'CREATE APP', 'أمر واحد…', 'وعندك Next.js شغال', 'Create Next.js App (TS + App Router)',
    'تعمل Project جديد باستخدام create-next-app وتشغّله على localhost:3000.',
    'هندخل على موقع Next.js، الـ Documentation، جزء الـ Installation، وناخد الأمر. هستخدم npm لأنه stable، ولو بتحب Package Manager تاني براحتك. اسم البروجيكت job-board.')
def term(lines):
    out = []
    for c, cmt in lines:
        out.append(f'<p style="{MONO};font-size:30px;line-height:1.5;color:#F4F0E6"><span style="color:#FFD500">$ </span>{c}</p>')
        if cmt:
            out.append(f'<p style="font-size:26px;font-weight:700;color:#A39F94;text-align:right;padding:0px 0px 8px">{AR(cmt)}</p>')
    return ('<div style="flex:3;display:flex;flex-direction:column;gap:4px;background:#121212;border:4px solid #121212;box-shadow:10px 10px 0px #FF4B1F;padding:30px 36px">\n'
            '<div style="display:flex;gap:12px;padding:0px 0px 14px"><div style="width:22px;height:22px;background:#FF4B1F"></div><div style="width:22px;height:22px;background:#FFD500"></div><div style="width:22px;height:22px;background:#F4F0E6"></div></div>\n'
            + '\n'.join(out) + '\n</div>')
side = ('<div style="flex:2;display:flex;flex-direction:column;gap:28px">\n' +
        card('APP ROUTER', 'الافتراضي', 'ده اللي هنشتغل بيه. Pages Router طريقة أقدم من إصدارات قبل كده.') + '\n' +
        card('@LATEST', 'الإصدار', 'أي Project جديد يبدأ بآخر إصدار. لو محتاج إصدار معين اكتب @15 مثلاً.', '#FF4B1F') +
        '\n</div>')
l6 = (h2('أربع أوامر وتبدأ') + '\n' + sub('كل الإعدادات الافتراضية بتتختار لوحدها، من غير أسئلة') + '\n' +
      '<div style="display:flex;gap:40px;align-self:stretch">\n' +
      term([('npx create-next-app@latest job-board --yes', 'اسم المشروع بدل my-app'), ('cd job-board', ''), ('code .', 'يفتح المشروع في الـ Editor'), ('npm run dev', 'شغال على localhost:3000')]) + '\n' + side +
      '\n</div>')
S['l6-core'] = content('l6-core', l6, 'DAY 01 · L06', 'الأمر من الـ Documentation. غيّر my-app لاسم مشروعك. الـ --yes بيختار الإعدادات الافتراضية، وده النهارده App Router. بعدها cd للفولدر، code . يفتحه في Cursor أو VS Code، وnpm run dev. لو ظهرت الصفحة الافتراضية على localhost:3000 يبقى تمام. خلي بالك: فيه Pages Router من الإصدارات القديمة، ولو محتاج إصدار معين بدل latest اكتب @15 أو @14.', 34)

# ---------- L07 ----------
S['l7-title'] = divider('l7-title', '07', 'FIRST PAGE', 'غيّر سطر واحد…', 'وشوفه على الشاشة', 'Create a Simple Page',
    'تفهم Structure المشروع، وتغيّر الصفحة الرئيسية في page.tsx.',
    'هنتفرج بسرعة على شكل الـ Next.js Project كفولدرات، وبعدين نغيّر الصفحة الرئيسية ونكتب كلامنا إحنا.')
def tree_row(p, d, hl=False):
    bg = '#FFD500' if hl else '#F4F0E6'
    return (f'<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:24px;border-bottom:2px solid #C9C2B0;padding:12px 0px">'
            f'<p style="{MONO};font-size:28px;font-weight:700;background:{bg};border:3px solid #121212;padding:4px 16px">{p}</p>'
            f'<p style="flex:1;font-size:28px;font-weight:700;text-align:right">{AR(d)}</p></div>')
tree = ('<div style="flex:3;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:10px 10px 0px #121212;padding:12px 32px">\n' +
        tree_row('app/', 'هنا بيعيش الأبليكيشن كله') +
        tree_row('app/layout.tsx', 'الـ HTML الأساسي، وكل الصفحات جواه') +
        tree_row('app/page.tsx', 'الصفحة الرئيسية اللي على /', True) +
        tree_row('public/', 'صور وأيقونات Static') +
        f'<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:24px;padding:12px 0px"><p style="{MONO};font-size:28px;font-weight:700;background:#F4F0E6;border:3px solid #121212;padding:4px 16px">package.json</p><p style="flex:1;{MONO};font-size:26px;font-weight:700;text-align:right">Next.js 16 · React 19 · Tailwind 4</p></div>\n</div>')
side7 = ('<div style="flex:2;display:flex;flex-direction:column;gap:28px">\n' +
         card('REACT', 'كنت بتعمل', 'ملف index وجواه createRoot بإيدك.', '#FF4B1F') + '\n' +
         card('NEXT.JS', 'هنا', 'layout.tsx بيعمل ده ورا الكواليس، وإنت بتكتب الصفحة بس.') +
         '\n</div>')
l7 = (title_box('PROJECT STRUCTURE') + '\n' + sub('خمس حاجات بس تعرفها النهارده') + '\n' +
      '<div style="display:flex;flex-direction:row-reverse;gap:40px;align-self:stretch">\n' + tree + '\n' + side7 + '\n</div>\n' +
      bar('Tailwind متركّب جاهز: flex · flex-col وخلصت', '#FFD500'))
S['l7-core'] = content('l7-core', l7, 'DAY 01 · L07', 'فولدر app ده اللي بيعيش جواه كل الأبليكيشن. public للملفات الـ Static زي الـ SVGs والصور. package.json بيقولك الـ Packages: Next.js 16 وReact 19، لأن Next بيستخدم React في الـ Rendering. في React كنت بتعمل index وcreateRoot، هنا فيه layout.tsx بينادي على الـ HTML وجواه الـ children. غيّرنا الـ title لـ Job Board، ومسحنا محتوى page.tsx وكتبنا Job Board AI Interview Assistant، واستخدمنا flex وflex-col من Tailwind اللي متركّب جاهز.', 32)

# ---------- L08 ----------
S['l8-title'] = divider('l8-title', '08', 'GITHUB', 'أي Project حقيقي', 'بيبدأ على GitHub', 'GitHub Repo Setup',
    'تعمل Repo على GitHub وتربطه بالكود بتاعك بأمان باستخدام SSH.',
    'أسهل طريقة تجهز بيها الأبليكيشن للـ Deployment إنك تحطه على GitHub. ودي من بديهيات أي Production Application، خصوصاً لما حد تاني ييجي يشتغل معاك.')
def step(n, cmd, ar, hl=False):
    bg = '#FF4B1F' if hl else '#FFD500'
    return (f'<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:22px;background:#F4F0E6;border:4px solid #121212;box-shadow:6px 6px 0px #121212">'
            f'<p style="{MONO};font-size:30px;font-weight:700;background:{bg};border-left:4px solid #121212;padding:14px 18px">{n}</p>'
            f'<p style="flex:1;font-size:28px;font-weight:700;text-align:right">{AR(ar)}</p>'
            f'<p style="{MONO};font-size:26px;font-weight:700;padding:0px 0px 0px 22px">{cmd}</p></div>')
steps = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px 32px;align-self:stretch">\n' +
         step('01', 'git init', 'Git على جهازك') + '\n' + step('04', 'git branch -M main', 'الـ Branch الأساسي main') + '\n' +
         step('02', 'git add', 'تجهّز الملفات') + '\n' + step('05', 'git remote add origin', 'تربط جهازك بـ GitHub') + '\n' +
         step('03', 'git commit -m', 'تحفظ نسخة برسالة') + '\n' + step('06', 'git push -u origin main', 'ترفع الكود', True) + '\n</div>')
l8 = (title_box('GIT FLOW') + '\n' + sub('الأول Local على جهازك، وبعدين Remote على GitHub') + '\n' + steps + '\n' +
      bar('الكود بتاعك؟ خلّي الـ Repo Private', '#FFD500'))
S['l8-git'] = content('l8-git', l8, 'DAY 01 · L08', 'لو Git مش متسطب، نزّله من git-scm.com. git init بيعمل Repository على جهازك. git add بيعمل staging للملفات الجاهزة، وgit commit -m بيحفظ نسخة برسالة. أول مرة هيطلب منك user.email وuser.name: اعملهم config على الـ Repo ده من غير global لو بتشتغل بأكتر من حساب. على GitHub اعمل New Repository باسم job-board، وخليه Private لو الكود خاص بيك. بعدها git branch -M main، وgit remote add origin، وgit push -u origin main.', 34)
def pan(head, ok, rows, icon_name):
    hdr = '#FFD500' if ok else '#FF4B1F'
    mark = ('<div style="display:flex;align-items:center;justify-content:center;width:56px;height:56px;background:#121212"><x-icon name="Check" style="color:#FFD500;width:40px;height:40px"></x-icon></div>' if ok else
            f'<p style="{MONO};font-size:40px;font-weight:700;line-height:1.0;background:#F4F0E6;border:3px solid #121212;padding:0px 14px">×</p>')
    inner = '\n'.join(row(t, i == len(rows) - 1) for i, t in enumerate(rows))
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:10px 10px 0px #121212">\n'
            f'<div style="display:flex;align-items:center;justify-content:space-between;background:{hdr};border-bottom:4px solid #121212;padding:14px 24px">{mark}<h3 style="{MONO};font-size:40px;font-weight:700">{head}</h3></div>\n'
            f'<div style="display:flex;flex-direction:column;gap:12px;padding:24px 32px">\n{inner}\n</div>\n</div>')
ssh = (h2('تربط جهازك بـ GitHub إزاي؟') + '\n' + sub_box('فيه طريقتين… واحدة منهم بتفضحك') + '\n' +
       '<div style="display:flex;flex-direction:row-reverse;gap:48px;align-self:stretch">\n' +
       pan('HTTPS + Token', False, ['التوكن بيبان لأي حد يكتب git remote -v', 'اللي ياخده يقدر يعمل Push على الكود بتاعك', 'لو استخدمته، اديله Expiration ومتديهوش كل الصلاحيات'], 'Key') + '\n' +
       pan('SSH Key', True, ['Public Key بتحطه على GitHub', 'Private Key بيفضل على جهازك بس', 'ممكن تقفله بـ Passphrase كمان'], 'Lock') +
       '\n</div>\n' + f'<p style="{MONO};font-size:32px;font-weight:700;color:#FFD500;background:#121212;border:4px solid #121212;box-shadow:10px 10px 0px #FF4B1F;padding:14px 40px">$ ssh-keygen -t rsa -b 4096 -C "your@email.com"</p>')
S['l8-ssh'] = content('l8-ssh', ssh, 'DAY 01 · L08', 'طريقة HTTPS محتاجة Personal Access Token من Developer Settings. المشكلة إن أي حد يكتب git remote -v على جهازك هيشوف التوكن، ولو خده يقدر يعمل Push. لو هتستخدمها اديها Expiration زي 90 يوم ومتختارش كل الـ Scopes. الأحسن SSH: بتعمل Key بـ ssh-keygen، الـ Public Key تحطه في SSH and GPG keys على GitHub، والـ Private Key يفضل عندك، وممكن تحميه بـ Passphrase. وامسح التوكن القديم لو كنت عملته. وخلي بالك: اختار اسم ملف للـ Key بدل ما تعمل overwrite على id_rsa الافتراضي.', 34)

# ---------- L09 ----------
S['l9-title'] = divider('l9-title', '09', 'FIRST RELEASE', 'Push واحد…', 'والموقع Live', 'Deploy to DigitalOcean (First Release)',
    'تطلع أول Release على DigitalOcean App Platform، وكل Commit بعد كده يعمل Deploy لوحده.',
    'الكود على GitHub وجاهز. هنستخدم DigitalOcean App Platform: بتديله GitHub، ومع كل Commit جديد بيعمل Auto Deploy. فيه بدائل زي Heroku وHostinger، والأسعار كلها بتبدأ من حوالي 5 دولار.')
def opt(n, en, ar, hl=False, dark=False):
    hdr = '#FF4B1F' if hl else '#FFD500'
    if dark:
        return (f'<div style="display:flex;flex-direction:column;justify-content:center;gap:10px;background:#121212;border:4px solid #121212;box-shadow:8px 8px 0px #FF4B1F;padding:20px 24px">'
                f'<p style="{MONO};font-size:28px;font-weight:700;color:#FFD500;text-align:right">RESULT</p>'
                f'<p style="font-size:30px;font-weight:700;line-height:1.4;color:#F4F0E6;text-align:right">{AR(ar)}</p></div>')
    return (f'<div style="display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<div style="display:flex;align-items:center;justify-content:space-between;background:{hdr};border-bottom:4px solid #121212;padding:10px 20px"><p style="{MONO};font-size:28px;font-weight:700">{en}</p><p style="{MONO};font-size:28px;font-weight:700">{n}</p></div>'
            f'<p style="font-size:28px;font-weight:700;line-height:1.45;text-align:right;padding:16px 22px">{AR(ar)}</p></div>')
grid = ('<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:26px 30px;align-self:stretch">\n' +
        opt('03', 'MAIN BRANCH', 'Branch main · Autodeploy شغال') + '\n' +
        opt('02', 'PERMISSIONS', 'صلاحية على Repo واحد بس، مش كل الـ Repos', True) + '\n' +
        opt('01', 'GITHUB', 'تختار GitHub كمصدر للكود') + '\n' +
        opt('', '', 'لينك Live تديه لأي حد', dark=True) + '\n' +
        opt('05', 'REGION', 'أقرب للمستخدمين مش ليك: Frankfurt') + '\n' +
        opt('04', 'SIZE · PORT', '5 دولار · Container واحد · Port 3000', True) + '\n</div>')
l9a = (title_box('APP PLATFORM') + '\n' + sub('خمس اختيارات وأول Release يطلع') + '\n' + grid)
S['l9-setup'] = content('l9-setup', l9a, 'DAY 01 · L09', 'اعمل Sign up على DigitalOcean، وادخل App Platform وCreate App. اختار GitHub كـ Provider، ولما تظبط الـ Permissions اختار Only select repositories: متديش أي App خارجي صلاحية على كل الـ Repos. اختار job-board والـ Branch main، وسيب Autodeploy شغال. في الـ Size هيحاول يديك 2 Containers: مش محتاجهم، اختار أصغر واحد بـ 5 دولار. الـ Resource type يفضل Web Service، والـ Port يبقى 3000. الـ Region اختاره قريب من المستخدمين اللي هتبيع لهم: لو في الشرق الأوسط اختار Frankfurt أو London أو Amsterdam. وسمّيه job-board-production.', 34)
def ptile(icon, en, ar, hl=False):
    bg = '#FF4B1F' if hl else '#FFD500'
    return (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:10px;background:{bg};border:4px solid #121212;box-shadow:8px 8px 0px #121212;padding:22px 14px">'
            f'<x-icon name="{icon}" style="color:#121212;width:64px;height:64px"></x-icon>'
            f'<p style="{MONO};font-size:32px;font-weight:700">{en}</p>'
            f'<p style="font-size:26px;font-weight:700;text-align:center">{AR(ar)}</p></div>')
arrow = '<x-shape kind="arrow-right" style="background:#121212;width:56px;height:28px"></x-shape>'
flow = ('<div style="display:flex;align-items:center;gap:20px;align-self:stretch">\n' +
        ptile('Code', 'PUSH', 'Commit جديد على main') + arrow + ptile('Settings', 'BUILD', 'بيعمل npm run build جوه Container') + arrow +
        ptile('Cloud', 'DEPLOY', 'Image جديدة تتركّب') + arrow + ptile('Globe', 'LIVE', 'النسخة الجديدة على اللينك', True) + '\n</div>')
two = ('<div style="display:flex;flex-direction:row-reverse;gap:36px;align-self:stretch">\n' +
       card('LOGS', 'افتحها دايماً', 'Build Logs وبعدها Deploy Logs. متقفلش إلا لما تشوف Deployment success.') + '\n' +
       card('ROLLOUT', 'مفيش توقف', 'القديمة شغالة لحد ما الجديدة تبقى Ready. والـ Build لو فشل، مفيش Deploy.', '#FF4B1F') + '\n' +
       card('DOCKERFILE', 'لو الـ Build فشل', 'خد Dockerfile جاهز من Next.js، وفعّل standalone في next.config', '#121212', dark=True) +
       '\n</div>')
l9b = (title_box('CI/CD PIPELINE') + '\n' + flow + '\n' + two)
S['l9-pipeline'] = content('l9-pipeline', l9b, 'DAY 01 · L09', 'أول ما تعمل Create App روح على الـ Logs. الخروج للـ Production مرحلتين: Build وفيها npm run build جوه Container وبيطلع Image، وبعدين Deploy وبيربطها بـ URL. الـ Warnings ممكن تتجاهلها، المهم Build complete وبعدين Deployment success. جربنا نغيّر الـ title ونعمل Commit وSync: لوحده عمل Trigger للـ Build، وده CI/CD. والنسخة القديمة فضلت شغالة لحد ما الجديدة بقت Ready، وده rollout زي blue green. لو الـ Auto Build فشل، خد Dockerfile من Docs بتاعة Next.js، غيّر Node لـ 22، وحط output: standalone في next.config. الـ Dockerfile بيديك تحكم كامل في الإصدار بدل ما تعتمد على الـ Image بتاعة المنصة.', 34)

# ---------- recap ----------
def tk(n, t, hl=False):
    bg = '#FF4B1F' if hl else '#FFD500'
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:30px;font-weight:700;text-align:center;background:{bg};border-bottom:4px solid #121212;padding:8px">{n}</p>'
            f'<p style="font-size:30px;font-weight:700;line-height:1.4;text-align:right;padding:18px 22px">{AR(t)}</p></div>')
recap = (h2('اللي خدناه في اليوم الأول', 84) + '\n' +
         '<div style="display:flex;flex-direction:row-reverse;gap:26px;align-self:stretch">\n' +
         tk('01', 'جهّز بيئة الـ Deploy من أول يوم') + tk('02', 'GitHub أساس أي Project فيه أكتر من حد') +
         tk('03', 'Dockerfile يديك تحكم كامل في الإصدار') + tk('04', 'متقفلش من غير ما تبص على الـ Logs', True) +
         '\n</div>\n' +
         '<div style="display:flex;flex-direction:row-reverse;align-items:center">\n'
         '<div style="display:flex;flex-direction:row-reverse;align-items:center;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
         '<div style="display:flex;align-items:center;justify-content:center;width:110px;height:130px;background:#FFD500;border-left:4px solid #121212"><x-icon name="CheckCircle" style="color:#121212;width:64px;height:64px"></x-icon></div>'
         f'<div style="display:flex;flex-direction:column;align-items:center;padding:12px 40px"><p style="{MONO};font-size:44px;font-weight:700">DAY 1</p><p style="font-size:28px;font-weight:700">{AR("أول Release Live")}</p></div></div>\n'
         '<x-shape kind="arrow-left" style="background:#FF4B1F;border:4px solid #121212;width:220px;height:104px"></x-shape>\n'
         f'<div style="display:flex;flex-direction:column;align-items:center;background:#121212;border:4px solid #121212;box-shadow:8px 8px 0px #FF4B1F;padding:14px 52px"><p style="{MONO};font-size:44px;font-weight:700;color:#FFD500">DAY 2</p><p style="font-size:28px;font-weight:700;color:#F4F0E6">{AR("إعداد Domain · &#8207;HTTPS")}</p></div>\n</div>')
S['day1-recap'] = content('day1-recap', recap, 'DAY 01 · RECAP', 'أول حاجة بنبدأ بيها هي آخر حاجة الناس بتفكر فيها: نجهز بيئة الـ Deployment والمشروع لسه boilerplate. ده بيخلصك من الحاجات المزعجة بدري وبيخليك تطلع للعميل أسرع. GitHub سلاح أساسي، وApp Platform محتاج Repo علشان الـ Automation يشتغل. الـ Dockerfile يديك تحكم كامل حتى لو المنصة عندها Base Image. والأهم: افتح الـ Logs واتطمن إن الدنيا خضرا. ولو الـ Build فشل، مش هيعمل Deploy لحاجة بايظة: صلّح واعمل Commit تاني. بكرة: الـ Domain والـ HTTPS.', 48)

order = ['cover', 'agenda', 'd1-why', 'l6-title', 'l6-core', 'l7-title', 'l7-core', 'l8-title', 'l8-git', 'l8-ssh', 'l9-title', 'l9-setup', 'l9-pipeline', 'day1-recap']
for sid in order:
    s = S[sid]
    if sid != 'cover':
        pass
    s = re.sub(r'<section id="[^"]+"', f'<section id="{sid}"', s, count=1)
    open(os.path.join(OUT, 'slides', sid + '.html'), 'w', encoding='utf-8').write(s)
deck = {
    "v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-04T09:00:00Z"}, "lists": "css",
    "title": "Next.js 11 Days — Day 1: First Deploy",
    "order": order,
    "sections": {
        "s0": {"description": "Day 1 overview and why we deploy before building.", "start": "cover"},
        "s6": {"description": "Lecture 6: create the Next.js app.", "start": "l6-title"},
        "s7": {"description": "Lecture 7: project structure and the first page.", "start": "l7-title"},
        "s8": {"description": "Lecture 8: Git flow and connecting GitHub with SSH.", "start": "l8-title"},
        "s9": {"description": "Lecture 9: first release on DigitalOcean App Platform.", "start": "l9-title"},
        "s10": {"description": "Day 1 recap and what comes next.", "start": "day1-recap"}
    },
    "faces": {
        "ibm-plex-sans-arabic": {"family": "IBM Plex Sans Arabic", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap"},
        "space-mono": {"family": "Space Mono", "href": "https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap"}
    },
    "designSystems": []
}
json.dump(deck, open(os.path.join(OUT, 'deck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote', len(order))
