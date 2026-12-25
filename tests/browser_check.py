"""ทดสอบ browser จริงผ่าน Playwright; ต้องติดตั้ง browser ทั้งสามก่อน."""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
pages=[p.relative_to(ROOT).as_posix() for p in sorted(ROOT.glob('*.html'))]
pages += [p.relative_to(ROOT).as_posix() for p in sorted(ROOT.glob('examples/*/index.html'))]
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/'
try:
    with sync_playwright() as p:
        for engine in ('chromium','firefox','webkit'):
            browser=getattr(p,engine).launch()
            print(f'{engine}: {browser.version}',flush=True)
            with browser.new_context() as context:
                # ไม่เรียก external embed หรือบริการ third party
                context.route('**/*',lambda route: route.continue_() if route.request.url.startswith(base) else route.abort())
                for w in (320,768,1280):
                    for path in pages:
                        page=context.new_page()
                        page.set_viewport_size({'width':w,'height':900})
                        bad=[]
                        page.on('response',lambda response: bad.append(response.url) if response.url.startswith(base) and response.status>=400 else None)
                        resp=page.goto(base+path,wait_until='load')
                        assert resp and resp.ok,(engine,w,path,'HTTP')
                        assert not bad,(engine,w,path,bad)
                        assert page.locator('h1').count()==1,(engine,w,path,'heading')
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'),(engine,w,path,'overflow')
                        assert page.locator('img').evaluate_all('(imgs) => imgs.every(i=>i.complete && i.naturalWidth>0)'),(engine,w,path,'broken image')
                        if path.endswith('week-04/index.html'):
                            page.keyboard.press('Tab')
                            assert page.locator('.skip-link').evaluate('(e)=>e===document.activeElement')
                            page.keyboard.press('Enter')
                            assert page.locator('#content').evaluate('(e)=>e===document.activeElement')
                            page.locator('summary').focus();page.keyboard.press('Enter')
                            assert page.locator('details').get_attribute('open') is not None
                        if path.endswith('week-05/index.html'):
                            assert page.locator('.demo-card').first.evaluate("(e)=>getComputedStyle(e).backgroundColor")=='rgb(255, 255, 255)'
                            check=page.locator('input[type=checkbox]')
                            card=page.locator('.demo-card').last
                            before=card.evaluate('(e)=>getComputedStyle(e).borderColor')
                            check.check()
                            assert card.evaluate('(e)=>getComputedStyle(e).borderColor')!=before
                        if path.endswith('week-07/index.html'):
                            assert page.locator('.flex-cards').evaluate('(e)=>getComputedStyle(e).display')=='flex'
                        if path.endswith('week-08/index.html'):
                            assert page.locator('.modern-grid').evaluate('(e)=>getComputedStyle(e).display')=='grid'
                            assert page.locator('.grid-card').first.evaluate('(e)=>getComputedStyle(e).gridTemplateRows').startswith('subgrid')
                            expected='24px' if w>=768 else '16px'
                            assert page.locator('.grid-card').first.evaluate('(e)=>getComputedStyle(e).paddingTop')==expected
                        page.close()
                    print(f'PASS {engine} {w}px: {len(pages)} pages',flush=True)
            browser.close()
finally:
    server.shutdown()
