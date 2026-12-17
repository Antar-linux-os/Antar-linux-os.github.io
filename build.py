#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the SakhrOS site (formerly the AntarLinuxOS site): every page in English and Arabic, static HTML."""
import os, re, html as H

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, 'content')

PAGES = [
    ('index',     'Home',      'الرئيسية'),
    ('antar',     'Antar (Alpine)', 'عنتر (Alpine)'),
    ('sakhr',     'Sakhr (Debian)', 'صخر (Debian)'),
    ('install',   'Install',   'التثبيت'),
    ('editions',  'Editions',  'الإصدارات'),
    ('guide',     'Guide',     'الدليل'),
    ('changelog', 'Changelog', 'سجل التغييرات'),
    ('qa',        'QA',        'ضمان الجودة'),
    ('versioning','Versioning','الإصدارات والوسوم'),
    ('roadmap',   'Roadmap',   'الخطة'),
    ('boot',      'Boot advice','نصائح الإقلاع'),
]

NAV = {
    'en': [('index','Home'),('antar','Antar'),('sakhr','Sakhr'),('install','Install'),('editions','Editions'),('guide','Guide'),
           ('changelog','Changelog'),('qa','QA'),('versioning','Versioning'),('roadmap','Roadmap'),('boot','Boot advice')],
    'ar': [('index','الرئيسية'),('antar','عنتر'),('sakhr','صخر'),('install','التثبيت'),('editions','الإصدارات'),('guide','الدليل'),
           ('changelog','سجل التغييرات'),('qa','ضمان الجودة'),('versioning','الإصدارات والوسوم'),('roadmap','الخطة'),('boot','نصائح الإقلاع')],
}

DOC_LINKS = {
    'README.md': 'sakhr.html', 'CHANGELOG.md': 'changelog.html', 'QA-CHECKLIST.md': 'qa.html', 'ROADMAP.md': 'roadmap.html',
    'VERSIONING.md': 'versioning.html', 'INSTALL.md': 'install.html',
    'docs/EDITIONS.md': 'editions.html', 'docs/HOME-APPS.md': 'editions.html',
    'docs/BOOT-ADVICE.md': 'boot.html', 'docs/DESKTOP-LOOK.md': None, 'docs/HOME-DESKTOP.md': None,
    'docs/SOURCEFORGE.md': None, 'RELEASE-NOTES-TEMPLATE.md': None,
}

def inline(t):
    t = re.sub(r'`([^`]+)`', lambda m: '<code>%s</code>' % H.escape(m.group(1)), t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)
    def link(m):
        label, target = m.group(1), m.group(2)
        if target.startswith('http'):
            return '<a href="%s">%s</a>' % (target, label)
        base = DOC_LINKS.get(target, target)
        if base is None:
            return '%s (in the repository)' % label
        if base.endswith('.md'):
            base = base[:-3] + '.html'
        return '<a href="%s">%s</a>' % (base, label)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, t)
    return t

def md_to_html(text):
    out, i, lines = [], 0, text.split('\n')
    in_code = in_ul = in_table = False
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```'):
            out.append('</pre>' if in_code else '<pre>')
            in_code = not in_code; i += 1; continue
        if in_code:
            out.append(H.escape(ln)); i += 1; continue
        if ln.strip().startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:|-]+\|$', lines[i+1].strip()):
            head = [c.strip() for c in ln.strip().strip('|').split('|')]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i += 1
            out.append('<table><tr>' + ''.join('<th>%s</th>' % inline(c) for c in head) + '</tr>')
            for r in rows:
                out.append('<tr>' + ''.join('<td>%s</td>' % inline(c) for c in r) + '</tr>')
            out.append('</table>')
            continue
        m = re.match(r'^(#{1,4})\s+(.*)$', ln)
        if m:
            if in_ul: out.append('</ul>'); in_ul = False
            lvl = len(m.group(1))
            out.append('<h%d>%s</h%d>' % (lvl, inline(m.group(2)), lvl))
            i += 1; continue
        m = re.match(r'^\s*(?:[-*]|\d+\.)\s+(\[[ xX]\]\s*)?(.*)$', ln)
        if m:
            if not in_ul: out.append('<ul>'); in_ul = True
            box = ''
            if m.group(1):
                done = 'x' in m.group(1).lower()
                box = '<span class="chk%s">%s</span> ' % (' on' if done else '', '✓' if done else '')
            item = m.group(2).strip()
            i += 1
            while i < len(lines):
                s = lines[i].strip()
                if (not s or s.startswith('#') or s.startswith('|') or s.startswith('```')
                        or s.startswith('<') or re.match(r'^\s*(?:[-*]|\d+\.)\s', lines[i])):
                    break
                item += ' ' + s; i += 1
            out.append('<li>%s%s</li>' % (box, inline(item)))
            continue
        if in_ul and not ln.strip():
            out.append('</ul>'); in_ul = False; i += 1; continue
        if not ln.strip():
            i += 1; continue
        mc = re.match(r'^\s*<li>\s*\[([ xX])\]\s*(.*?)(?:</li>)?\s*$', ln)
        if mc:
            done = mc.group(1).lower() == 'x'
            out.append('<li><span class="chk%s">%s</span> %s</li>' % (' on' if done else '', '✓' if done else '', inline(mc.group(2))))
            i += 1; continue
        if ln.lstrip().startswith('<'):
            out.append(ln); i += 1; continue
        buf = [ln.strip()]
        i += 1
        while i < len(lines):
            nxt = lines[i]
            s = nxt.strip()
            if (not s or s.startswith('#') or s.startswith('|') or s.startswith('```')
                    or s.startswith('- ') or s.startswith('* ') or s.startswith('<')
                    or re.match(r'^\s*[-*]\s', nxt) or re.match(r'^\s*\d+\.\s', nxt)):
                break
            buf.append(s); i += 1
        out.append('<p>%s</p>' % inline(' '.join(buf)))
    if in_ul: out.append('</ul>')
    if in_code: out.append('</pre>')
    return '\n'.join(out)

CSS = """
:root{--bg:#0a0f0d;--panel:#111a16;--panel2:#0e1512;--line:rgba(255,255,255,.08);--ink:#eaf3ee;--dim:#9db3a8;--green:#3fbf7f;--green-d:#2f9e63;--teal:#1f7f6f;--gold:#e0b13c}
*{box-sizing:border-box}
body{margin:0;background:radial-gradient(1200px 700px at 85% -10%,rgba(63,191,127,.16),transparent 60%),radial-gradient(900px 600px at 10% 110%,rgba(31,127,111,.14),transparent 60%),var(--bg);color:var(--ink);font-family:"Noto Sans Arabic","Segoe UI","Inter",system-ui,sans-serif;line-height:1.8}
a{color:var(--green)}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
header{display:flex;align-items:center;gap:14px;padding:22px 0;flex-wrap:wrap}
header img.mark{width:44px;height:44px;border-radius:50%}
header .name{font-weight:700;font-size:19px}
header .name small{display:block;font-weight:400;font-size:12px;color:var(--dim)}
nav{margin-inline-start:auto;display:flex;gap:14px;font-size:14px;flex-wrap:wrap;align-items:center}
nav a{color:var(--dim);text-decoration:none}
nav a:hover,nav a.on{color:var(--green)}
.langbtn{border:1px solid var(--line);background:var(--panel);color:var(--ink);padding:6px 12px;border-radius:999px;font-size:13px;cursor:pointer;font-family:inherit}
main{padding:26px 0 60px}
h1{font-size:34px;line-height:1.3;margin:0 0 14px;font-weight:800}
h2{font-size:26px;margin:38px 0 10px;font-weight:800}
h3{font-size:20px;margin:26px 0 8px}
h4{font-size:17px;margin:20px 0 6px}
p{color:#d3e2d9}
li{color:#cfe0d6;margin-bottom:6px}
code{font-family:ui-monospace,Menlo,monospace;font-size:13px;background:#0b120f;border:1px solid var(--line);padding:2px 6px;border-radius:6px;direction:ltr;display:inline-block}
pre{background:#0b120f;border:1px solid var(--line);border-radius:10px;padding:14px;overflow:auto;direction:ltr;text-align:left}
pre code{border:0;padding:0;background:none}
table{width:100%;border-collapse:collapse;font-size:15px;margin:14px 0}
th,td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:start;vertical-align:top}
th{color:var(--dim);font-weight:600;font-size:14px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:16px 0}
.steps{display:grid;gap:14px;margin:16px 0}
.step{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.step h3{margin:0 0 6px;font-size:17px}
.note{border-inline-start:3px solid var(--gold);background:rgba(224,177,60,.08);padding:12px 16px;border-radius:10px;margin:16px 0;color:#f0e3c2;font-size:15px}
.shots{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:16px 0}
figure{margin:0;background:var(--panel);border:1px solid var(--line);border-radius:14px;overflow:hidden}
figure img{display:block;width:100%}
figcaption{padding:10px 14px;font-size:14px;color:var(--dim)}
figcaption b{display:block;color:var(--ink);font-size:15px}
.chk{display:inline-block;width:16px;height:16px;border:1px solid var(--dim);border-radius:4px;text-align:center;line-height:14px;font-size:11px;color:transparent;margin-inline-end:6px}
.chk.on{color:#05130c;background:var(--green);border-color:var(--green)}
.rel{background:linear-gradient(180deg,var(--panel),var(--panel2));border:1px solid var(--line);border-radius:16px;padding:20px 22px;margin:14px 0}
.btn{display:inline-block;padding:11px 20px;border-radius:11px;font-weight:700;text-decoration:none;font-size:15px}
.btn.primary{background:linear-gradient(180deg,var(--green),var(--green-d));color:#05130c}
.btn.ghost{border:1px solid var(--line);color:var(--ink);background:var(--panel)}
footer{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--dim);font-size:14px}
footer .links{display:flex;gap:16px;flex-wrap:wrap;margin-bottom:8px}
@media (max-width:820px){.two,.shots{grid-template-columns:1fr}h1{font-size:28px}}
"""

def chrome(lang, slug, body, title):
    other = 'ar' if lang == 'en' else 'en'
    nav = ''.join('<a href="%s.html"%s>%s</a>' % (s, ' class="on"' if s == slug else '', t) for s, t in NAV[lang])
    # The Arabic pages live in /ar/, so their own home is a sibling: "ar/index.html" written from inside
    # /ar/ resolves to /ar/ar/index.html, which 404s (main saw it on the language switch).
    home = 'index.html'
    other_href = ('ar/%s.html' % slug) if lang == 'en' else ('../%s.html' % slug)
    return """<!DOCTYPE html>
<html lang="{lang}" dir="{dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — صخر SakhrOS</title>
<link rel="icon" href="{root}img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{root}img/apple-touch-icon.png">
<style>{css}</style>
</head>
<body>
<header class="wrap">
  <a href="{home}"><img class="mark" src="{root}img/sakhr-mark-256.png" alt="SakhrOS"></a>
  <div class="name">صخر SakhrOS<small>{tagline}</small></div>
  <nav>{nav}
    <button class="langbtn" id="langbtn" data-slug="{slug}" data-lang="{lang}" data-other="{other}">{btn}</button>
  </nav>
</header>
<main class="wrap">
{body}
</main>
<footer class="wrap">
  <div class="links">
    <a href="https://github.com/Antar-linux-os/SakhrOS/releases/tag/v0.1.0-pre">{ia}</a>
    <a href="https://github.com/Antar-linux-os/SakhrOS">GitHub</a>
    <a href="changelog.html">{cl}</a>
  </div>
  <div>{foot}</div>
</footer>
<script>
(function(){{
  var KEY='antar-lang';
  var here=document.documentElement.lang;
  try {{
    var want=localStorage.getItem(KEY);
    if (want && want!==here) {{
      var btn=document.getElementById('langbtn');
      if (want==='ar' && here==='en') location.replace(btn.dataset.other);
      else if (want==='en' && here==='ar') location.replace(btn.dataset.other);
    }}
  }} catch(e) {{}}
  var b=document.getElementById('langbtn');
  b.addEventListener('click',function(){{
    try {{ localStorage.setItem(KEY, b.dataset.lang==='en' ? 'ar' : 'en'); }} catch(e) {{}}
    location.href=b.dataset.other;
  }});
}})();
</script>
</body>
</html>
""".format(lang=lang, dir='rtl' if lang == 'ar' else 'ltr', title=title, css=CSS,
           root='' if lang == 'en' else '../', home=home, nav=nav, slug=slug, body=body,
           other=other_href, btn='العربية' if lang == 'en' else 'English',
           tagline='سطح مكتب عربي على ديبيان' if lang == 'ar' else 'An Arabic desktop on Debian',
           ia='صفحة إصدار صخر' if lang == 'ar' else 'The SakhrOS release',
           cl='سجل التغييرات' if lang == 'ar' else 'Changelog',
           foot=('صخر — النسخة الحالية v0.1.0-pre على ديبيان 13. تحقّق من البصمة بعد التحميل.'
                 if lang == 'ar' else
                 'SakhrOS — current release v0.1.0-pre on Debian 13. Verify the checksum after downloading.'))

def build():
    titles = dict((s, (en, ar)) for s, en, ar in PAGES)
    for slug, en_t, ar_t in PAGES:
        for lang, t in (('en', en_t), ('ar', ar_t)):
            path = os.path.join(CONTENT, lang, slug + '.md')
            if not os.path.exists(path):
                print('missing content: %s/%s.md' % (lang, slug))
                continue
            text = open(path, encoding='utf-8').read()
            if slug == 'editions':
                extra = os.path.join(CONTENT, lang, 'apps.md')
                if os.path.exists(extra):
                    text += '\n\n' + open(extra, encoding='utf-8').read()
            body = md_to_html(text)
            if slug not in ('index', 'sakhr', 'antar'):
                if lang == 'ar':
                    body = ('<div class="note" style="margin:0 0 18px">الصفحة دي بتوصف المنتج الأقدم، '
                            'AntarLinuxOS 1.0.0 على Alpine. النسخة الحالية هي صخر v0.1.0-pre على ديبيان 13، '
                            'وتفاصيلها في <a href="../index.html">الصفحة الرئيسية</a>.</div>') + body
                else:
                    body = ('<div class="note" style="margin:0 0 18px">This page describes the earlier product, '
                            'AntarLinuxOS 1.0.0 on Alpine. The current release is SakhrOS v0.1.0-pre on Debian 13; '
                            'see <a href="../index.html">the home page</a>.</div>') + body
            out_dir = ROOT if lang == 'en' else os.path.join(ROOT, 'ar')
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, slug + '.html'), 'w', encoding='utf-8') as f:
                f.write(chrome(lang, slug, body, t))
            print('wrote', os.path.relpath(os.path.join(out_dir, slug + '.html'), ROOT))

if __name__ == '__main__':
    build()
