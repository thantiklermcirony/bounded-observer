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
        assert text('coverage')=='65.0%' and text('signal')=='36.0%' and text('pass')=='0.6210%'
        for preset,cover,signal in [('1,60','25.0%','36.0%'),('8,0','50.0%','0.0%'),('4,100','100.0%','100.0%')]:
            page.locator('[data-preset="'+preset+'"]').click()
            assert (text('coverage'),text('signal'))==(cover,signal)
            fit()
        page.locator('#hits').press('Home')
        assert text('pass')=='Above 99.9999%'
        page.locator('#hits').press('End')
        assert text('pass')=='Below 0.0001%'
        page.locator('summary').click()
        fit()
        cases=page.evaluate("""()=>{let n=0;
        for(let d=8;d<=32;d+=2)for(let k=1;k<=8;k++)for(let o of [0,20,60,100]){
          by('d').value=d;by('k').value=k;by('over').value=o;render();
          if((parseFloat(by('coverage').textContent)>50)!==(o>0 && 8*k>d))throw Error("threshold")
          n++
        }return n}""")
        assert cases==416 and not errors
        page.close()
    browser.close()
print("Ten widths. All 416 threshold checks per width, presets and statistical tails matched.")
