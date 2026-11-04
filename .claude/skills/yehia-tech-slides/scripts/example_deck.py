"""Example deck: copy this file into the scratchpad, rename it, and replace the content.

  python3 example_deck.py <root>      → writes <root>/project/deck.json + project/slides/*.html

It shows every slide type and the main blocks. The content is a cut-down Day 5 of the
Next.js 11 Days course (Design System + Layout).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slidekit import *

ROOT = sys.argv[1]
setup(series='NEXT.JS 11 DAYS / PRODUCTION-FIRST', plate='YEHIA TECH // NEXT.JS 11 DAYS',
      brand='YEHIA TECH', day='DAY 05', unit='LECTURE', unit_short='L')

TW = lambda s=52: logo('tailwindcss', '#06B6D4', 'Tailwind CSS', s)
SH = lambda s=52: logo('shadcnui', '#121212', 'shadcn/ui', s)
NX = lambda s=52: logo('nextdotjs', '#121212', 'Next.js', s)

slides = []

# 1. cover — two hook lines + three chips read right-to-left
slides.append(cover('DAY 05 · DESIGN SYSTEM', 'الـ Theme الأول', 'وبعدين الشاشات', 'ملخص اليوم الخامس',
                    ['TAILWIND', 'SHADCN', 'LAYOUT'], line1_size=120,
                    notes='اليوم الخامس: نحط Design System، ونختار Style، ونعمل Layout للـ Client وللـ Admin.'))

# 2. agenda — one card per lecture, 4 per row
slides.append(agenda('الشكل بقى ليه نظام', 'Tokens · ' + RLM + 'Components · ' + RLM + 'Style، وبعدين الـ Layout',
                     [('39', 'العدّة كلها', 'Tailwind CSS v4'), ('40', 'زرار جاهز تلوّنه', 'shadcn/ui'),
                      ('41', 'لغة واحدة للفريق', 'Design System'), ('44', 'Layout جوه Layout', 'Layouts')],
                     bottom='آخر اليوم: Brutal Theme شغال على الدومينين',
                     notes='الأجندة: كل كارت محاضرة.'))

# 3. lecture divider + core slide (code window + card + 3 small cards)
slides.append(divider('l39-title', '39', 'TAILWIND', 'مفيش زرار جاهز', 'فيه عدّة تبني بيها', 'Tailwind CSS v4 Utility-First Styling',
                      'تفهم يعني إيه Utility-first، وليه Tailwind مش بيخلّي المواقع شبه بعض.',
                      'Tailwind بيدّيك Utilities تركّبها بنفسك.'))
tw = code('className', [('<div className="flex items-center gap-4 p-6', False),
                        ('  bg-white dark:bg-slate-800', True),
                        ('  hover:bg-sky-700 sm:grid-cols-3">', True)], 3, 26)
slides.append(content('l39-core',
    title_box('UTILITY-FIRST') + '\n' + sub('كل Class بتعمل حاجة واحدة، وإنت اللي بتركّب الشكل') + '\n' +
    row2(card('BOOTSTRAP', 'مقيّد', 'نفس الزرار ونفس اللون في كل المواقع.', O, mono_line='class="btn btn-primary"'), col(tw, flex=2)) + '\n' +
    row2(card('DARK MODE', 'جاهز', 'حط dark قبل أي Class.', mono_line='dark:bg-slate-800'),
         card('HOVER', 'من غير JS', 'حط hover على أي Element.', mono_line='hover:bg-sky-700'),
         card('RESPONSIVE', 'Breakpoints', 'بتكتب sm أو md من غير Media Query.', INK, dark=True, mono_line='sm:grid-cols-3')),
    tag('L39'), 'الملاحظات بتاعة السلايد بالمصري.', 30))

# 4. flow with logos + terminal + two cards
slides.append(divider('l40-title', '40', 'SHADCN', 'زرار من غير لون', 'وإنت اللي تلوّنه', 'Installing & Configuring shadcn/ui',
                      'تنزّل shadcn، وتضيف Button، وتغيّر لونه في كل المشروع من مكان واحد.'))
slides.append(content('l40-core',
    title_box('SHADCN/UI') + '\n' +
    flow([tile('Next.js', 'Routing · ' + RLM + 'Server', CARD, icon=NX()), tile('Tailwind', 'Utilities', CARD, icon=TW()),
          tile('shadcn/ui', 'Abstract Components', Y, icon=SH())]) + '\n' +
    row2(code('Terminal', [('npx shadcn@latest init', False), ('npx shadcn@latest add button', True)], 1, 24)) + '\n' +
    row2(card('ONLY WHAT YOU NEED', 'مش كل حاجة', 'بتضيف الـ Component اللي هتستخدمه بس.'),
         card('ONE VARIABLE', 'globals.css', 'غيّر اللون مرة، والزرار يتغيّر في كل حتة.', O, mono_line='--destructive: oklch(...)')),
    tag('L40'), '', 30))

# 5. tokens + components = consistency (diagram with plus) + bottom bar
slides.append(content('l41-core',
    title_box('DESIGN SYSTEM') + '\n' + sub('اسم متفق عليه بدل «أحمر غامق شوية»') + '\n' +
    diagram(tile('DESIGN TOKENS', 'destructive · ' + RLM + 'size-m', Y), plus(),
            tile('UI COMPONENTS', 'زرار بـ Variant اسمها destructive', CARD), ARROW,
            tile('UI CONSISTENCY', 'نفس الشكل في كل شاشة', dark=True)) + '\n' +
    bar('الهدف: زرار الـ Delete شكله واحد في كل شاشة', Y),
    tag('L41'), '', 30))

# 6. file tree
slides.append(content('l44-core',
    title_box('NESTED LAYOUTS') + '\n' + sub('كل Layout بتلف اللي تحتها، والـ Root فوق الكل') + '\n' +
    row2(tree([('app/layout.tsx', 'الوحيدة الإجبارية', True, 'كل الصفحات'),
               ('app/(client)/layout.tsx', 'Header · ' + RLM + 'Footer للناس', False, '/ · /jobs'),
               ('app/(admin)/layout.tsx', 'Sidebar للـ Admin', False, '/dashboard/*')])),
    tag('L44'), '', 30))

# 7. recap with quiz link
slides.append(recap('day5-recap', 'اللي خدناه في اليوم الخامس',
                    ['Tailwind بيدّيك Utilities مش Components', 'الـ Design System: Tokens · ' + RLM + 'Components',
                     'اسم الـ Style هو مفتاح الـ Prompt', 'Layout للـ Client، وتانية للـ Admin'],
                    'DAY 5', 'Brutal Theme شغال', 'DAY 6', 'شاشات الـ Client والـ Admin',
                    line='القالب جاهز، فبناء الصفحات بقى أسهل بكتير',
                    quiz='https://yehia.tech/ar/course/nextjs-production-ready/learn/quiz-5k5u33'))

write_deck(os.path.join(ROOT, 'project'), 'Example — Day 5: Design System + Layout', slides, {
    's0': ('Overview of the day.', 'cover'),
    's39': ('Lecture 39: Tailwind utility-first.', 'l39-title'),
    's40': ('Lecture 40: shadcn/ui.', 'l40-title'),
    's41': ('Lecture 41: design system.', 'l41-core'),
    's44': ('Lecture 44: layouts.', 'l44-core'),
    's99': ('Recap and quiz.', 'day5-recap'),
})
lint(os.path.join(ROOT, 'project'))
