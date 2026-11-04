"""render.py: check and export a deck built with slidekit.

  python3 render.py <project_dir> shots <out_dir>        # one PNG per slide + contact sheets (sheet-*.png)
  python3 render.py <project_dir> shots <out_dir> 3 7    # only slides 3 and 7 (0-based)
  python3 render.py <project_dir> pdf <out.pdf>          # whole deck as a PDF (one page per slide)

Uses headless Google Chrome (set CHROME=/path/to/chrome if it is not in the default macOS place).
Read the contact sheets with the Read tool to check the slides by eye.
"""
import os, sys, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')

def build(project, out_html, index=None):
    args = [sys.executable, os.path.join(HERE, 'build_pdf.py'), project, out_html] + ([str(index)] if index is not None else [])
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL)

def chrome(*args):
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', *args],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def shots(project, out_dir, only):
    import json
    os.makedirs(out_dir, exist_ok=True)
    n = len(json.load(open(os.path.join(project, 'deck.json')))['order'])
    ids = [int(i) for i in only] if only else list(range(n))
    tmp = os.path.join(out_dir, '_one.html')
    for i in ids:
        build(project, tmp, i)
        chrome('--window-size=1920,1080', '--virtual-time-budget=3000',
               f'--screenshot={os.path.join(out_dir, f"s{i:02d}.png")}', 'file://' + tmp)
    os.remove(tmp)
    # contact sheets: 6 slides each, 2 columns at half size
    for k in range(0, len(ids), 6):
        part = ids[k:k + 6]
        page = os.path.join(out_dir, f'_sheet{k}.html')
        open(page, 'w').write('<html><body style="margin:0;background:#888;display:grid;grid-template-columns:960px 960px;gap:6px">'
                              + ''.join(f'<img src="s{i:02d}.png" style="width:960px">' for i in part) + '</body></html>')
        rows = (len(part) + 1) // 2
        chrome(f'--window-size=1926,{rows * 546}', '--virtual-time-budget=4000',
               f'--screenshot={os.path.join(out_dir, f"sheet-{k // 6 + 1}.png")}', 'file://' + page)
        os.remove(page)
    print('shots:', len(ids), '→', out_dir)

def pdf(project, out_pdf):
    tmp = os.path.join(os.path.dirname(os.path.abspath(out_pdf)), '_deck_print.html')
    build(project, tmp)
    chrome('--no-pdf-header-footer', '--virtual-time-budget=6000', f'--print-to-pdf={out_pdf}', 'file://' + tmp)
    os.remove(tmp)
    print('pdf →', out_pdf)

if __name__ == '__main__':
    project, mode, target, *rest = sys.argv[1:]
    shots(project, target, rest) if mode == 'shots' else pdf(project, target)
