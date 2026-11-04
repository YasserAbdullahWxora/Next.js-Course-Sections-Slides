import os, re, sys, json

# Reuse the Day 4 helpers (which pull in Day 3 and Day 2): code, tree, row2, col, card, tile, flow, ...
_here5 = os.path.dirname(os.path.abspath(__file__))
_src4 = open(os.path.join(_here5, 'gen_day4.py'), encoding='utf-8').read().split('\n# ---------- cover ----------')[0]
_src4 = _src4.replace("os.path.dirname(os.path.abspath(__file__))", repr(_here5))
exec(_src4)
_div4 = divider
divider = lambda *a: _div4(*a).replace('DAY 04 · L', 'DAY 05 · L')

S = {}
Y, O = '#FFD500', '#FF4B1F'
TW = lambda s=56: logo('tailwindcss', '#06B6D4', 'Tailwind CSS', s)
SH = lambda s=56: logo('shadcnui', '#121212', 'shadcn/ui', s)
NX = lambda s=56: logo('nextdotjs', '#121212', 'Next.js', s)

# ---------- cover ----------
cover = open(os.path.join(TPL, 'cover.html'), encoding='utf-8').read()
cover = cover.replace('>DAY 01<', '>DAY 05<').replace('>DAY 01 · FIRST DEPLOY<', '>DAY 05 · DESIGN SYSTEM<')
cover = cover.replace(AR('أول Deploy'), AR('الـ Theme الأول'))
cover = cover.replace('font-size:150px;font-weight:700;line-height:1.1', 'font-size:120px;font-weight:700;line-height:1.1')
cover = cover.replace(AR('قبل أي Feature'), AR('وبعدين الشاشات'))
cover = cover.replace(AR('ملخص اليوم الأول'), AR('ملخص اليوم الخامس'))
cover = re.sub(r'<div style="display:flex;align-items:center;gap:28px">.*?</div>\n',
    '<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:28px">\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#121212;background:#F4F0E6;border:4px solid #D8D2C2;padding:14px 40px">TAILWIND</p>\n'
    f'<p style="{MONO};font-size:40px;font-weight:700;color:#FFD500">←</p>\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#121212;background:#FFD500;padding:18px 44px">SHADCN</p>\n'
    f'<p style="{MONO};font-size:40px;font-weight:700;color:#FFD500">←</p>\n'
    f'<p style="{MONO};font-size:36px;font-weight:700;color:#F4F0E6;background:#FF4B1F;padding:18px 44px">LAYOUT</p>\n</div>\n', cover, count=1, flags=re.S)
cover = re.sub(r'<aside>.*?</aside>', '<aside>اليوم الخامس: المشروع شغال بس شكله مش مقبول حتى للعرض. النهارده نحط Design System: الـ Tokens من Tailwind والـ Components من shadcn، ونختار Design Style، ونستعين بالـ AI صح علشان يطلع لنا Theme. وفي الآخر Layout شغالة للـ Client بـ Header وFooter، وللـ Admin بـ Sidebar.</aside>', cover, flags=re.S)
S['cover'] = cover

# ---------- agenda ----------
def ag(n, ar, en, hdr):
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:38px;font-weight:700;text-align:center;background:{hdr};border-bottom:4px solid #121212;padding:6px">LECTURE {n}</p>'
            f'<div style="display:flex;flex-direction:column;gap:8px;padding:16px 22px"><p style="font-size:30px;font-weight:700;text-align:right">{AR(ar)}</p>'
            f'<p style="{MONO};font-size:24px;color:#6E6A60;text-align:right">{en}</p></div></div>')
agenda = (h2('الشكل بقى ليه نظام', 80) + '\n' +
          sub_box('Tokens · ' + RLM + 'Components · ' + RLM + 'Style، وبعدين الـ Layout') + '\n' +
          row2(ag('39', 'العدّة كلها', 'Tailwind CSS v4', Y), ag('40', 'زرار جاهز تلوّنه', 'shadcn/ui', O), ag('41', 'لغة واحدة للفريق', 'Design System', Y), ag('42', 'اختار الـ Look', 'Design Styles + AI', O), gap=26) + '\n' +
          row2(ag('43', 'الـ Theme يدخل المشروع', 'Tailwind Theme', O), ag('44', 'Layout جوه Layout', 'Layouts', Y), ag('45', 'Header · ' + RLM + 'Footer', 'Client Layout', O), ag('46', 'Sidebar للـ Admin', 'Admin Layout', Y), gap=26) + '\n' +
          bar('آخر اليوم: Brutal Theme شغال على الدومينين', '#FFD500'))
S['agenda'] = content('agenda', agenda, 'DAY 05 · AGENDA', 'اليوم الخامس: عندنا Routes وProxy وDeploy، بس مفيش حاجة شكلها ينفع يتعرض. هنفهم Tailwind كـ Utility-first، وshadcn كـ Abstract Components، ويعني إيه Design System. وبعدين نختار Design Style ونطلّع Theme بالـ AI، وندخّله المشروع، ونعمل Layout للـ Client وللـ Admin.', 30)

# ---------- L39 ----------
S['l39-title'] = divider('l39-title', '39', 'TAILWIND', 'مفيش زرار جاهز', 'فيه عدّة تبني بيها', 'Tailwind CSS v4 Utility-First Styling',
    'تفهم يعني إيه Utility-first، وليه Tailwind مش بيخلّي المواقع شبه بعض.',
    'Tailwind بيجي مع Next.js من الأول عن طريق PostCSS. تعريفه: Utility-first CSS framework مليان Classes زي flex وpt-4 وtext-center، بتركّبها في الـ Markup.')
tw = code('className', [
    ('<div className="flex items-center gap-4 p-6', False),
    ('  rounded-xl shadow-lg', False),
    ('  bg-white dark:bg-slate-800', True),
    ('  hover:bg-sky-700 sm:grid-cols-3">', True)], 3, 26)
l39 = (title_box('UTILITY-FIRST') + '\n' + sub('كل Class بتعمل حاجة واحدة، وإنت اللي بتركّب الشكل') + '\n' +
       row2(card('BOOTSTRAP', 'مقيّد', 'نفس الزرار ونفس اللون في كل المواقع.', '#FF4B1F', mono_line='class="btn btn-primary"'),
            col(tw, flex=2)) + '\n' +
       row2(card('DARK MODE', 'جاهز', 'حط dark قبل أي Class.', mono_line='dark:bg-slate-800'),
            card('HOVER', 'من غير JS', 'حط hover على أي Element.', mono_line='hover:bg-sky-700'),
            card('RESPONSIVE', 'Breakpoints', 'بتكتب sm أو md من غير Media Query.', '#121212', dark=True, mono_line='sm:grid-cols-3')))
S['l39-core'] = content('l39-core', l39, 'DAY 05 · L39', 'Bootstrap بيديك Components جاهزة: btn-primary لونه أزرق، فكل المواقع بقت شبه بعض. Tailwind بيديك Utilities: Spacing وLayout وColors وTypography، وإنت تركّب. مثال الـ Docs: flex وgap وrounded-xl وshadow-lg وoutline، وفي الـ Dark Mode بيقلب bg-slate-800 ومن غير ولا سطر CSS. ليه ده كويس؟ مش محتاج تفكر في Class names ولا Selectors، وتشيل Class من غير ما حاجة تانية تبوظ. والـ Responsive جاهز: grid-cols-2 وعلى sm بقى 3. التحدي: Utilities من غير نظام هتسرح بخيالك، وده اللي الـ Design System هيحله.', 30)

# ---------- L40 ----------
S['l40-title'] = divider('l40-title', '40', 'SHADCN', 'زرار من غير لون', 'وإنت اللي تلوّنه', 'Installing & Configuring shadcn/ui',
    'تنزّل shadcn، وتضيف Button، وتغيّر لونه في كل المشروع من مكان واحد.',
    'Next.js للـ Routing والسيرفر، Tailwind للـ Styling، وshadcn بيديك Abstract Components مبنية على Tailwind. هو بيقول عن نفسه: Foundation for your design system.')
stack = flow([tile('Next.js', 'Routing · ' + RLM + 'Server', '#F4F0E6', icon=NX(52)),
              tile('Tailwind', 'Utilities', '#F4F0E6', icon=TW(52)),
              tile('shadcn/ui', 'Abstract Components', '#FFD500', icon=SH(52))])
cmd = code('Terminal', [
    ('npx shadcn@latest init        # Base color: Neutral', False),
    ('npx shadcn@latest add button  # components/ui/button.tsx', True),
    ('<Button variant="destructive">Browse Jobs</Button>', False)], 1, 24)
l40 = (title_box('SHADCN/UI') + '\n' + stack + '\n' + row2(cmd) + '\n' +
       row2(card('ONLY WHAT YOU NEED', 'مش كل حاجة', 'بتضيف الـ Component اللي هتستخدمه بس.'),
            card('ONE VARIABLE', 'globals.css', 'غيّر اللون مرة، والزرار يتغيّر في كل حتة.', '#FF4B1F', mono_line='--destructive: oklch(...)')))
S['l40-core'] = content('l40-core', l40, 'DAY 05 · L40', 'npx shadcn@latest init: بيكتشف إنك على Next.js وTailwind v4، ويسألك عن الـ Base color، اخترنا Neutral. بيعدّل globals.css ويحط Variables، ويضيف lib/utils فيها cn مع tailwind-merge وclsx علشان يدمج الـ Classes. ومبني على Radix UI. بعدها npx shadcn@latest add button فيعمل components/ui/button.tsx فيه Variants: destructive وoutline وsecondary وghost وlink. bg-destructive مش موجودة في Tailwind، دي Variable عرّفها shadcn في globals.css بـ OKLCH. غيّرنا اللون لـ Pink وبعدين Turquoise، والزرار اتغير فوراً. لو اللون ما اتغيرش وقّف السيرفر، ولو لسه npm run build. كل أدوات الـ AI زي Lovable وv0 وBolt بتستخدم Tailwind وshadcn، لأن النظام واضح فالـ AI ما بيهلوسش.', 30)

# ---------- L41 ----------
S['l41-title'] = divider('l41-title', '41', 'DESIGN SYSTEM', 'الأحمر؟ أنهي أحمر؟', 'اتفقوا على اسم', 'Design System Fundamentals',
    'تعرف الـ Design System بيتكوّن من إيه، وإيه هدفه الأساسي.',
    'بدل ما الـ UI Designer يقول للـ Frontend Engineer «استخدم الأحمر»، يتفقوا على اسم زي destructive، ونفس الاسم موجود في Figma وفي ملف الـ Theme.')
ds = ('<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:18px;align-self:stretch">' +
      tile('DESIGN TOKENS', 'destructive · ' + RLM + 'size-m · ' + RLM + 'background', '#FFD500') +
      f'<p style="{MONO};font-size:56px;font-weight:700">+</p>' +
      tile('UI COMPONENTS', 'زرار بـ Variant اسمها destructive', '#F4F0E6') + ARROW +
      tile('UI CONSISTENCY', 'نفس الشكل في كل شاشة', dark=True) + '</div>')
l41 = (title_box('DESIGN SYSTEM') + '\n' + sub('اسم متفق عليه بدل «أحمر غامق شوية»') + '\n' + ds + '\n' +
       row2(card('TAILWIND', 'التوكنز', 'الـ Variable بتبقى Class جاهزة.', mono_line='bg-destructive'),
            card('SHADCN', 'الـ Components', 'Variants بتترجم للتوكنز.'),
            card('globals.css', 'متتلمسش', 'التغيير قرار فريق، مش مزاج.', '#FF4B1F')) + '\n' +
       bar('الهدف: زرار الـ Delete شكله واحد في كل شاشة', '#FFD500'))
S['l41-core'] = content('l41-core', l41, 'DAY 05 · L41', 'الـ Design System ليه ركنين. الأول Design Tokens: Variables متفق عليها، زي destructive للون معين، أو Size M لحجم 40rem، والاسم واحد في Figma وفي الكود. التاني UI Components: الزرار بيستخدم Variant اسمها destructive أو danger، والـ Component مش مهتم بالرقم، مهتم بالاسم. الاتنين مع بعض بيدّوك الهدف الأساسي: UI Consistency، يعني زرار الـ Delete في كل شاشة ليه نفس اللون والحجم والـ Hover والـ Focus. Tailwind بيدّيك طريقة تعرّف بيها الـ Tokens، وshadcn بيدّيك Components بتستخدمها. وملف globals.css ده متلمسوش طول المشروع إلا لو الـ Stakeholders قرروا يغيّروا الـ Look كله.', 30)

# ---------- L42 ----------
S['l42-title'] = divider('l42-title', '42', 'DESIGN STYLES', 'المستخدم بيحس', 'بس مش هيعرف يوصف', 'Design Styles & AI Layout Workflow',
    'تعرف أشهر الـ Design Styles، وتستخدم اسمها كـ Keyword مع الـ AI.',
    'لو شغال لوحدك مش هتعيّن UI Team. الـ AI بيطلّع لك Design System بسرعة، بشرط تعرف تقوله عايز إيه. والكلمة السحرية هي اسم الـ Style.')
st = lambda h, ar, bg='#F4F0E6', dark=False: tile(h, ar, bg, dark=dark)
styles = row2(st('FLAT', 'بسيط ومألوف، ومن غير عمق'), st('GLASSMORPHISM', 'زجاج شفاف · ' + RLM + 'Gradients', '#F4F0E6'),
              st('BRUTALISM', 'Borders تقيلة وجريء', '#FFD500'), gap=24)
wf = flow([tile('ChatGPT', 'اكتب Prompt بالـ Style', '#F4F0E6'),
           tile('Lovable', 'يطلّع Client · ' + RLM + 'Admin'),
           tile('TOKENS', 'خد الألوان والـ Components', dark=True)])
l42 = (title_box('DESIGN STYLES') + '\n' + styles + '\n' + wf + '\n' +
       bar('اخترنا Brutalism لـ wazifa.app: الشكل بيقول «إحنا مختلفين»', '#FFD500'))
S['l42-core'] = content('l42-core', l42, 'DAY 05 · L42', 'موقع Tilda Education فيه أشهر الـ Web Design Styles: Minimalism، Brutalism وNeo-brutalism، Constructivism، Swiss، Editorial، Hand-drawn، Retro، Flat، Bento. الـ Flat هو 90% من المواقع اللي شفتها من 2005 لـ 2015. طلبنا من ChatGPT يكتب Prompt لـ Job Board بـ Flat Design فيه Client App وAdmin HR وShared Components وSample Data، وحطيناه في Lovable. Lovable بيبني بـ React وTailwind وshadcn، والـ Free Credits بتتجدد كل يوم. جرّبنا نفس الـ Prompt بـ Glassmorphism، وبعدين Brutalism: High contrast، Hard edges، Thick borders، Monospace fonts. التلاتة كل واحد في عالم. Functional بس؟ ابدأ بالـ Flat. عايز Modern؟ Glassmorphism. عايز جرأة؟ Brutalism. وممكن تعمل Mix.', 30)

# ---------- L43 ----------
S['l43-title'] = divider('l43-title', '43', 'THEME', 'Lovable على v3', 'ومشروعنا على v4', 'Project Milestone Setup Tailwind Theme',
    'تدخّل الـ Brutal Theme في globals.css بتاع Next.js، وتربطه بـ shadcn.',
    'قبل أي تجربة مع الـ AI اعمل Commit، علشان لو حاجة باظت ترجع بسهولة. عملنا Commit لتركيب shadcn الأول.')
mig = ('<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:18px;align-self:stretch">' +
       col(tile('index.css', 'Variables بـ HSL', '#F4F0E6'), tile('tailwind.config.ts', 'مش موجود في v4', '#FF4B1F'), gap=18) + ARROW +
       '<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;background:#121212;border:4px solid #121212;box-shadow:8px 8px 0px #FF4B1F;padding:36px 16px">'
       f'<x-icon name="Code" style="color:#FFD500;width:60px;height:60px"></x-icon><p style="{MONO};font-size:32px;font-weight:700;color:#FFD500">ChatGPT</p>'
       f'<p style="font-size:26px;font-weight:700;color:#F4F0E6;text-align:center">{AR("ده Next.js 16 ومفيش Config")}</p></div>' + ARROW +
       tile('globals.css', 'ملف واحد · ' + RLM + 'v4 · ' + RLM + 'Brutal', '#FFD500') + '</div>')
l43 = (title_box('TAILWIND V4 THEME') + '\n' + sub('الـ AI بيلف بيك لو ما قلتلوش إنت فين') + '\n' + mig + '\n' +
       row2(card('BRUTAL UI', 'Components لوحدها', 'Lovable عمل Brutal Button بعيد عن shadcn.', '#FF4B1F'),
            card('SHADCN', 'رجّعناها', 'button · ' + RLM + 'input · ' + RLM + 'card · ' + RLM + 'badge على نفس الـ Theme.')))
S['l43-core'] = content('l43-core', l43, 'DAY 05 · L43', 'Lovable طلّع index.css وtailwind.config.ts بتاعة Tailwind v3. Next.js 16 نازل بـ v4، وv4 CSS-first ومفيش فيه Config file. أخدنا الملفين وقلنا لـ ChatGPT حوّلهم لـ v4. أول رد اقترح @config وTailwind upgrade tool، وده هيلفّنا لأنه مش عارف إحنا فين. لما قلناله إحنا على Next.js 16، وإدّيناه globals.css الحالي، طلّع ملف واحد مدموج: @theme inline، والـ Tokens، وخطوط Space Grotesk وJetBrains Mono. الأزرار ما اشتغلتش، لأن Lovable عامل Brutal UI لوحده. طلبنا منه يحط الـ Styles جوه shadcn Components ويمسح اللي مش مستخدم. نقلنا button وinput وcard وbadge لـ components/ui، وحطينا Buttons بدل الـ Links في الـ Dashboard. Commit: Day 5 brutal design system، وجرّبنا الدومينين.', 28)

# ---------- L44 ----------
S['l44-title'] = divider('l44-title', '44', 'LAYOUTS', 'Layout جوه Layout', 'وكلهم بيتراكموا', 'Next.js Layout Deep Dive',
    'تفهم إزاي الـ Layouts بتتركّب فوق بعض، وإمتى تعمل Layout جديدة.',
    'الـ Layout حاجة مشتركة بين الصفحات: الـ Navigation فوق ثابتة وإنت بتتنقل. وفي Next.js الـ Layouts Nested: كل فولدر ممكن يبقى ليه Layout بتاعته.')
lay = tree([('app/layout.tsx', 'الوحيدة الإجبارية', True, 'كل الصفحات'),
            ('app/(client)/layout.tsx', 'Header · ' + RLM + 'Footer للناس', False, '/ · /jobs'),
            ('app/(client)/jobs/layout.tsx', 'Tabs مثلاً لقسم الوظايف', False, '/jobs/*'),
            ('app/(admin)/layout.tsx', 'Sidebar للـ Admin', False, '/dashboard/*')], 3)
lc = code('layout.tsx', [
    ('export default function Layout({ children }) {', False),
    ('  return <main>{children}</main>;', True),
    ('}', False)], 1, 24)
l44 = (title_box('NESTED LAYOUTS') + '\n' + sub('كل Layout بتلف اللي تحتها، والـ Root فوق الكل') + '\n' + row2(lay) + '\n' +
       row2(card('CHILDREN', 'متنساهاش', 'من غير children الصفحة تختفي.', '#FF4B1F'), col(lc, flex=2)))
S['l44-core'] = content('l44-core', l44, 'DAY 05 · L44', 'جرّبنا: h2 فيها Job board في الـ Root Layout ظهرت في كل الصفحات، حتى /dashboard، لأن الـ Proxy Rules على الـ Domains الحقيقية بس، وعلى localhost تقدر تدخل أي Route. بعدين layout.tsx جوه الـ Group بتاع الـ App: ظهرت App layout في الصفحة الرئيسية والـ Jobs بس. وlayout جوه jobs: ظهرت في /jobs بس. يعني العملية Cumulative: الـ Root بعدها الـ Group بعدها jobs. أي Layout غير الـ Root اختيارية، تعملها لما يبقى فيه حاجة ثابتة لمجموعة Routes، زي Tabs في صفحة الـ Profile. الـ Route Group مش في الـ URL، فينفع نعمل Layout للـ Client وLayout تانية للـ Admin. والقاعدة المهمة: الـ Layout لازم تعمل Render للـ children، وإلا الصفحة هتبقى فاضية.', 28)

# ---------- L45 ----------
S['l45-title'] = divider('l45-title', '45', 'CLIENT LAYOUT', 'Header فوق', 'والـ Footer تحت', 'Project Milestone Apply Layout for Client Pages',
    'تاخد الـ Navigation · ' + RLM + 'Footer من Lovable، وتحوّلهم لـ Components في Next.js.',
    'Lovable حاطط ClientLayout في كل صفحة بإيده. إحنا هناخد الكود ونحطه مرة واحدة في الـ Layout بتاعة الـ Group.')
nav = tree([('components/navbar/navbar-header.tsx', 'Logo · ' + RLM + 'Home · ' + RLM + 'Browse Jobs', True, ''),
            ('components/navbar/navbar-footer.tsx', 'About · ' + RLM + 'Contact · ' + RLM + 'Copyright', False, ''),
            ('app/(client)/layout.tsx', 'Header · ' + RLM + 'children · ' + RLM + 'Footer', False, '')], 3)
l45 = (title_box('CLIENT LAYOUT') + '\n' + sub('زي الساندوتش: الـ Header فوق، الـ Footer تحت، والصفحة في النص') + '\n' + row2(nav) + '\n' +
       row2(card('REACT ROUTER', 'Next Link', 'بقت href بدل to، والـ Link من next/link.', mono_line='to="/jobs" → href="/jobs"'),
            card('ANTI-PATTERN', 'من الـ AI', 'الـ Footer كان في الـ Landing بس، مكانه الـ Layout.', '#FF4B1F'),
            card('(app) → (client)', 'Rename', 'الـ URL متغيرش.', '#121212', dark=True)))
S['l45-core'] = content('l45-core', l45, 'DAY 05 · L45', 'ClientNav في Lovable مفيهوش useState ولا useEffect، فينفع يتحط كـ Component عادي. عملنا components/navbar/navbar-header.tsx، وغيّرنا Link بتاع React Router لـ next/link، وto لـ href. شلنا Job board من الـ Root Layout وحطينا NavbarHeader في Layout الـ Group. غيّرنا JobCraft لـ وظيفة، وشلنا Links الـ Admin والـ Dashboard، وسبنا Home وBrowse Jobs. كان فيه Border مزدوج، فحطينا border-l-0 على تاني Link. وغيّرنا اسم (app) لـ (client) والـ Routes فضلت زي ما هي. الـ AI كان حاطط الـ Footer في الـ Landing بس، وده غلط، الـ Footer ثابت. عملنا navbar-footer.tsx والسنة بـ new Date().getFullYear(). Commit: Day 5 client navigation.', 28)

# ---------- L46 ----------
S['l46-title'] = divider('l46-title', '46', 'ADMIN LAYOUT', 'Sidebar للـ Admin', 'وكل Link عارف إنت فين', 'Project Milestone Apply Layout for Admin Pages',
    'تعمل AdminSidebar بـ usePathname، وتحطه في Layout الـ Admin.',
    'Lovable عامل AdminLayout بـ flex: Sidebar ثابت وعلى جنبه المحتوى. هناخد نفس الـ Classes ونحوّل الـ Hooks لـ Next.js.')
sb = code('admin-sidebar.tsx', [
    ('"use client";', True),
    ('import { usePathname } from "next/navigation";', True),
    ('const pathname = usePathname();', False),
    ('const active = pathname === "/dashboard/jobs";', False)], 3, 24)
links = tree([('/dashboard', 'Dashboard', True, ''),
              ('/dashboard/jobs', 'Job Posts', False, ''),
              ('/dashboard/applications', 'Applications', False, '')], 2)
l46 = (title_box('ADMIN SIDEBAR') + '\n' + sub('الـ Hook محتاج Client Component، فبنبدأ الملف بـ use client') + '\n' + row2(sb, links) + '\n' +
       row2(card('useLocation', 'React Router', 'اتشالت، ومكانها usePathname.', '#FF4B1F'),
            card('main flex-1', 'المحتوى', 'الـ children جوه main بتاخد باقي المساحة.'),
            card('NO BACK LINK', 'دومينين', 'مفيش رابط للـ Client من الـ Admin.')))
S['l46-core'] = content('l46-core', l46, 'DAY 05 · L46', 'AdminLayout في Lovable: min-h-screen وbg-background وflex. عملنا components/navbar/admin-sidebar.tsx ونسخنا الكود. كان بيستخدم useLocation من React Router علشان يعرف الـ Active link، بدّلناها بـ usePathname من next/navigation، ولأنه Hook لازم "use client" فوق. وto بقت href، وJobCraft بقت وظيفة. شلنا Back to client، لأن الـ Client والـ Admin على دومينين مختلفين. حطينا AdminSidebar في Layout الـ Admin، ولفّينا الـ children في main بـ flex-1. ظبطنا الـ Links: Dashboard وJob Posts وApplications بأيقونة Users من lucide-react. Commit: Day 5 admin layout. جرّبنا الـ Responsive من F12، بس الـ Admin هيتفتح من الـ PC غالباً، فمش أولوية دلوقتي.', 28)

# ---------- recap ----------
def tk(n, t, hl=False):
    bg = '#FF4B1F' if hl else '#FFD500'
    return (f'<div style="flex:1;display:flex;flex-direction:column;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
            f'<p style="{MONO};font-size:30px;font-weight:700;text-align:center;background:{bg};border-bottom:4px solid #121212;padding:8px">{n}</p>'
            f'<p style="font-size:30px;font-weight:700;line-height:1.4;text-align:right;padding:18px 22px">{AR(t)}</p></div>')
recap = (h2('اللي خدناه في اليوم الخامس', 84) + '\n' +
         '<div style="display:flex;flex-direction:row-reverse;gap:26px;align-self:stretch">\n' +
         tk('01', 'Tailwind بيدّيك Utilities مش Components') +
         tk('02', 'الـ Design System: Tokens · ' + RLM + 'Components') +
         tk('03', 'اسم الـ Style هو مفتاح الـ Prompt') +
         tk('04', 'Layout للـ Client، وتانية للـ Admin', True) +
         '\n</div>\n' +
         '<div style="display:flex;flex-direction:row-reverse;align-items:center">\n'
         '<div style="display:flex;flex-direction:row-reverse;align-items:center;background:#F4F0E6;border:4px solid #121212;box-shadow:8px 8px 0px #121212">'
         '<div style="display:flex;align-items:center;justify-content:center;width:110px;height:130px;background:#FFD500;border-left:4px solid #121212"><x-icon name="CheckCircle" style="color:#121212;width:64px;height:64px"></x-icon></div>'
         f'<div style="display:flex;flex-direction:column;align-items:center;padding:12px 40px"><p style="{MONO};font-size:44px;font-weight:700">DAY 5</p><p style="font-size:28px;font-weight:700">{AR("Brutal Theme شغال")}</p></div></div>\n'
         '<x-shape kind="arrow-left" style="background:#FF4B1F;border:4px solid #121212;width:220px;height:104px"></x-shape>\n'
         f'<div style="display:flex;flex-direction:column;align-items:center;background:#121212;border:4px solid #121212;box-shadow:8px 8px 0px #FF4B1F;padding:14px 52px"><p style="{MONO};font-size:44px;font-weight:700;color:#FFD500">DAY 6</p><p style="font-size:28px;font-weight:700;color:#F4F0E6">{AR("شاشات الـ Client والـ Admin")}</p></div>\n</div>\n' +
         f'<p style="font-size:32px;font-weight:700;text-align:center;background:#F4F0E6;border:4px solid #121212;box-shadow:10px 10px 0px #FF4B1F;padding:12px 44px">{AR("القالب جاهز، فبناء الصفحات بقى أسهل بكتير")}</p>\n'
         '<div style="display:flex;flex-direction:row-reverse;align-items:center;gap:20px;background:#FFD500;border:4px solid #121212;box-shadow:8px 8px 0px #121212;padding:14px 30px">'
         f'<p style="font-size:30px;font-weight:700">{AR("اختبر نفسك")}</p><x-icon name="CheckCircle" style="color:#121212;width:44px;height:44px"></x-icon>'
         f'<p style="{MONO};font-size:26px;font-weight:700"><a href="https://yehia.tech/ar/course/nextjs-production-ready/learn/quiz-5k5u33"><span style="color:#121212">yehia.tech/ar/course/nextjs-production-ready/learn/quiz-5k5u33</span></a></p></div>')
S['day5-recap'] = content('day5-recap', recap, 'DAY 05 · RECAP', 'Tailwind مش Framework كامل زي Bootstrap، ده Utility-first: بيدّيك Toolkit للألوان والتكست والـ Spacing تركّب بيه اللي إنت عايزه. والـ Design System ليه ركنين: Design Tokens بتتعرّف كـ Variables في Tailwind، وComponents من shadcn بتستخدم التوكنز دي. بعد التركيب كان الشكل لسه فاضي، ففهمنا الـ Design Styles: Flat وBrutal وGlassmorphism وBento، واسم الـ Style هو الكلمة اللي تدور بيها مع الـ AI. اخترنا Brutal، وLovable طلّع الألوان والتوكنز، وChatGPT حوّلها من Tailwind v3 لـ v4 في globals.css واحد، لأن Next.js مستني PostCSS ومفيش Config. وبعدين Navbar وFooter للـ Client، وSidebar للـ Admin. القالب جاهز، وبكرة نبني الشاشات.', 30)

order = ['cover', 'agenda',
         'l39-title', 'l39-core', 'l40-title', 'l40-core', 'l41-title', 'l41-core', 'l42-title', 'l42-core',
         'l43-title', 'l43-core', 'l44-title', 'l44-core', 'l45-title', 'l45-core', 'l46-title', 'l46-core', 'day5-recap']
for sid in order:
    s = re.sub(r'<section id="[^"]+"', f'<section id="{sid}"', S[sid], count=1)
    open(os.path.join(OUT, 'slides', sid + '.html'), 'w', encoding='utf-8').write(s)
deck = {
    "v": 4, "createdOnFiles": {"v": 1, "at": "2026-11-04T16:00:00Z"}, "lists": "css",
    "title": "Next.js 11 Days — Day 5: Design System + Layout",
    "order": order,
    "sections": {
        "s0": {"description": "Day 5 overview: a design system and layouts for both apps.", "start": "cover"},
        "s39": {"description": "Lecture 39: Tailwind CSS v4 and utility-first styling.", "start": "l39-title"},
        "s40": {"description": "Lecture 40: installing shadcn/ui and theming a button.", "start": "l40-title"},
        "s41": {"description": "Lecture 41: design tokens, components and UI consistency.", "start": "l41-title"},
        "s42": {"description": "Lecture 42: design styles and generating a theme with AI.", "start": "l42-title"},
        "s43": {"description": "Lecture 43: moving the brutal theme into Tailwind v4.", "start": "l43-title"},
        "s44": {"description": "Lecture 44: nested layouts in Next.js.", "start": "l44-title"},
        "s45": {"description": "Lecture 45: the client header and footer.", "start": "l45-title"},
        "s46": {"description": "Lecture 46: the admin sidebar.", "start": "l46-title"},
        "s47": {"description": "Day 5 recap and what comes next.", "start": "day5-recap"}
    },
    "faces": {
        "ibm-plex-sans-arabic": {"family": "IBM Plex Sans Arabic", "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap"},
        "space-mono": {"family": "Space Mono", "href": "https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap"}
    },
    "designSystems": []
}
json.dump(deck, open(os.path.join(OUT, 'deck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('wrote', len(order))
