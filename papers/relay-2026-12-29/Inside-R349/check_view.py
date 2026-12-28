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
        assert [text(k) for k in ('ret0','ret1','reset0','reset1')]==['7.91%','71.19%','85.43%','58.98%']
        if width in (390,1024) and os.getenv("SAVE_SHOTS"):
            page.screenshot(path=os.path.join(os.environ["SAVE_SHOTS"],str(width)+'.png'),full_page=True)
        for preset,a,b in [('223','0.00%','31.64%'),('111','3.81%','3.23%'),('262','100.00%','100.00%'),('232','7.91%','71.19%')]:
            page.locator('[data-t="'+preset+'"]').click()
            if preset=='262':assert text('ret0')==text('ret1')
            else:assert [text('ret0'),text('ret1')]==[a,b]
            fit()
        page.locator('#copy').press('End')
        assert text('reset0')==text('reset1')=='100.00%'
        page.locator('#b').press('ArrowRight')
        assert text('bOut')=='4'
        page.locator('summary').click()
        fit()
        if width==1024:
            rows=page.evaluate("""() => {
              let data=[];
              for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)for(let c=1;c<=6;c++){
                find("a").value=a;find("b").value=b;find("c").value=c;update();
                data.push([a,b,c,parseFloat(find('ret0').textContent),parseFloat(find('ret1').textContent)])
              }
              return data;
            }""")
            assert len(rows)==216
            from math import cos,pi
            d=lambda n: 1-cos(n*pi/3)
            for a,b,c,x,y in rows:
                for z,q in [(1,x),(-1,y)]:
                    amp=1-d(a+b+c)/2-(d(a)*d(b+c)+d(c)*d(a+b))/8-z*d(a)*d(b)*d(c)/16
                    assert abs(100*amp**2-q)<=.0050000001
        assert not errors,errors
        page.close()
    browser.close()
print("Network and reset. Ten widths, four presets, keyboard, 216 wait triples, no browser errors.")