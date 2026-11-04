import os, re, sys, json

# Reuse the Day 2 helpers (top, foot, content, divider, card, panel, step, tile, flow, ...)
_here = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_here, 'gen_day2.py'), encoding='utf-8').read().split('\nS = {}')[0]
exec(_src.replace('DAY 02 · L{n}', 'DAY 03 · L{n}'))

S = {}

def code(title, lines, flex=1, size=26):
    out = []
    for ln, hl in lines:
        if '&lt;' not in ln:
            ln = ln.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        n = len(ln) - len(ln.lstrip(' '))
        ln = '&#160;' * n + ln[n:]
        if ln == '':
            out.append(f'<p style="{MONO};font-size:20px;line-height:1.0;color:#121212">.</p>')
        elif hl:
            out.append(f'<p style="{MONO};font-size:{size}px;line-height:1.5;color:#FFD500;border-left:6px solid #FFD500;padding:0px 0px 0px 14px;white-space:nowrap">{ln}</p>')
        else:
            out.append(f'<p style="{MONO};font-size:{size}px;line-height:1.5;color:#F4F0E6;padding:0px 0px 0px 20px;white-space:nowrap">{ln}</p>')
    fx = f'flex:{flex};' if flex else ''
    return (f'<div style="{fx}display:flex;flex-direction:column;gap:4px;background:#121212;border:4px solid #121212;box-shadow:10px 10px 0px #FF4B1F;padding:22px 28px">'
            f'<div style="display:flex;align-items:center;gap:12px;padding:0px 0px 10px"><div style="width:20px;height:20px;background:#FF4B1F"></div><div style="width:20px;height:20px;background:#FFD500"></div><div style="width:20px;height:20px;background:#F4F0E6"></div>'
            f'<p style="{MONO};font-size:24px;color:#A39F94;padding:0px 0px 0px 10px">{title}</p></div>' + ''.join(out) + '</div>')

def rrow(p, d, hl=False, url='', last=False):
    bg = '#FFD500' if hl else '#F4F0E6'
    b = '' if last else 'border-bottom:2px solid #C9C2B0;'
    u = f'<p style="{MONO};font-size:26px;font-weight:700;color:#C73A14;white-space:nowrap">{url}</p>' if url else ''
    return (f'<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:22px;{b}padding:12px 0px">'
            f'<p style="{MONO};font-size:26px;font-weight:700;background:{bg};border:3px solid #121212;padding:4px 14px;white-space:nowrap">{p}</p>'
            f'<p style="flex:1;font-size:26px;font-weight:700;text-align:right">{AR(d)}</p>{u}</div>')

def tree(rows, flex=1):
    inner = ''.join(rrow(*r, last=(i == len(rows) - 1)) for i, r in enumerate(rows))
    return f'<div style="flex:{flex};display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:10px 10px 0px #121212;padding:8px 28px">{inner}</div>'

def row2(*items, gap=34):
    return f'<div style="display:flex;flex-direction:row-reverse;gap:{gap}px;align-self:stretch">\n' + '\n'.join(items) + '\n</div>'

# ---------- cover ----------
cover = open(os.path.join(TPL, 'cover.html'), encoding='utf-8').read()
cover = cover.replace('>DAY 01<', '>DAY 03<').replace('>DAY 01 · FIRST DEPLOY<', '>DAY 03 · ROUTING<')
cover = cover.replace(AR('أول Deploy'), AR('App Router'))
cover = cover.replace(AR('قبل أي Feature'), AR('كل فولدر صفحة'))
cover = cover.replace(AR('ملخص اليوم الأول'), AR('ملخص اليوم التالت'))
cover = re.sub(r'<div style="display:flex;align-items:center;gap:28px">.*?</div>\n',
    '<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:28px">\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#121212;background:#F4F0E6;border:4px solid #D8D2C2;padding:14px 40px">FOLDER</p>\n'
    f'<p style="{MONO};font-size:40px;font-weight:700;color:#FFD500">←</p>\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#121212;background:#FFD500;padding:18px 44px">page.tsx</p>\n'
    f'<p style="{MONO};font-size:40px;font-weight:700;color:#FFD500">←</p>\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#F4F0E6;background:#FF4B1F;padding:18px 44px">/jobs/1</p>\n</div>\n', cover, count=1, flags=re.S)
cover = re.sub(r'<aside>.*?</aside>', '<aside>اليوم التالت: الـ Routing في Next.js. نفهم الـ App Router وServer Components، والفرق بينه وبين Pages Router، والـ Root Layout، والـ Nested وDynamic Routes، والـ Search Params، والـ Link. وفي الآخر نعمل الـ Core Routes بتاعة الـ Job Board ونعمل لها Deploy.</aside>', cover, flags=re.S)
S['cover'] = cover

# ---------- agenda ----------
def ag(n, ar, en, hdr):
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:34px;font-weight:700;text-align:center;background:{hdr};border-bottom:4px solid #121212;padding:4px">LECTURE {n}</p>'
            f'<div style="display:flex;flex-direction:column;gap:6px;padding:12px 20px"><p style="font-size:28px;font-weight:700;text-align:right">{AR(ar)}</p>'
            f'<p style="{MONO};font-size:24px;color:#6E6A60;text-align:right">{en}</p></div></div>')
Y, O = '#FFD500', '#FF4B1F'
agenda = (h2('النهارده كل فولدر يبقى صفحة', 76) + '\n' +
          sub_box('وفي الآخر صفحة Jobs شغالة على wazifa.app') + '\n' +
          row2(ag('20', 'فولدر = Route', 'App Router Mental Model', Y), ag('21', 'النظام القديم', 'App vs Pages Router', O), ag('22', 'نقطة البداية', 'Root Layout', Y), gap=24) + '\n' +
          row2(ag('23', 'Layout جوه Layout', 'Nested Routes', O), ag('24', 'Route لآلاف الصفحات', 'Dynamic Routes', Y), ag('25', 'الـ Query String', 'Route Params', O), gap=24) + '\n' +
          row2(ag('26', 'التنقل بين الصفحات', 'Link · Navigation', Y), ag('27', 'Routes المشروع', 'Core Routes', O), ag('28', 'Deploy وتجربة', 'Ship It', Y), gap=24))
S['agenda'] = content('agenda', agenda, 'DAY 03 · AGENDA', 'اليوم التالت كله Routing. Next.js من أول ما ظهر كان مميز بإن الـ Routing جاهز. هنفهم Server Components لأنها الافتراضي من Next.js 15 و16، ونقارن بالـ Pages Router القديم، ونفهم الـ Dynamic Routes زي /shop/menswear/shirts. وفي الآخر نعمل صفحة Jobs وصفحة الوظيفة /jobs/1، ونعمل Commit وDeploy.', 26)

# ---------- L20 ----------
S['l20-title'] = divider('l20-title', '20', 'MENTAL MODEL', 'فولدر + page.tsx', 'وعندك Route جديد', 'App Router Mental Model',
    'تعمل Routes بالفولدرات، وتفرّق بين Server Component · ' + RLM + 'Client Component.',
    'فلسفة الـ Routing في Next.js إنها بتريحك من أي Configuration. أول ما تعمل Project جديد تقدر تعمل Routes على طول، من غير ما تسطّب React Router.')
l20 = (title_box('FOLDER = ROUTE') + '\n' + sub('مفيش React Router، ومفيش Config. الفولدر هو اللينك') + '\n' +
       row2(tree([('app/page.tsx', 'الصفحة الرئيسية', True, '/'),
                  ('app/about/page.tsx', 'فولدر جديد = Route جديد', False, '/about'),
                  ('app/about/team/page.tsx', 'فولدر جوه فولدر = Nested Route', False, '/about/team')], 3),
            card('NESTED', 'خليك معقول', 'في Production App غالباً 2 أو 3 Levels بالكتير.', '#FF4B1F')) + '\n' +
       bar('اسم الملف لازم يبقى page.tsx، واسم الفولدر هو الـ Route', '#FFD500'))
S['l20-core'] = content('l20-core', l20, 'DAY 03 · L20', 'جوه فولدر app فيه page.tsx، ودي الصفحة الرئيسية اللي فيها Job Board. عايز About؟ اعمل فولدر about وجواه page.tsx واعمل export default لـ Component. شغّل npm run dev وادخل على /about: شغالة. في React كنت لازم تسطّب React Router وتحدد الـ Routes فين. وتقدر تعمل team جوه about فتبقى /about/team. ممكن تنزل أي عدد من الـ Levels، بس اسأل نفسك: ليها منطق؟ في Production غالباً اتنين أو تلاتة بالكتير.', 34)

l20s = (title_box('SERVER VS CLIENT') + '\n' + sub('أي Component في app بيبدأ Server، إلا لو قلت غير كده') + '\n' +
        row2(panel('Server Component', True, ['الافتراضي من غير ما تكتب حاجة', 'بيتحوّل HTML على السيرفر', 'ينفع async · await جواه', 'مفيهوش useState · onClick']),
             code('components/counter.tsx', [('"use client";', True), ('', False), ('export function Counter() {', False), ('  const [count, setCount] =', False), ('    useState(0);', False), ('  return <button onClick=…>', False), ('}', False)], 1, 26)) + '\n' +
        bar('خلّي الـ Page Server، وطلّع الجزء التفاعلي في Component صغير', '#FFD500'))
S['l20-server'] = content('l20-server', l20s, 'DAY 03 · L20', 'React 19 نزّل Server Components: Component بيترندر قبل الـ Bundling في بيئة منفصلة عن الـ Browser. Next.js خلّى أي Component جديد Server افتراضياً: الـ HTML بيطلع خلصان من السيرفر ويتبعت للـ Browser. جربنا useState جوه page.tsx فطلع Error: الـ Hook ده بيشتغل في Client Component بس. الحل: فولدر components بره app، وملف counter.tsx أول سطر فيه "use client". ساعتها Next.js بيسيب الـ Component ده للـ Browser يتعامل معاه، وباقي الصفحة HTML من السيرفر. ولو 90% من الصفحة Static، مفيش داعي تبعت JavaScript لكل ده. والـ @ في الـ import ده Alias من tsconfig بيشاور على الـ Root.', 30)

# ---------- L21 ----------
S['l21-title'] = divider('l21-title', '21', 'PAGES ROUTER', 'Pages Router؟', 'ده النظام القديم', 'App Router vs Pages Router',
    'تفرّق بين الطريقتين، علشان متتلخبطش لو شفت كورس قديم.',
    'كورسات كتير لسه بتشرح Pages Router، لأنه كان الموجود وقتها. Next.js لسه بيدعمه Backward compatible، لكن App Router هو اللي بيرشحه دلوقتي.')
def crow(label, old, new, last=False):
    b = '' if last else 'border-bottom:3px solid #121212;'
    return (f'<div style="display:flex;flex-direction:row-reverse;align-items:stretch;{b}">'
            f'<p style="width:280px;font-size:26px;font-weight:700;text-align:right;background:#E4DDCB;border-left:3px solid #121212;padding:14px 20px">{AR(label)}</p>'
            f'<p style="flex:1;{MONO};font-size:25px;font-weight:700;text-align:center;border-left:3px solid #121212;padding:14px 12px">{old}</p>'
            f'<p style="flex:1;{MONO};font-size:25px;font-weight:700;text-align:center;background:#FFF3B0;padding:14px 12px">{new}</p></div>')
cmp = ('<div style="align-self:stretch;display:flex;flex-direction:column;border:4px solid #121212;box-shadow:10px 10px 0px #121212;background:#F4F0E6">' +
       f'<div style="display:flex;flex-direction:row-reverse;align-items:stretch;border-bottom:4px solid #121212"><p style="width:280px;border-left:3px solid #121212;background:#121212"></p>'
       f'<p style="flex:1;{MONO};font-size:30px;font-weight:700;text-align:center;background:#FF4B1F;border-left:3px solid #121212;padding:10px">PAGES ROUTER</p>'
       f'<p style="flex:1;{MONO};font-size:30px;font-weight:700;text-align:center;background:#FFD500;padding:10px">APP ROUTER</p></div>' +
       crow('الفولدر', 'pages/index.tsx', 'app/page.tsx') +
       crow('الافتراضي', 'Client Component', 'Server Component') +
       crow('جلب الـ Data', 'getServerSideProps', 'async component') +
       crow('الـ Browser', 'Hydration للصفحة كلها', 'HTML Streaming') +
       crow('النهارده', 'Backward compatible', 'Recommended', True) + '</div>')
l21 = (title_box('APP VS PAGES') + '\n' + cmp + '\n' +
       bar('في create-next-app الـ App Router هو الـ Recommended، سيبه زي ما هو', '#FFD500'))
S['l21-core'] = content('l21-core', l21, 'DAY 03 · L21', 'قبل Server Components كان Next.js بيشتغل بـ Pages Router: كل الصفحات Client Components، ومعاها SSR عن طريق getServerSideProps. في الـ Docs فيه Dropdown تختار منه Using App Router أو Pages Router. عملنا Project بـ Customize settings وقلنا No للـ App Router: طلع فولدر pages وفيه index.tsx، وuseState اشتغلت على طول. بس كل حاجة بتتبعت للـ Browser يعمل لها Bundling وHydration، وgetServerSideProps لازم يخلص الأول. في الـ App Router الـ Page نفسها async، تجيب الـ Data على السيرفر وتطلّع HTML خلصان، والجزء التفاعلي بس هو اللي يروح Client.', 32)

# ---------- L22 ----------
S['l22-title'] = divider('l22-title', '22', 'ROOT LAYOUT', 'فين index.html؟', 'مفيش. فيه layout.tsx', 'Root Layout (Entrypoint)',
    'تفهم الـ Root Layout، نقطة البداية لأي صفحة في المشروع.',
    'دايماً دوّر على الـ Entry Point في أي Project. في App Router هي app/layout.tsx، اللي Next.js عملها لوحده.')
l22 = (title_box('ROOT LAYOUT') + '\n' + sub('Next.js بيبدأ من السيرفر، فالـ HTML نفسه Component') + '\n' +
       row2(code('app/layout.tsx', [('export default function RootLayout({', False), ('  children,', True), ('}) {', False), ('  return (', False), ('    <html lang="en">', False), ('      <body>', False), ('        {children}', True), ('      </body>', False), ('    </html>', False), ('  );', False), ('}', False)], 3, 26),
            '<div style="flex:2;display:flex;flex-direction:column;gap:26px">' +
            card('REACT', 'كان عندك', 'index.html · ' + RLM + 'main.tsx · ' + RLM + 'createRoot، وكله بإيدك.', '#FF4B1F') +
            card('{children}', 'جرّب تشيلها', 'كل الصفحات تختفي، حتى لو الـ Routes شغالة.') + '</div>'))
S['l22-core'] = content('l22-core', l22, 'DAY 03 · L22', 'في React كان فيه index.html فيه Script بيروح على main.tsx، وهناك createRoot وApp وتسطّب React Router. هنا مفيش index.html، لأن Next.js Server first: هو Orchestrator لـ React. الـ Root Layout بتعمل Render للـ html والـ body، وجواهم الـ children: الصفحة اللي عليها الـ Route. جربنا نشيل children: الـ Routes شغالة بس مفيش حاجة بتظهر، زي ما تشيل جذر الشجرة. رجّعناها فكله رجع. ونضّفنا الصفحة الرئيسية من التجارب ورجعنا Job Board.', 34)

# ---------- L23 ----------
S['l23-title'] = divider('l23-title', '23', 'NESTED LAYOUTS', 'Layout جوه Layout', 'لكل جزء في الموقع', 'Nested Routes',
    'تعمل Layout خاص بـ Route، ويتطبق على كل اللي تحته.',
    'أي حاجة في الـ Root Layout بتظهر في كل الصفحات. طب لو عايز Header ثابت لجزء about بس؟')
def box(label, ar, bg, inner='', pad='18px 24px'):
    return (f'<div style="flex:1;display:flex;flex-direction:column;gap:14px;background:{bg};border:4px solid #121212;padding:{pad}">'
            f'<div style="display:flex;flex-direction:row-reverse;justify-content:space-between;align-items:center"><p style="font-size:26px;font-weight:700">{AR(ar)}</p><p style="{MONO};font-size:26px;font-weight:700">{label}</p></div>{inner}</div>')
nest = box('app/layout.tsx', 'Header الموقع كله', '#F4F0E6',
           box('app/about/layout.tsx', 'Header لـ about بس', '#FFD500',
               box('about/team/page.tsx', 'الصفحة نفسها', '#FF4B1F', '', '14px 22px')))
nest = f'<div style="flex:3;display:flex;flex-direction:column;box-shadow:10px 10px 0px #121212">{nest}</div>'
l23 = (title_box('NESTED LAYOUTS') + '\n' + sub('الـ Layout بيلف الـ Route بتاعه وكل الـ Nested Routes تحته') + '\n' +
       row2(nest, '<div style="flex:2;display:flex;flex-direction:column;gap:26px">' +
            card('/about/team', 'بيشوف', 'الـ Header الرئيسي، وتحته Header بتاع about.') +
            card('/', 'مش بيشوف', 'Layout بتاع about. ده خاص بيه وباللي تحته بس.', '#FF4B1F') + '</div>') + '\n' +
       bar('مثال: Tabs ثابتة في about: Team · Ethics · Legal', '#FFD500'))
S['l23-core'] = content('l23-core', l23, 'DAY 03 · L23', 'لو حطيت Header في الـ Root Layout هيظهر في كل الصفحات. عايز حاجة ثابتة في about وكل اللي جواها بس؟ اعمل layout.tsx جنب page.tsx في فولدر about، سميه AboutLayout، وخليه يعرض About custom header وتحته children. لما تدخل /about أو /about/team هتلاقي الـ Header الرئيسي وتحته بتاع about، والصفحة الرئيسية مش هتشوفه. مثال عملي: about فيها Team وEthics وLegal كـ Tabs بـ Layout خاص. دي حاجة مكانتش موجودة في Pages Router.', 32)

# ---------- L24 ----------
S['l24-title'] = divider('l24-title', '24', 'DYNAMIC ROUTES', 'Route واحد', 'لآلاف الصفحات', 'Dynamic Routes',
    'تعمل Dynamic Routes، وتستقبل الـ params كـ Promise.',
    'لحد دلوقتي كل الـ Routes Static. طب مدونة فيها مقالات كتير، أو متجر فيه Categories؟ الاسم بين Brackets بيخلي الجزء ده متغير.')
def dyn(folder, url, val, ar, hdr):
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:30px;font-weight:700;text-align:center;background:{hdr};border-bottom:4px solid #121212;padding:8px;white-space:nowrap">{folder}</p>'
            f'<div style="display:flex;flex-direction:column;gap:8px;padding:16px 20px">'
            f'<p style="font-size:26px;font-weight:700;text-align:right">{AR(ar)}</p>'
            f'<p style="{MONO};font-size:24px;font-weight:700;color:#C73A14;text-align:right;white-space:nowrap">{url}</p>'
            f'<p style="{MONO};font-size:24px;font-weight:700;color:#6E6A60;text-align:right;white-space:nowrap">{val}</p></div></div>')
l24 = (title_box('DYNAMIC ROUTES') + '\n' +
       row2(dyn('[slug]', '/blog/amazing-post', 'slug: "amazing-post"', 'Parameter واحد', Y),
            dyn('[...categories]', '/shop/clothing/menswear', '["clothing", "menswear"]', 'كل الأجزاء في Array', O),
            dyn('[[...categories]]', '/shop', 'categories: undefined', 'Optional: ينفع من غيره', Y), gap=26) + '\n' +
       row2(code('app/blog/[slug]/page.tsx', [('type Props = { params: Promise<{ slug: string }> };', False), ('', False), ('export default async function Page({ params }: Props) {', True), ('  const { slug } = await params;', True), ('}', False)], 1, 24)) + '\n' +
       bar('الـ params بقت Promise: من غير await هتلاقيها undefined'))
S['l24-core'] = content('l24-core', l24, 'DAY 03 · L24', 'في الـ Docs تحت Project structure: [slug] لـ Parameter واحد، [...slug] Catch-all، و[[...slug]] Optional catch-all. عملنا blog/[slug]/page.tsx، وجربنا /blog/amazing-post: الـ slug طلع undefined، والـ params نفسها React Promise حالتها pending. السبب إن الـ Page Server Component والـ slug جاي من الـ Browser، فلازم تعمل الـ Page async وتعمل await للـ params. ده اتغير في Next.js 15 و16. بعدها shop/[...categories]: /shop/clothing/menswear بيجيلك Array. ده مفيد للفلاتر في E-commerce: اللينك نفسه SEO friendly، وتقدر تبعته لحد أو تحطه في إعلان. ولو عايز /shop يشتغل من غير Categories، خليه [[...categories]] واستخدم categories?.join. وخلي بالك من Single responsibility: افصل كل حالة في Component.', 26)

# ---------- L25 ----------
S['l25-title'] = divider('l25-title', '25', 'SEARCH PARAMS', 'الـ Query String', 'من غير Route جديد', 'Route Params',
    'تقرا الـ Search Params، وتركّب أكتر من نوع Route مع بعض.',
    'الـ Query String اللي بعد علامة الاستفهام، في Next.js اسمها searchParams. بتشتغل زي الـ params بالظبط، بس الـ Key مش معروف.')
qurl = (f'<div style="display:flex;flex-direction:row;align-items:center;justify-content:center;gap:0px">'
        f'<p style="{MONO};font-size:52px;font-weight:700;background:#F4F0E6;border:4px solid #121212;padding:6px 16px">/shop/clothing</p>'
        f'<p style="{MONO};font-size:52px;font-weight:700;background:#FF4B1F;border:4px solid #121212;border-left:none;padding:6px 14px">?</p>'
        f'<p style="{MONO};font-size:52px;font-weight:700;background:#FFD500;border:4px solid #121212;border-left:none;padding:6px 16px">sort=asc&amp;page=1</p></div>')
l25 = (title_box('SEARCH PARAMS') + '\n' + qurl + '\n' +
       row2(card('params', 'من الفولدر', 'اسم الـ Key إنت اللي محدده: slug أو categories.', mono_line='app/shop/[...categories]'),
            card('searchParams', 'أي Key', 'القيمة string أو string[] أو undefined.', '#FF4B1F', mono_line='const { sort } = await searchParams;')) + '\n' +
       row2(tree([('app/blog/[category]/[slug]', 'Dynamic جوه Dynamic: كل واحد بشغلانته', True, '/blog/sports/ahly-match')])) + '\n' +
       bar('Query String للفلاتر · الترتيب · الصفحات، مش للـ ID', '#FFD500'))
S['l25-core'] = content('l25-core', l25, 'DAY 03 · L25', 'الـ Query String: علامة استفهام وبعدها key=value، وبينهم &. في Next.js اسمها searchParams، وبتيجي Promise زي الـ params. الفرق إن الـ Key مش معروف، فالـ Type بيبقى key of string والقيمة string أو string array أو undefined. جربنا ?filter=active وبعدين ?status=active&display=true، وكل مرة الـ Object بيتغير. القيم دي Metadata بتساعد النتيجة: Sort وFilter وPage. متستخدمهاش للـ ID. وتقدر تركّب كل حاجة: blog/[category]/[slug] بيخلي /blog/sports/ahly-match شغال، والـ Category تعرض Grid والـ Slug يعرض المقالة. الـ Business case هو اللي يحدد التركيبة.', 26)

# ---------- L26 ----------
S['l26-title'] = divider('l26-title', '26', 'LINK', 'Link', 'بدل ما تكتب اللينك بإيدك', 'Link and Navigation',
    'تتنقل بـ Link في Server Component، وبـ useRouter في Client Component.',
    'عملنا Routes كتير بس بنكتبها في الـ URL بإيدنا. اليوزر الحقيقي بيضغط على زرار.')
l26 = (title_box('LINK · USEROUTER') + '\n' +
       row2('<div style="flex:1;display:flex;flex-direction:column;gap:20px">' +
            code('&lt;Link&gt; · Server OK', [('&lt;Link href={`/blog/${category}/post`}&gt;', True), ('', False), ('&lt;Link href={{', False), ('  pathname: "/blog/news",', False), ('  query: { page: 1 },', False), ('}} replace&gt;', True)], 0, 24) + '</div>',
            '<div style="flex:1;display:flex;flex-direction:column;gap:20px">' +
            code('useRouter · Client only', [('"use client";', True), ('const router = useRouter();', False), ('', False), ('router.push("/");', False), ('router.replace("/");', True)], 0, 24) + '</div>') + '\n' +
       row2(card('PUSH', 'الافتراضي', 'كل صفحة بتتحط في الـ History، والـ Back يرجّعك.'),
            card('REPLACE', 'بعد الـ Login', 'بيشيل الصفحة اللي فاتت، فمفيش Back يرجّع للـ Login.', '#FF4B1F')))
S['l26-core'] = content('l26-core', l26, 'DAY 03 · L26', 'الـ Link Component جاهز في Next.js: بيوسّع الـ a tag، بيعمل Prefetching وClient-side navigation، وبيشتغل في Server Component عادي. الـ href يبدأ دايماً بـ / من الـ Root. للجزء المتغير استخدم Template literal بالـ Backtick. ولو فيه Query String، ابعت Object فيه pathname وquery بدل ما تركّبها بإيدك، وهو يعمل الـ Encoding. وفي الـ Inspect هتلاقي a tag عادي بالـ href الكامل، وده SEO friendly. كل Link بيتحط في الـ History، ولو عايز تشيله زي بعد الـ Login حط replace. ولو الـ Navigation بعد Logic زي Login، استخدم useRouter من next/navigation، بس جوه Client Component: router.push أو router.replace.', 28)

# ---------- L27 ----------
S['l27-title'] = divider('l27-title', '27', 'CORE ROUTES', 'تلات Routes', 'والـ Job Board بقى له شكل', 'Project Milestone Core Routes',
    'تعمل الـ Core Routes بتاعة المشروع: Home · ' + RLM + 'Jobs · ' + RLM + 'Job Details.',
    'كفاية تجارب. هنطبق على المشروع: الصفحة الرئيسية، قايمة الوظايف، وصفحة الوظيفة. الأول Discard All Changes علشان نشيل كل تجارب اليوم.')
cr = flow([tile('/', 'زرار Browse Jobs', '#F4F0E6'),
           tile('/jobs', 'قايمة الوظايف'),
           tile('/jobs/[id]', 'تفاصيل الوظيفة', dark=True)])
l27 = (title_box('CORE ROUTES') + '\n' + cr + '\n' +
       row2(tree([('app/page.tsx', 'Link بشكل زرار بـ Tailwind', False, '/'),
                  ('app/jobs/page.tsx', 'Card لـ Frontend Engineer', False, '/jobs'),
                  ('app/jobs/[id]/page.tsx', 'await params وتعرض الـ id', True, '/jobs/1')], 3),
            card('DISCARD', 'قبل ما تبدأ', 'Discard All Changes يشيل التجارب، وامسح الفولدرات الفاضية بإيدك.', '#FF4B1F')) + '\n' +
       bar('الشكل مؤقت دلوقتي، والـ Styling الحقيقي له يوم لوحده', '#FFD500'))
S['l27-core'] = content('l27-core', l27, 'DAY 03 · L27', 'من تابة Git اعمل Discard All Changes علشان ترجع للنسخة اللي معمولها Deploy، والفولدرات الفاضية امسحها بإيدك. اعمل app/jobs/page.tsx فيها JobsPage، وتحتها [id]/page.tsx فيها JobDetailsPage بـ Props فيها params: Promise of id، واعمل await. في الصفحة الرئيسية Link لـ /jobs مكتوب عليه Browse Jobs، وبـ Tailwind: bg-blue-500 وtext-white وpadding وrounded وhover:bg-blue-600 يبقى شكله زرار. Tailwind متركّب جاهز مع Next.js، وكل الـ Classes في الـ Docs. صفحة Jobs فيها Card: Frontend Engineer، Remote position، وزرار View job بيودّي على /jobs/1. وصفحة الوظيفة فيها Job description مؤقت. الشكل ده كله هيتغير بعدين.', 28)

# ---------- L28 ----------
ship = flow([tile('COMMIT', 'Core routes · Core jobs', '#F4F0E6'),
             tile('BUILD', 'Build complete في الـ Logs'),
             tile('LIVE', 'على wazifa.app', '#F4F0E6'),
             tile('TEST', 'جرّب كل Link بإيدك', dark=True)])
l28 = (title_box('SHIP IT') + '\n' + sub('الـ Domain · ' + RLM + 'GitHub · ' + RLM + 'Deploy جاهزين من بدري، فالـ Release بقى Commit واحد') + '\n' + ship + '\n' +
       row2(card('WHY TEST', 'ليه تجرّب فوق؟', 'الـ Dev على جهازك ممكن يكون عامل Cache، والـ Build الجديد يكشف المشكلة.', '#FF4B1F'),
            card('NOW', 'دلوقتي أسهل', 'لسه مفيش عملاء ولا Data، فأي غلطة تتصلّح في دقايق.')))
S['l28-ship'] = content('l28-ship', l28, 'DAY 03 · L28', 'هنا بتبان فايدة إننا خلصنا الـ Domain وGitHub والـ Deployment في الأول. خلصت الـ Core Routes؟ اعمل Commit وSync، وادخل DigitalOcean هتلاقي job-board-production بدأ Pipeline. افتح Build Logs لحد Build complete، وبعدين You are live. افتح wazifa.app وجرّب Browse Jobs وView job والـ Dynamic Route. التجربة على الـ Production مهمة، لأن الـ Dev ممكن يكون عامل Caching للـ Routes، والـ Fresh build ممكن يكشف مشكلة. ولسه مفيش عملاء، فالموضوع سهل.', 32)

# ---------- recap ----------
def tk(n, t, hl=False):
    bg = '#FF4B1F' if hl else '#FFD500'
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:30px;font-weight:700;text-align:center;background:{bg};border-bottom:4px solid #121212;padding:8px">{n}</p>'
            f'<p style="font-size:30px;font-weight:700;line-height:1.4;text-align:right;padding:18px 22px">{AR(t)}</p></div>')
recap = (h2('اللي خدناه في اليوم التالت', 84) + '\n' +
         '<div style="display:flex;flex-direction:row-reverse;gap:26px;align-self:stretch">\n' +
         tk('01', 'أي Component في app بيبدأ Server') +
         tk('02', 'use client للجزء التفاعلي بس') +
         tk('03', 'الفولدرات هي الـ Routes، وفيه Dynamic كمان') +
         tk('04', 'Link · ' + RLM + 'useRouter للتنقل بين الصفحات', True) +
         '\n</div>\n' +
         '<div style="display:flex;flex-direction:row-reverse;align-items:center">\n'
         '<div style="display:flex;flex-direction:row-reverse;align-items:center;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
         '<div style="display:flex;align-items:center;justify-content:center;width:110px;height:130px;background:#FFD500;border-left:4px solid #121212"><x-icon name="CheckCircle" style="color:#121212;width:64px;height:64px"></x-icon></div>'
         f'<div style="display:flex;flex-direction:column;align-items:center;padding:12px 40px"><p style="{MONO};font-size:44px;font-weight:700">DAY 3</p><p style="font-size:28px;font-weight:700">{AR("Core Routes على wazifa.app")}</p></div></div>\n'
         '<x-shape kind="arrow-left" style="background:#FF4B1F;border:4px solid #121212;width:220px;height:104px"></x-shape>\n'
         f'<div style="display:flex;flex-direction:column;align-items:center;background:#121212;border:4px solid #121212;box-shadow:8px 8px 0px #FF4B1F;padding:14px 52px"><p style="{MONO};font-size:44px;font-weight:700;color:#FFD500">DAY 4</p><p style="font-size:28px;font-weight:700;color:#F4F0E6">{AR("admin.wazifa.app في نفس المشروع")}</p></div>\n</div>\n' +
         '<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:20px;background:#FFD500;border:4px solid #121212;box-shadow:8px 8px 0px #121212;padding:14px 30px">'
         f'<p style="font-size:30px;font-weight:700">{AR("اختبر نفسك")}</p>'
         '<x-icon name="CheckCircle" style="color:#121212;width:44px;height:44px"></x-icon>'
         f'<p style="{MONO};font-size:26px;font-weight:700"><a href="https://yehia.tech/ar/course/nextjs-production-ready/learn/next-js-app-router"><span style="color:#121212">yehia.tech/ar/course/nextjs-production-ready/learn/next-js-app-router</span></a></p></div>')
S['day3-recap'] = content('day3-recap', recap, 'DAY 03 · RECAP', 'في Pages Router كل الصفحات كانت Client Components. في App Router الـ Component Server، ممكن يبقى async، وبيبعت HTML خلصان للـ Browser. أي useState أو useEffect تروح Client Component فوقه use client، وده Single responsibility. الـ Root Layout هي الـ Entry Point بدل index.html. فهمنا Nested وDynamic Routes، والـ Catch-all للفلاتر، والـ Search Params، وإنك تركّبهم مع بعض. والـ Navigation بـ Link أو useRouter، ومعاهم replace. وعملنا Core Routes بتاعة الـ Jobs وعملنا لها Deploy. المشكلة الجاية: لو عملنا /admin هيبقى مكشوف على wazifa.app. الصح نحطه في Subdomain زي admin.wazifa.app، ومن غير ما نعمل Project جديد: نفس الـ Deployment ونفس الـ Components والـ Database، وNext.js فيه Proxy جاهز يوزّع الـ Requests. ده اليوم الرابع. قبل ما تكمل، حل الـ Quiz على yehia.tech واختبر نفسك في الـ App Router.', 36)

order = ['cover', 'agenda', 'l20-title', 'l20-core', 'l20-server', 'l21-title', 'l21-core', 'l22-title', 'l22-core',
         'l23-title', 'l23-core', 'l24-title', 'l24-core', 'l25-title', 'l25-core', 'l26-title', 'l26-core',
         'l27-title', 'l27-core', 'l28-ship', 'day3-recap']
for sid in order:
    s = re.sub(r'<section id="[^"]+"', f'<section id="{sid}"', S[sid], count=1)
    open(os.path.join(OUT, 'slides', sid + '.html'), 'w', encoding='utf-8').write(s)
deck = {
    "v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-04T14:00:00Z"}, "lists": "css",
    "title": "Next.js 11 Days — Day 3: Routing",
    "order": order,
    "sections": {
        "s0": {"description": "Day 3 overview: routing in the App Router.", "start": "cover"},
        "s20": {"description": "Lecture 20: folders as routes, server and client components.", "start": "l20-title"},
        "s21": {"description": "Lecture 21: App Router compared with the old Pages Router.", "start": "l21-title"},
        "s22": {"description": "Lecture 22: the root layout as the entry point.", "start": "l22-title"},
        "s23": {"description": "Lecture 23: nested routes and nested layouts.", "start": "l23-title"},
        "s24": {"description": "Lecture 24: dynamic and catch-all routes.", "start": "l24-title"},
        "s25": {"description": "Lecture 25: search params and combining route types.", "start": "l25-title"},
        "s26": {"description": "Lecture 26: Link and useRouter navigation.", "start": "l26-title"},
        "s27": {"description": "Lecture 27: the job board's core routes.", "start": "l27-title"},
        "s28": {"description": "Lecture 28: ship and test on production.", "start": "l28-ship"},
        "s29": {"description": "Day 3 recap and what comes next.", "start": "day3-recap"}
    },
    "faces": {
        "ibm-plex-sans-arabic": {"family": "IBM Plex Sans Arabic", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap"},
        "space-mono": {"family": "Space Mono", "href": "https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap"}
    },
    "designSystems": []
}
json.dump(deck, open(os.path.join(OUT, 'deck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote', len(order))
