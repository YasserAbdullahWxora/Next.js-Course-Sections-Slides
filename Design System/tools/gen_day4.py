import os, re, sys, json

# Reuse the Day 3 helpers (which pull in the Day 2 ones): code, tree, row2, card, panel, step, tile, flow, ...
_here4 = os.path.dirname(os.path.abspath(__file__))
_src3 = open(os.path.join(_here4, 'gen_day3.py'), encoding='utf-8').read().split('\n# ---------- cover ----------')[0]
_src3 = _src3.replace("os.path.dirname(os.path.abspath(__file__))", repr(_here4))
exec(_src3)
_div3 = divider
divider = lambda *a: _div3(*a).replace('DAY 03 · L', 'DAY 04 · L')

S = {}
Y, O = '#FFD500', '#FF4B1F'

def col(*items, flex=1, gap=20):
    return f'<div style="flex:{flex};display:flex;flex-direction:column;gap:{gap}px">' + ''.join(items) + '</div>'

# ---------- cover ----------
cover = open(os.path.join(TPL, 'cover.html'), encoding='utf-8').read()
cover = cover.replace('>DAY 01<', '>DAY 04<').replace('>DAY 01 · FIRST DEPLOY<', '>DAY 04 · PROXY + ADMIN<')
cover = cover.replace('font-size:150px;font-weight:700;line-height:1.1;color:#F4F0E6;text-align:right">' + AR('أول Deploy'), 'font-size:104px;font-weight:700;line-height:1.1;color:#F4F0E6;text-align:right">' + AR('admin.wazifa.app'))
cover = cover.replace(AR('قبل أي Feature'), AR('في نفس المشروع'))
cover = cover.replace(AR('ملخص اليوم الأول'), AR('ملخص اليوم الرابع'))
cover = re.sub(r'<div style="display:flex;align-items:center;gap:28px">.*?</div>\n',
    '<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:28px">\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#121212;background:#F4F0E6;border:4px solid #D8D2C2;padding:14px 40px">REQUEST</p>\n'
    f'<p style="{MONO};font-size:40px;font-weight:700;color:#FFD500">←</p>\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#121212;background:#FFD500;padding:18px 44px">PROXY</p>\n'
    f'<p style="{MONO};font-size:40px;font-weight:700;color:#FFD500">←</p>\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#F4F0E6;background:#FF4B1F;padding:18px 44px">ADMIN</p>\n</div>\n', cover, count=1, flags=re.S)
cover = re.sub(r'<aside>.*?</aside>', '<aside>اليوم الرابع: نحل مشكلة اليوم التالت. الـ Admin مش هيبقى تحت /admin على wazifa.app، هيبقى على admin.wazifa.app، ومن نفس الـ Next.js Project ونفس الـ Deployment. هنستخدم الـ Proxy كبوابة، والـ Route Groups علشان نعزل الجزئين، والـ Logs علشان نلاقي المشاكل.</aside>', cover, flags=re.S)
S['cover'] = cover

# ---------- agenda ----------
def ag(n, ar, en, hdr):
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:40px;font-weight:700;text-align:center;background:{hdr};border-bottom:4px solid #121212;padding:6px">LECTURE {n}</p>'
            f'<div style="display:flex;flex-direction:column;gap:8px;padding:16px 22px"><p style="font-size:30px;font-weight:700;text-align:right">{AR(ar)}</p>'
            f'<p style="{MONO};font-size:24px;color:#6E6A60;text-align:right">{en}</p></div></div>')
agenda = (h2('النهارده الـ Admin ياخد بيته', 80) + '\n' +
          sub_box('Domain للناس، Subdomain للـ Admin، والاتنين Project واحد') + '\n' +
          row2(ag('31', 'البوابة', 'Next.js Proxy', Y), ag('32', 'الـ Rule مش بتشتغل؟', 'Deploy Proxy', O), ag('33', 'admin.wazifa.app', 'Admin Sub-domain', Y), gap=26) + '\n' +
          row2(ag('34', 'كل جزء في فولدره', 'Route Groups', O), ag('35', 'هيكل الـ Admin', 'Admin Routes', Y), ag('36', 'Deploy وتجربة', 'Ship It', O), gap=26) + '\n' +
          bar('وأهم درس في اليوم: الـ Logs بتقولك المشكلة فين', '#FFD500'))
S['agenda'] = content('agenda', agenda, 'DAY 04 · AGENDA', 'اليوم الرابع: الـ Admin يعيش فين؟ wazifa.app وadmin.wazifa.app الاتنين داخلين على نفس الـ Next.js Project ونفس الـ Deployment، وفي النص Proxy زي باب الشقة: يشوف إنت جاي منين ويدخّلك الأوضة الصح. وهنعزل الـ Routes بـ Route Groups، وده Modular Monolith. والأهم: Divide and conquer، وObservability من الـ Logs.', 30)

# ---------- L31 ----------
S['l31-title'] = divider('l31-title', '31', 'PROXY', 'كل Request', 'يعدّي على البوابة الأول', 'Next.js Proxy',
    'تعمل proxy.ts، وتوجّه الـ Request على حسب الـ Domain اللي جاي منه.',
    'الـ Proxy وسيط بيعدّي عليه الـ Request قبل أي حاجة: يدخّله، يطرده، أو يوجّهه لمكان تاني. في Next.js 16 بقى اسمه Proxy بدل Middleware.')
hosts = col(tile('wazifa.app', 'الناس اللي بتقدّم', '#F4F0E6'), tile('admin.wazifa.app', 'فريق الـ Admin', '#FFD500'), gap=18)
groups = col(tile('(app)', 'Jobs · ' + RLM + 'Home', '#F4F0E6'), tile('(admin)', 'Dashboard', '#FF4B1F'), gap=18)
gate = ('<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;background:#121212;border:4px solid #121212;box-shadow:8px 8px 0px #FF4B1F;padding:40px 16px">'
        f'<x-icon name="Lock" style="color:#FFD500;width:64px;height:64px"></x-icon><p style="{MONO};font-size:34px;font-weight:700;color:#FFD500">proxy.ts</p>'
        f'<p style="font-size:26px;font-weight:700;color:#F4F0E6;text-align:center">{AR("قبل أي Route")}</p></div>')
diag = ('<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:18px;align-self:stretch">' + hosts + ARROW + gate + ARROW + groups + '</div>')
l31 = (title_box('NEXT.JS PROXY') + '\n' + sub('Project واحد · ' + RLM + 'Deployment واحد، والبوابة بتقرر كل Request يروح فين') + '\n' + diag + '\n' +
       row2(card('REDIRECT', 'جرّبناه', 'لينك قديم زي /amazing-jobs يروح /jobs بدل 404.', mono_line='matcher: ["/amazing-jobs/:path*"]'),
            card('NOT ONLY NEXT', 'Concept عام', 'زي Reverse Proxy · ' + RLM + 'Nginx، بس جاهز جوه Next.js.', '#FF4B1F')))
S['l31-core'] = content('l31-core', l31, 'DAY 04 · L31', 'في Next.js 16 الـ Middleware بقى اسمه Proxy. الفكرة: Run code before a request is completed: تعمل Redirect أو Rewrite أو تعدّل الـ Request والـ Response. بتعمل ملف proxy.ts في الـ Root. جربنا مثال الـ Docs: أي حد يدخل /amazing-jobs يتحول لـ /jobs. شيلنا الملف فطلع 404، رجّعناه فاشتغل. ده مفيد لو لينك قديم متسجل في Google واتغير. والـ Matcher ممكن يبقى Array. والـ console.log بيطلع في الـ Terminal بتاع السيرفر مش في الـ Browser، وده دليل إن الـ Proxy بيشتغل قبل أي Component.', 30)

px = code('proxy.ts', [
    ('export function proxy(request: NextRequest) {', False),
    ('  const host = (request.headers.get("host") ?? "").toLowerCase();', False),
    ('  const { pathname } = request.nextUrl;', False),
    ('  const isAdminHost = host === "admin.wazifa.app";', True),
    ('  const isMainDomain = host === "wazifa.app";', True),
    ('  if (isAdminHost && !pathname.startsWith("/dashboard"))', True),
    ('    return NextResponse.redirect(new URL("/dashboard", request.url));', False),
    ('  if (isMainDomain && pathname.startsWith("/dashboard"))', False),
    ('    return NextResponse.redirect(new URL("/", request.url));', False),
    ('  return NextResponse.next();', False),
    ('}', False)], 1, 24)
l31c = (title_box('TWO RULES') + '\n' + row2(px) + '\n' +
        row2(card('ADMIN HOST', 'Rule 1', 'جاي من admin.wazifa.app؟ وديه على /dashboard.'),
             card('MAIN DOMAIN', 'Rule 2', 'جاي من wazifa.app ورايح /dashboard؟ رجّعه على /.', '#FF4B1F')))
S['l31-code'] = content('l31-code', l31c, 'DAY 04 · L31', 'هنجيب الـ host من الـ Headers، ولو null خليه string فاضي، وtoLowerCase علشان Capital وSmall يبقوا واحد. وبعدين nextUrl والـ pathname، اللي هو اللي بعد الـ Domain. Rule 1: لو الـ Host هو admin.wazifa.app وديه الـ Dashboard. Rule 2 عكسها: لو wazifa.app وبيحاول يدخل /dashboard، اطرده على الصفحة الرئيسية. لو مفيش Rule اتطبقت: NextResponse.next(). عملنا app/dashboard/page.tsx فيها Admin Dashboard، وتحتها dashboard/jobs. الكود اللي على السلايد هو النسخة النهائية بعد إصلاح المشاكل اللي هتشوفها في L33: المقارنة بـ === بدل includes، وشرط إن الـ pathname مش /dashboard أصلاً.', 32)

# ---------- L32 ----------
S['l32-title'] = divider('l32-title', '32', 'MATCHER', 'الـ Rule موجودة', 'بس مش بتشتغل؟', 'Ship it Deploy proxy',
    'تفهم الـ Matcher، وتخلّي الـ Proxy يعدّي على كل الصفحات ما عدا الـ Static.',
    'عملنا Deploy ودخلنا /dashboard من wazifa.app ودخلت عادي، رغم إن الـ Rule موجودة. الـ Logs قالت السبب.')
mt = code('proxy.ts · config', [
    ('export const config = {', False),
    ('  matcher: [', False),
    ('    "/((?!api|_next/static|_next/image|sw\\\\.js|favicon\\\\.ico).*)",', True),
    ('  ],', False),
    ('};', False)], 1, 26)
l32 = (title_box('THE MATCHER') + '\n' + sub('الـ Proxy بيشتغل بس على اللي الـ Matcher بيقوله') + '\n' + row2(mt) + '\n' +
       row2(card('BEFORE', 'Route معين', 'الـ Matcher كان فيه /amazing-jobs بس، فـ /dashboard عدّت من غير Rule.', '#FF4B1F'),
            card('AFTER', 'كل حاجة', 'كل الصفحات تعدّي، ما عدا الـ API · ' + RLM + 'الملفات الـ Static.'),
            card('LOGS', 'Runtime Logs', 'الـ console.log بيبان في DigitalOcean، ومنه عرفنا.', '#121212', dark=True)))
S['l32-core'] = content('l32-core', l32, 'DAY 04 · L32', 'عملنا Commit: Add proxy rules. في الـ Build هتلاقي Proxy (Middleware) ضمن الملفات، وده دليل إنه اشتغل. دخلنا /dashboard من wazifa.app فدخلت. فتحنا Runtime Logs: آخر حاجة ظهرت كانت amazing-jobs، يعني الـ Proxy مشتغلش على /dashboard، لأن الـ Matcher فيه Routes معينة. الصح إن الـ Proxy يعدّي على كل الترافيك زي أي Reverse Proxy أو Nginx، لأنه بكرة هيعمل Validate للـ Authentication. وبنستبعد الـ API والـ Static والـ Images من الـ Docs، وزودنا sw.js والـ favicon. الـ Static متكيّش ومش محتاج Rule. الـ Regex مش لازم تحفظه، اسأل الـ AI يراجعه. بعد Deploy تاني: /dashboard بتطردك، والـ Log بيقول is main domain, redirecting to home.', 28)

# ---------- L33 ----------
S['l33-title'] = divider('l33-title', '33', 'SUBDOMAIN', 'Too many redirects', 'والـ Logs قالت السبب', 'Configure Admin Sub-domain',
    'تضيف admin.wazifa.app، وتصلّح الـ Redirect Loop وإنت بتقرا الـ Logs.',
    'الشهادة بتاعة Cloudflare فيها *.wazifa.app، فأي Subdomain جديد بياخد HTTPS على طول. فاضل نضيفه على DigitalOcean وCloudflare.')
sd = flow([tile('ADD DOMAIN', 'admin.wazifa.app على DigitalOcean', '#F4F0E6'),
           tile('CNAME', 'admin على Cloudflare · ' + RLM + 'Proxied'),
           tile('*.wazifa.app', 'الشهادة جاهزة', dark=True)])
def bug(n, what, fix, hdr):
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<div style="display:flex;flex-direction:row-reverse;justify-content:space-between;align-items:center;background:{hdr};border-bottom:4px solid #121212;padding:10px 20px"><p style="{MONO};font-size:28px;font-weight:700">BUG {n}</p></div>'
            f'<p style="font-size:26px;font-weight:700;line-height:1.4;text-align:right;padding:14px 20px 6px">{AR(what)}</p>'
            f'<p style="{MONO};font-size:24px;font-weight:700;color:#C73A14;text-align:right;padding:0px 20px 14px;white-space:nowrap">{fix}</p></div>')
l33 = (title_box('ADMIN SUBDOMAIN') + '\n' + sd + '\n' +
       row2(bug('01', 'الـ Admin بيتحوّل لـ /dashboard وهو عليها أصلاً', '&amp;&amp; !pathname.startsWith("/dashboard")', Y),
            bug('02', 'includes بتطلع true لـ admin.wazifa.app كمان', 'host === "wazifa.app"', O),
            bug('03', 'الـ favicon اتعمله Redirect', 'matcher: favicon\\\\.ico', Y), gap=24) + '\n' +
       bar('الـ Log بيتكرر؟ يبقى فيه Loop. اقرا الـ Logs قبل ما تخمّن', '#FFD500'))
S['l33-core'] = content('l33-core', l33, 'DAY 04 · L33', 'من Networking على DigitalOcean: Add Domain admin.wazifa.app. المرة دي طلب CNAME، فضفناه في Cloudflare باسم admin بيشاور على لينك الـ App، وProxied. دخلنا admin.wazifa.app فطلع ERR_TOO_MANY_REDIRECTS. في Runtime Logs لقينا redirecting to dashboard بيتكرر من غير نهاية: كل Redirect Request جديد بيعدّي على الـ Proxy تاني، والشرط بيتحقق تاني. الحل: نضيف إن الـ pathname مش /dashboard. بعد Deploy لقينا Ping pong: الـ Admin يودّي على الـ Main والـ Main يرجّع للـ Admin، لأن host.includes("wazifa.app") صحيحة لـ admin.wazifa.app كمان. الحل: === بدل includes. وآخر حاجة الـ favicon كان بيتحول، فشلناه من الـ Matcher. غلطات صغيرة زي دي ممكن تعمل Incident في Production حقيقي. من غير الـ Log كنت هتخمن: Cloudflare؟ DigitalOcean؟ الـ Subdomain؟', 26)

# ---------- L34 ----------
S['l34-title'] = divider('l34-title', '34', 'ROUTE GROUPS', 'فولدر بين قوسين', 'مش بيظهر في اللينك', 'Route Groups Why + How',
    'تنظّم المشروع بـ Route Groups: الـ Admin في جزء، والـ App في جزء.',
    'Route Groups في الـ Docs: Folder convention بتنظم الـ Routes حسب الـ Category أو الـ Team. الفولدر بين Parentheses مبيدخلش في الـ URL.')
l34 = (title_box('ROUTE GROUPS') + '\n' + sub('Modular Monolith: قالب واحد، وكل جزء معزول جواه') + '\n' +
       row2(tree([('app/layout.tsx', 'Root Layout: سيبها زي ما هي', False, ''),
                  ('app/(app)/page.tsx', 'الصفحة الرئيسية', False, '/'),
                  ('app/(app)/jobs', 'الوظايف للناس', False, '/jobs'),
                  ('app/(admin)/dashboard', 'الـ Admin', True, '/dashboard'),
                  ('app/(admin)/dashboard/jobs', 'إدارة الوظايف', True, '/dashboard/jobs')], 3),
            col(card('SAME PATH', 'ممنوع', 'نفس الـ Path في Groupين = Error.', '#FF4B1F'),
                card('/dashboard/jobs', 'مسموح', 'غير /jobs، لأنها تحت /dashboard.'), flex=2, gap=24)))
S['l34-core'] = content('l34-core', l34, 'DAY 04 · L34', 'عملنا جوه app فولدر (admin) ونقلنا فيه dashboard، وفولدر (app) ونقلنا فيه jobs والـ page الرئيسية، ووافقنا على Update imports. الـ Root Layout متتغيرش لأنها الـ Entry Point. ممكن كل Group ياخد Layout بتاعه بعدين، والتنقل بين Layouts مختلفة بيعمل Full page load. ممنوع نفس الـ URL في Groupين، زي about هنا وabout هناك. بس /dashboard/jobs مختلفة عن /jobs، فمفيش مشكلة. لو كلمة (app) ملخبطاك سمّيها client أو public أو website. ولو حصل تداخل بين الـ Concerns، ارجع خطوة وفكّر في الـ Business تاني.', 30)

# ---------- L35 ----------
S['l35-title'] = divider('l35-title', '35', 'ADMIN ROUTES', 'هيكل الـ Admin', 'قبل أي Business Logic', 'Project Milestone Admin Routes',
    'تعمل Routes الـ Admin للـ Jobs · ' + RLM + 'Applications، من غير تصميم لسه.',
    'زي ما عملنا صفحات الوظايف للناس، هنعمل الهيكل بتاع إدارتها: إضافة وظيفة، تعديلها، ومراجعة الطلبات. الـ Users بعدين.')
l35 = (title_box('ADMIN ROUTES') + '\n' + sub('كل الصفحات تحت /dashboard، وكل صفحة فيها Link تجريبي') + '\n' +
       row2(tree([('jobs/page.tsx', 'كل الوظايف', False, ''),
                  ('jobs/new', 'وظيفة جديدة', False, ''),
                  ('jobs/[jobId]', 'تفاصيل الوظيفة', True, ''),
                  ('jobs/[jobId]/edit', 'تعديل الوظيفة', False, '')]),
            tree([('applications/page.tsx', 'كل الطلبات', False, ''),
                  ('applications/[applicationId]', 'تفاصيل الطلب', True, ''),
                  ('[applicationId]/review', 'تقرر في الطلب', False, '')])) + '\n' +
       row2(card('NAMING', 'اسم واضح', 'jobId بدل id. لما الـ Params تكتر هتفرق معاك.', mono_line='camelCase'),
            card('USERS', 'مؤجّلة', 'التسجيل والصلاحيات ليهم قصة لوحدهم.', '#FF4B1F')))
S['l35-core'] = content('l35-core', l35, 'DAY 04 · L35', 'تحت dashboard/jobs عملنا new/page.tsx فيها NewJobPage، و[jobId]/page.tsx فيها JobDetailsPage بـ Props وawait params، وتحتها edit/page.tsx لأن التعديل على وظيفة معينة فلازم الـ jobId يكون في الـ Route. كان ممكن الـ Edit يبقى Popup، بس Route أحسن. وتحت dashboard/applications عملنا [applicationId]/page.tsx وتحتها review/page.tsx علشان نغيّر الـ Status. سمّيناها jobId وapplicationId بـ camelCase بدل id. الـ Users مؤجّلة. وحطينا Links تجريبية بـ Tailwind: Jobs وApplications في الـ Dashboard، وNew job، وEdit، وReview application، وBack to jobs. الهدف نتأكد إن الـ Structure شغال قبل ما نحط Business logic أو UI.', 28)

# ---------- L36 ----------
ship = flow([tile('COMMIT', 'Admin basic routes', '#F4F0E6'),
             tile('BUILD', 'الـ Groups مش بتبان في الـ Build'),
             tile('wazifa.app', '/dashboard بيطردك', '#F4F0E6'),
             tile('admin.wazifa.app', 'كل Link شغال', dark=True)])
l36 = (title_box('SHIP IT') + '\n' + sub('نفس الخطوات كل مرة: Commit، تفتح الـ Logs، وتجرب بإيدك') + '\n' + ship + '\n' +
       row2(card('CLIENT', 'متأمّن', 'مفيش أي صفحة Admin مكشوفة على wazifa.app.'),
            card('ADMIN', 'جرّب الكل', 'Jobs · New · Edit · Applications · Review · Back.', '#FF4B1F')))
S['l36-ship'] = content('l36-ship', l36, 'DAY 04 · L36', 'المفروض دلوقتي إنت حافظ الخطوات: Commit باسم Day 4 admin basic routes، وتتفرج على الـ Pipeline والـ Build Logs. في الـ Build هتلاقي الـ Routes الجديدة تحت dashboard، والـ Route Groups مش بتظهر لأنها تنظيم بس. جرّب wazifa.app: كله شغال، و/dashboard و/dashboard/jobs بيطردوك. جرّب admin.wazifa.app: الـ Dashboard، Jobs، New job، Job 1، Edit، Back to jobs، Applications، Application 1، Review، Back to application. و/jobs بتاعة الـ Client بترجّعك على الـ Dashboard. الـ Proxy شغال، والـ Routes شغالة، والـ Grouping شغال.', 32)

# ---------- recap ----------
def tk(n, t, hl=False):
    bg = '#FF4B1F' if hl else '#FFD500'
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:30px;font-weight:700;text-align:center;background:{bg};border-bottom:4px solid #121212;padding:8px">{n}</p>'
            f'<p style="font-size:30px;font-weight:700;line-height:1.4;text-align:right;padding:18px 22px">{AR(t)}</p></div>')
recap = (h2('اللي خدناه في اليوم الرابع', 84) + '\n' +
         '<div style="display:flex;flex-direction:row-reverse;gap:26px;align-self:stretch">\n' +
         tk('01', 'الـ Proxy بوابة بتوجّه كل Request') +
         tk('02', 'الـ Matcher على كل حاجة ما عدا الـ Static') +
         tk('03', 'الـ Logs بتوريك المشكلة فين') +
         tk('04', 'Route Groups: مشروع واحد وأجزاء معزولة', True) +
         '\n</div>\n' +
         '<div style="display:flex;flex-direction:row-reverse;align-items:center">\n'
         '<div style="display:flex;flex-direction:row-reverse;align-items:center;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
         '<div style="display:flex;align-items:center;justify-content:center;width:110px;height:130px;background:#FFD500;border-left:4px solid #121212"><x-icon name="CheckCircle" style="color:#121212;width:64px;height:64px"></x-icon></div>'
         f'<div style="display:flex;flex-direction:column;align-items:center;padding:12px 40px"><p style="{MONO};font-size:44px;font-weight:700">DAY 4</p><p style="font-size:28px;font-weight:700">{AR("admin.wazifa.app شغال")}</p></div></div>\n'
         '<x-shape kind="arrow-left" style="background:#FF4B1F;border:4px solid #121212;width:220px;height:104px"></x-shape>\n'
         f'<div style="display:flex;flex-direction:column;align-items:center;background:#121212;border:4px solid #121212;box-shadow:8px 8px 0px #FF4B1F;padding:14px 52px"><p style="{MONO};font-size:44px;font-weight:700;color:#FFD500">DAY 5</p><p style="font-size:28px;font-weight:700;color:#F4F0E6">{AR("تصميم الشاشات")}</p></div>\n</div>\n' +
         bar('لسه مفيش Login. وجّهنا كل واحد للأوضة الصح، والقفل بعدين', '#FFD500'))
S['day4-recap'] = content('day4-recap', recap, 'DAY 04 · RECAP', 'الـ Proxy بوابة بتعمل Routing للترافيك على حسب Rules. الفكرة مش خاصة بـ Next.js: فيه Reverse Proxy Servers زي Nginx. admin.wazifa.app بيروح للـ Admin Routes، وwazifa.app بيروح للـ App بس. لسه معملناش Authentication، بس كل واحد بيدخل الأوضة الصح، والقفل بعدين. Route Groups خلّت المشروع Modular Monolith: (admin) و(app) معزولين، وبيشتركوا في الـ Components والـ Layout والـ Styling. البديل كان Project منفصل للـ Admin، وده محتاجه لما المشروع يكبر ويبقى فيه Teams. الـ Proxy لازم يتجرب على الاستضافة لأن الـ Rules على الـ Domain الحقيقي. الـ Logs كشفت الـ Loop والـ includes. وعملنا هيكل الـ Admin قبل الـ Business logic، علشان أي مشكلة جاية تبقى في الـ Logic مش في الـ Proxy أو الـ Routes. Divide and conquer. بكرة: تصميم الشاشات.', 36)

order = ['cover', 'agenda', 'l31-title', 'l31-core', 'l31-code', 'l32-title', 'l32-core', 'l33-title', 'l33-core',
         'l34-title', 'l34-core', 'l35-title', 'l35-core', 'l36-ship', 'day4-recap']
for sid in order:
    s = re.sub(r'<section id="[^"]+"', f'<section id="{sid}"', S[sid], count=1)
    open(os.path.join(OUT, 'slides', sid + '.html'), 'w', encoding='utf-8').write(s)
deck = {
    "v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-04T14:30:00Z"}, "lists": "css",
    "title": "Next.js 11 Days — Day 4: Proxy + Admin",
    "order": order,
    "sections": {
        "s0": {"description": "Day 4 overview: one project serving the app and the admin subdomain.", "start": "cover"},
        "s31": {"description": "Lecture 31: the Next.js proxy and the two host rules.", "start": "l31-title"},
        "s32": {"description": "Lecture 32: deploying the proxy and fixing the matcher.", "start": "l32-title"},
        "s33": {"description": "Lecture 33: the admin subdomain and debugging redirects from the logs.", "start": "l33-title"},
        "s34": {"description": "Lecture 34: route groups for the app and the admin.", "start": "l34-title"},
        "s35": {"description": "Lecture 35: the admin route structure.", "start": "l35-title"},
        "s36": {"description": "Lecture 36: ship and test both hosts.", "start": "l36-ship"},
        "s37": {"description": "Day 4 recap and what comes next.", "start": "day4-recap"}
    },
    "faces": {
        "ibm-plex-sans-arabic": {"family": "IBM Plex Sans Arabic", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap"},
        "space-mono": {"family": "Space Mono", "href": "https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap"}
    },
    "designSystems": []
}
json.dump(deck, open(os.path.join(OUT, 'deck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote', len(order))
