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
        for name,code,p in [('Triangle','2','49'),('Path','0','51'),('Star','1','50')]:
            page.locator('[data-shape="'+name+'"]').click()
            assert text('code').replace('\n','')==code and text('prediction')==p
            page.locator('#reveal').click()
            assert 'Matches' in text('audit')
            fit()
        page.locator('#choice').press('End')
        assert text('num')=='20'
        page.locator('summary').click()
        fit()
        rows=page.evaluate("""()=>parts.map((p,i)=>{
          at('choice').value=i+1;render();at('reveal').click();
          return [kind(p),at('audit').textContent]
        })""")
        assert len(rows)==20 and all('Matches' in item[1] for item in rows)
        assert sum(row[0]=='Path' for row in rows)==12
        assert text('prob')=='3.4019%' and text('miss')=='96.5981%'
        page.locator('#time').press('Home')
        assert text('prob')=='0.0000%' and text('miss')=='100.0000%'
        for j,entry in enumerate(('0%','0.0302%','0.4297%')):
            page.locator('[data-test="'+str(j)+'"]').click()
            assert text('fault').startswith(entry)
            fit()
        assert not errors,errors
        page.close()
    browser.close()
print("Network, trit, clock response and two failures. Ten widths, 20 markings at each width, all independent tree checks matched.")
