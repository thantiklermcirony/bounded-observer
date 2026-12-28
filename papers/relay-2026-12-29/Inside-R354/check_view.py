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
        assert text('val2')=='6.25%' and text('val1')=='31.64%'
        assert text('length')=='72 → 73'
        def segments():
            return page.evaluate("""()=>[0,1].map(j=>Array.from(document.querySelectorAll('line[stroke-dasharray="5 3"]')).filter(e=>(+e.getAttribute('x1')>175)==!!j).length)""")
        assert segments()==[3,4]
        page.locator('[data-include="1"]').click()
        assert segments()==[4,3]
        assert text('length')=='96 → 95' and text('sign')=='−½ unit'
        page.locator('#width').press('End')
        assert text('length')=='640 → 639'
        page.locator('#none').click()
        assert text('val2')==text('val0')=='100.00%'
        page.locator('#reset').click()
        page.locator('#layers').press('Home')
        assert text('val2')==text('val1')=='100.00%'
        page.locator('summary').click()
        fit()
        samples=page.evaluate("""()=>Array.from({length:104},(_,i)=>{
          by('layers').value=1+Math.floor(i/13);by('cuts').value=i%13;render()
          return Array.from(document.querySelectorAll('[data-value]'),e=>+e.dataset.value)
        })""")
        for i,(a,b,c) in enumerate(samples):
            k,h=i//13+1,i%13
            assert a==1 and abs(b-((k*k-k+1)/(k*k))**h)<1.e-12
            assert abs(c*k**h-1)<1.e-12
        fit()
        assert not errors, errors
        page.close()
    browser.close()
print("Ten widths. Both boundary rules, lengths, rendered segments and 104 reader settings per width agreed.")
