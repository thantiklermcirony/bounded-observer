"""R310. Exercise the clock design against the rational calculation."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from clock_test import weights,mean
from math import pi,cos

root=Path(__file__).resolve().parent
w,_=weights(64)
assert __debug__
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ['BROWSER_PATH'],headless=True)
    for width in (350,390,770,1220):
        p=b.new_page(viewport=dict(width=width,height=850))
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto((root/'index.html').as_uri())
        p.wait_for_function("document.querySelector('#wait rect') !== null")
        def txt(i):
            return p.locator('#'+i).text_content()
        def inspect(r,s):
            assert p.evaluate('document.documentElement.scrollWidth')==width
            for i,x in enumerate([r,s],1):
                assert abs(float(txt('f'+str(i)))-cos(2*x))<5.1e-6
                assert abs(float(txt('w'+str(i)))-mean(w,x/32))<5.1e-6
            bars=p.locator('#wait rect').evaluate_all('els=>els.map(e=>[+e.getAttribute("y"),+e.getAttribute("height")])')
            assert len(bars)==128 and all(0<=y and abs(h/4080-float(v))<1e-12 for (y,h),v in zip(bars,w))
        inspect(.8,pi-.8)
        if width in (390,1220) and os.environ.get('SCREENSHOTS'):
            p.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'wait{width}.png'),full_page=True)
        assert '104 trials' in txt('trial')
        p.locator('#match').click()
        inspect(.8,.8)
        assert 'No difference' in txt('trial')
        p.locator('#fast').click()
        inspect(2.95,3.95)
        p.locator('#alpha').press('Home')
        p.locator('#beta').press('End')
        inspect(0,4)
        p.locator('#pair').click()
        inspect(.8,pi-.8)
        assert not errors
        p.close()
        print(width,'px. Four rates checked per setting, five settings, all 128 wait weights and controls passed.')
    b.close()
