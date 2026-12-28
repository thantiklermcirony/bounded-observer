"""R330. Compare the display with the paper's formulas at four widths."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from math import pi,sqrt,sinh,exp,acosh,comb,sin,cos
import os
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
    opts={'headless':True}
    if 'BROWSER_PATH' in os.environ:opts['executable_path']=os.environ['BROWSER_PATH']
    b=pw.chromium.launch(**opts)
    for w in [350,390,768,1220]:
        p=b.new_page(viewport={'width':w,'height':920})
        errors=[]
        p.on('pageerror',lambda err:errors.append(str(err)))
        p.goto((root/'index.html').as_uri())
        assert p.locator('.cell').count()==32
        def check(n,k):
            assert p.evaluate('document.documentElement.scrollWidth')==w
            assert int(p.locator('#length').text_content())==n
            a=acosh(1.5)
            gap=.8/pi*exp(-2*n*a-1/sinh(a))/sqrt(n)
            g=min(gap/20,1/3200)
            time=float(p.locator('#wait').text_content().split()[0])
            assert abs(time*g/(8*pi)-1)<.00051
            theta=k*pi/200
            fail=sum(comb(32,j)*sin(theta)**(2*j)*cos(theta)**(64-2*j) for j in range(8))
            low=max(0.,1-(sqrt(fail)+.05*(1+sqrt(pi/2))+64*g*theta)**2-(2*g)**2)
            view=float(p.locator('#answer').text_content()[:-1])/100
            assert -1e-9<=low-view<.000101
            assert p.locator('#natural').text_content()=='0.35%'
            if k>=50:assert view>.96
            h=p.locator('.cell').nth(7).evaluate('(e)=>parseFloat(e.style.height)')
            assert abs(h-100*(1-fail))<.001
        check(2,50)
        if 'SCREENSHOTS' in os.environ and w in [390,1220]:
            p.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'view330-{w}.png'),full_page=True)
        p.locator('#far').click()
        check(16,50)
        p.locator('#time').press('Home')
        check(16,0)
        p.locator('#size').press('End')
        p.locator('#time').press('End')
        check(20,100)
        p.locator('#reset').click()
        check(2,50)
        assert not errors
        print(w,'layout, controls, 32 bars, window, bounds and reset passed.')
        p.close()
    b.close()
