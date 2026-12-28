"""R316 offline checks of chart values and preset controls."""
from pathlib import Path
from math import sin, pi
from playwright.sync_api import sync_playwright
from examples import pair_sum
import os

assert __debug__
root=Path(__file__).resolve().parent
ref={0:0.}
for L in (4,8,16,32,64,128,256):
    e,r=pair_sum(L)
    ref[L]=r/(e*sin(pi/L)**2)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['BROWSER_PATH'],headless=True)
    for w in (350,390,770,1220):
        p=browser.new_page(viewport=dict(width=w,height=850))
        errors=[]
        p.on("pageerror", lambda err:errors.append(str(err)))
        p.goto((root/'index.html').as_uri())
        assert p.locator('#percent').inner_text()=='75%'
        if w in (390,1220) and os.environ.get('SCREENSHOTS'):
            p.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'cost{w}.png'),full_page=True)
        for a in (0,100,75):
            p.locator(f'[data-value="{a}"]').click()
            assert p.locator('#percent').inner_text()==f"{a}%"
        p.locator('#mix').press('ArrowLeft')
        assert p.locator('#percent').inner_text()=='74%'
        for L,r in ref.items():
            p.locator('#period').select_option(str(L))
            rows=p.evaluate("""() => Array.from({length:101},(_,i)=>{
            const v=document.getElementById('mix')
            v.value=i
            v.dispatchEvent(new Event('input'))
            return [Number(el('split').textContent),Number(el('loss').textContent),
               Number(el('dot').getAttribute('cx')),Number(el('dot').getAttribute('cy'))]
            })""")
            for i,(x,y,a,b) in enumerate(rows):
                assert abs(x-(1-i/100)) < 1.e-10
                assert abs(y-(r+i/300)) < .000000501
                assert abs(a-(59+320*x))<1.e-9
                assert abs(b-(291-720*(r+i/300)))<1.e-9
            assert p.evaluate('document.documentElement.scrollWidth')==w
        p.locator('summary').click()
        assert p.evaluate('document.documentElement.scrollWidth')==w
        assert not errors,errors
        print(f"{w} px. All 808 chart positions and presets passed. No overflow or page errors.")
        p.close()
    browser.close()
