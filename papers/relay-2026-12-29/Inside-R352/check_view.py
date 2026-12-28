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
        assert text('interval')=='50.00% to 98.00%'
        page.locator('#ca').press('End')
        page.locator('#cb').press('End')
        assert text('interval')=='Exactly 100.00%'
        page.locator('#ca').press('Home')
        assert text('interval')=='Exactly 0.00%'
        page.locator('summary').first.click()
        assert text('guarantee')=='At least 99.44%'
        assert '396,182,874' in text('trials')
        assert text('r1')==text('r2')=='0.00%' and text('transfer')=='100.00%'
        page.locator('[data-preset="8,45"]').click()
        assert text('transfer')=='50.00%' and text('guarantee')=='Can be zero'
        page.locator('[data-preset="8,90"]').click()
        assert text('transfer')=='0.00%'
        page.locator('#word').fill('1abc4')
        assert text('r1')==text('r2')=='50.00%' and text('transfer')=='0.00%'
        page.locator('#angle').press('Home')
        assert text('transfer')=='50.00%'
        page.locator('[data-word="1111"]').click()
        assert text('r2')=='100.00%'
        page.locator('#capacity').press('Home')
        assert text('guarantee')=='At least 99.87%'
        page.locator('#error').press('End')
        assert text('guarantee')=='At least 98.62%'
        page.locator('summary').last.click()
        fit()
        values=page.evaluate("""()=>[4,5,6,7,8].flatMap(d=>[0,30,45,60,90].map(x=>{
          by('capacity').value=d;by('angle').value=x;by('word').value='11';render()
          return [by('r1').textContent,by('transfer').textContent]
        }))""")
        assert all(row[0]=='0.00%' for row in values)
        assert [row[1] for row in values]==['100.00%']*21+['75.00%','50.00%','25.00%','0.00%']
        assert not errors,errors
        page.close()
    browser.close()
print("Ten widths, 25 capacity and angle pairs per width. Private returns, cross predictions, error bounds and common source endpoints passed.")
