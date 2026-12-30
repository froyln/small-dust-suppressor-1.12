#!/usr/bin/env python3
"""Turn docs/paper.md into docs/paper.pdf. Needs the Python package markdown and Google Chrome or Chromium."""
import pathlib, re, shutil, subprocess, tempfile
import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
WEB = 'https://github.com/froyln/small-dust-suppressor-1.12/blob/main/'
CSS = """@page { size: A4; margin: 20mm 19mm }
body { font: 9.8pt/1.45 'Noto Serif', 'DejaVu Serif', serif; color: #191919; margin: 0 }
h1, h2, h3, th { font-family: 'Noto Sans', 'DejaVu Sans', sans-serif; line-height: 1.25; break-after: avoid }
h1 { font-size: 20pt; margin: 0 0 4mm } h2 { font-size: 14pt; margin: 9mm 0 2mm } h3 { font-size: 11.2pt; margin: 6mm 0 1.5mm }
p { margin: 0 0 2.6mm; orphans: 3; widows: 3 } li { margin-bottom: 1mm }
img { display: block; max-width: 100%; max-height: 78mm; margin: 3mm auto 1mm } .figure { break-after: avoid; margin: 0 }
.caption { font-size: 8.8pt; color: #555; margin: 0 4mm 5mm; text-align: center }
table { border-collapse: collapse; width: 100%; font-size: 8.8pt; margin: 2mm 0 4mm; break-inside: avoid }
th, td { text-align: left; vertical-align: top; padding: 1.3mm 2mm; border-bottom: .2mm solid #ddd } th { border-bottom: .4mm solid #888 }
code { font: 8.8pt 'Noto Sans Mono', 'DejaVu Sans Mono', monospace; background: #f3f3f3; padding: 0 .6mm }
pre { background: #f3f3f3; padding: 2.5mm 3mm; break-inside: avoid } pre code { padding: 0 } a { color: #1c5cab; text-decoration: none }"""

text = (ROOT / 'docs/paper.md').read_text().replace(' There is also a [PDF of this paper](paper.pdf).', '')
html = markdown.markdown(text, extensions=['tables', 'fenced_code', 'sane_lists'])


def link(match):
    """Links to other files of the project go to GitHub, pictures to the local file."""
    kind, target = match.groups()
    if re.match('https?:|#', target):
        return match[0]
    path, _, part = target.partition('#')
    full = (ROOT / 'docs' / path).resolve()
    assert full.exists(), f'{target} does not exist'
    return f'src="{full.as_uri()}"' if kind == 'src' else f'href="{WEB}{full.relative_to(ROOT)}{part and "#" + part}"'


html = re.sub(r'(src|href)="([^"]+)"', link, html)
html = html.replace('<p><img', '<p class="figure"><img').replace('<p><em>Figure', '<p class="caption"><em>Figure')
chrome = next(filter(None, map(shutil.which, ('google-chrome-stable', 'google-chrome', 'chromium'))))
with tempfile.TemporaryDirectory() as folder:
    page = pathlib.Path(folder) / 'paper.html'
    page.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Small self-resetting dust suppressors for Minecraft 1.12.2</title><style>{CSS}</style>{html}')
    subprocess.run([chrome, '--headless', '--disable-gpu', f'--user-data-dir={folder}/profile', '--allow-file-access-from-files', '--no-pdf-header-footer',
                    f'--print-to-pdf={ROOT}/docs/paper.pdf', page.as_uri()], check=True, stderr=subprocess.DEVNULL, timeout=60)
print('docs/paper.pdf', (ROOT / 'docs/paper.pdf').stat().st_size, 'bytes')
