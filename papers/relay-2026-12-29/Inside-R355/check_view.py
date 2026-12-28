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
        assert text('delay')=='75.00%' and text('other')=='93.30%'
        for i,k in enumerate([63,1,32]):
            page.locator('[data-kind="'+str(i)+'"]').click()
            assert page.locator('#dots i.near').count()==k
            assert text('chance')==str(k)+' in 64 short'
            assert text('distance')==str(200-k)
            fit()
        page.locator('#level').press('End')
        assert text('delay')==text('other')=='50.00%'
        page.locator('summary').click()
        fit()
        samples=page.evaluate("""()=>Array.from({length:32},(_,i)=>{
          by('level').value=i+1;return render()
        })""")
        for i,(p,q) in enumerate(samples):
            a=(i+1)/32
            assert abs(p-(1-a/2))<1.e-11
            assert abs(q-(1+(1-a*a)**.5)/2)<1.e-11
        fit()
        assert not errors, errors
        page.close()
    browser.close()
print("Ten widths. Three preparations, both routes and 32 phase comparisons at every width passed.")
