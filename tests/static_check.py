"""Static smoke/regression: ไม่ใช่ตัวตรวจ conformance ของ WHATWG แบบเต็ม."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
ROOT = Path(__file__).resolve().parents[1]
errors = []
class Doc(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.tags=[]; self.feed(text)
    def handle_starttag(self, tag, attrs): self.tags.append((tag,dict(attrs)))
    handle_startendtag=handle_starttag
def check(ok, msg):
    if not ok: errors.append(msg)
pages=sorted(ROOT.glob('*.html'))+sorted(ROOT.glob('examples/*/index.html'))
for path in pages:
    s=path.read_text(encoding='utf-8'); tags=Doc(s).tags
    ids=[a['id'] for t,a in tags if 'id' in a]
    check(s.lower().startswith('<!doctype html>'),f'{path}: doctype')
    check(any(t=='html' and a.get('lang') for t,a in tags),f'{path}: lang')
    check(any(t=='meta' and a.get('charset','').lower()=='utf-8' for t,a in tags),f'{path}: charset')
    check(any(t=='meta' and a.get('name')=='viewport' for t,a in tags),f'{path}: viewport')
    check(len(ids)==len(set(ids)),f'{path}: duplicate id')
    check(sum(t=='h1' for t,a in tags)==1,f'{path}: h1')
    check(sum(t=='main' for t,a in tags)==1,f'{path}: main')
    for tag,a in tags:
        if tag=='img': check('alt' in a,f'{path}: missing alt')
        if tag=='iframe': check(bool(a.get('title')),f'{path}: iframe title')
        if tag=='label' and 'for' in a: check(a['for'] in ids,f'{path}: label target')
        if 'aria-labelledby' in a: check(all(x in ids for x in a['aria-labelledby'].split()),f'{path}: aria-labelledby')
        for k in ('href','src'):
            v=a.get(k)
            if not v: continue
            u=urlsplit(v)
            if u.scheme or u.netloc: continue
            target=(path.parent/unquote(u.path)).resolve() if u.path else path
            check(target.exists(),f'{path}: missing target {v}')
            if u.fragment and target==path: check(u.fragment in ids,f'{path}: broken anchor {v}')
mds=[ROOT/'README.md',ROOT/'ONE_PAGE_HTML_CSS_2026.md',ROOT/'COURSE_NOTES.md',*sorted(ROOT.glob('lessons/*.md')),*sorted(ROOT.glob('docs/*.md'))]
for p in mds:
    s=p.read_text(encoding='utf-8')
    check(len(re.findall(r'^\s*```',s,re.M))%2==0,f'{p}: unclosed code fence')
    s=re.sub(r'^```[^\n]*\n.*?^```[^\n]*','',s,flags=re.M|re.S)
    for dest in re.findall(r'\]\(([^)\s]+)\)',s):
        u=urlsplit(dest)
        if u.scheme or u.netloc or not u.path: continue
        check((p.parent/unquote(u.path)).exists(),f'{p}: bad link {dest}')
for p in sorted(ROOT.glob('**/*.css')):
    s=re.sub(r'/\*.*?\*/','',p.read_text(encoding='utf-8'),flags=re.S)
    check(s.count('{')==s.count('}'),f'{p}: CSS brace mismatch')
    check('main-width:' not in s,f'{p}: invalid media feature')
check((ROOT/'LICENSE').read_text().startswith('MIT License'), 'MIT license')
if errors: raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} HTML pages, {len(mds)} Markdown documents, {len(list(ROOT.glob("**/*.css")))} CSS files; MIT header intact')
