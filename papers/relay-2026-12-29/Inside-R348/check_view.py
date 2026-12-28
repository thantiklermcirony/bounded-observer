"""Offline browser replay. BROWSER_PATH is the path of a local Chromium executable."""
from pathlib import Path
from math import cos,pi
from playwright.sync_api import sync_playwright
import os
if not __debug__:raise RuntimeError("Assertions required.")
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ['BROWSER_PATH'],headless=True)
    for width in (320,360,390,480,740,741,820,1024,1200):
        page=browser.new_page(viewport={'width':width,'height':920},has_touch=width<500)
        errors=[]
        page.on('pageerror',lambda e:errors.append(e))
        page.route('http**/*',lambda route:route.abort())
        page.goto((root/'index.html').as_uri())
        def fit():
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        if os.getenv('AUDIT_CAPTURE') and width in (390,1024):
            page.screenshot(path=str(Path(os.environ['AUDIT_CAPTURE'])/f'{width}.png'),full_page=True)
        values=page.evaluate("""() => {
          let a=document.getElementById('angle'), results=[];
          for(let k=0;k<=90;k++){a.value=k;a.dispatchEvent(new Event('input'));
          results.push([+document.getElementById('overlap').textContent,
                  parseFloat(document.getElementById('prob').textContent)])}
          return results
        }""")
        for k,(y,prob) in enumerate(values):
            assert abs(y-cos(pi*k/90))<.000051 and abs(prob-50*(1+cos(pi*k/90)))<.0051
        page.locator('#start').click()
        assert page.locator('#prob').text_content()=='100.00%'
        page.locator('#opposite').click()
        assert page.locator('#prob').text_content()=='0.00%'
        for m in range(1,11):
            page.locator('#memory').fill(str(m))
            for n in range(1,m+2):
                page.locator('#calls').fill(str(n))
                r=page.evaluate("""() => ['pathA','pathB','rank'].map(id=>document.getElementById(id).textContent)""")
                assert len(r[0])==len(r[1])==n and int(r[2])==2**min(n,m)
                assert r[0][:m]==r[1][:m] and (r[0][-1]!=r[1][-1])==(n>m)
            fit()
        page.locator('#again').click()
        page.locator('#advance').click()
        assert page.locator('#calls').input_value()=='1'
        page.locator('#advance').click()
        assert page.locator('#calls').input_value()=='2'
        fit()
        assert not errors
        page.close()
    browser.close()
print('Nine viewport widths 320 to 1200. Each checked 91 angles and all 65 call counts for 1 to 10 hidden bits.')
