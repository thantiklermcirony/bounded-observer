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
        assert text('difference')=='50.00 percentage points'
        assert text('given')=='80.00%' and text('other')=='0.00%'
        page.locator('#visibility').press('Home')
        assert text('given')==text('other')=='50.00%'
        page.locator('#phase').press('Home')
        page.locator('#visibility').press('End')
        assert text('given')=='50.00%' and text('other')=='No such outcomes'
        page.locator('[data-pair="0,1"]').click()
        assert text('difference')=='49.50 percentage points'
        assert 'predictable' in text('verdict')
        page.locator('[data-pair="30,0"]').click()
        assert text('u')=='37.50%' and text('m')=='46.88%'
        page.locator('[data-pair="90,0"]').click()
        assert text('u')==text('m')=='0.00%'
        page.locator('summary').click()
        fit()
        values=page.evaluate("""()=>[-90,-30,0,30,90].flatMap(e=>[0,1,50,99,100].map(x=>{
          by('error').value=e;by('hidden').value=x;render()
          return parseFloat(by('difference').textContent)
        }))""")
        assert max(values)==50 and values[10:15]==[50,49.5,25,0.5,0]
        assert all(values[i]==values[20-i//5*5+i%5] for i in range(25))
        assert not errors,errors
        page.close()
    browser.close()
print("Ten widths, 25 timing and hidden-weight pairs per width. Middle readings, hidden copy and complementary clock outputs passed.")
