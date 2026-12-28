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
        for name,depth in [('slow',21),('skew',7),('hidden',5)]:
            page.locator('#choose').select_option(name)
            assert page.locator('#depth').text_content()==str(depth)+' uses'
            assert page.locator('.last').count()==2
            fit()
        page.locator('#trick').click()
        assert page.locator('#choose').input_value()=='slow'
        vals=page.evaluate("""() => {
           const slider=document.getElementById('strength');
           const values=[];
           for(let j=0;j<=100;j++){
             slider.value=j; slider.dispatchEvent(new Event('input'));
             values.push([+document.getElementById('u').textContent,+document.getElementById('score').textContent,document.getElementById('verdict').textContent])
           }
           return values
        }""")
        for j,(u,y,verdict) in enumerate(vals):
            expected=cos(j*pi/200)**2
            assert abs(expected-u)<.000051 and abs(2*(1-expected)**3-y)<.000051
            assert ('exceeds' in verdict)==(2*(1-expected)**3>1)
        fit()
        for d in range(1,7):
            page.locator('#qubits').fill(str(d))
            for t in range(d+1):
                page.locator('#mixed').fill(str(t))
                assert page.locator('.flat').count()==d+t
                assert page.locator('#bars div').count()==16
        fit()
        assert not errors
        page.close()
    browser.close()
print('Nine viewport widths from 320 to 1200 pixels. Three rank sequences, 101 strengths and 27 memory settings per width matched offline.')
