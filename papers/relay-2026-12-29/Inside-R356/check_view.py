"""Offline tests. Chromium executable specified by BROWSER_PATH."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
if not __debug__:raise RuntimeError("Assertions required.")
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ['BROWSER_PATH'],headless=True)
    for width in (320,360,390,480,670,671,740,820,1024,1200):
        page=browser.new_page(viewport={'width':width,'height':920},has_touch=width<500)
        errors=[]
        page.on('pageerror',lambda e:errors.append(e))
        page.route('http**/*',lambda route:route.abort())
        page.goto((root/'index.html').as_uri())
        def fit():
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        def text(q):return page.locator('#'+q).inner_text()
        fit()
        if width in (390,1024) and os.getenv("SAVE_SHOTS"):
            page.screenshot(path=os.path.join(os.environ["SAVE_SHOTS"],str(width)+'.png'),full_page=True)
        assert text('rank')=='9' and text('margin')=='7.17 points'
        M=page.evaluate("solve(0).M")
        data=(root/'triangle.txt').read_text().strip().splitlines()
        for row,line in zip(M,data):
            assert len(row)==7
            assert all(abs(x-float(y))<5.01e-7 for x,y in zip(row,line.split()))
        assert len(M)==7
        for j in (90,180,0):
            page.locator('[data-kind="'+str(j)+'"]').click()
            assert text('rank')==('6' if j==90 else '9')
            assert page.locator('#heat td').count()==49
            fit()
        page.locator('summary').click()
        fit()
        samples=page.evaluate("""()=>Array.from({length:37},(_,i)=>{
          by('phi').value=5*i;return render()
        })""")
        for i,D in enumerate(samples):
            assert 0<=D['rho']<=1
            assert (D["rho"]==0)==(i==18)
            assert all(-1.e-9<=x<=1+1.e-9 for r in D['M'] for x in r)
            assert all(abs(x-y)<1.e-9 for r,t in zip(D['M'],samples[36-i]['M']) for x,y in zip(r,t))
        page.locator('#cells button').first.click()
        assert text('count')=='78.00'
        trips=page.evaluate("""()=>Array.from({length:16},(_,mask)=>{
            cells.forEach((b,k)=>b.setAttribute('aria-pressed',!!(mask&(1<<k))))
            return Array.from({length:40},(_,i)=>{by('rate').value=i+1;return route()})})""")
        for mask,curve in enumerate(trips):
            for j,(s,k,t) in enumerate(curve):
                nu=(j+1)/10
                assert s==mask.bit_count()
                assert abs(k-13*(2*nu*nu+2+2*s))<1e-10 and abs(t-k/nu)<1e-10
        fit()
        assert not errors,errors
        page.close()
    browser.close()
print('Ten widths. All 49 rational targets checked to displayed precision, 37 angles, 16 loop patterns and 40 rates per width.')
