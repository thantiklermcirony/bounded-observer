"""Offline Chromium comparison with analytic return probabilities."""
import os
from pathlib import Path
from math import sin,cos,pi,sqrt
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    cfg={'executable_path':os.environ['BROWSER_PATH']} if os.getenv('BROWSER_PATH') else {}
    b=pw.chromium.launch(headless=True,**cfg)
    p=b.new_page(offline=True)
    errors=[]
    p.on("pageerror",lambda e:errors.append(str(e)))
    p.on("request",lambda r:errors.append(r.url) if not r.url.startswith('file:') else None)
    p.goto(Path(__file__).with_name('index.html').resolve().as_uri())
    def layout():
        assert p.evaluate('''()=>{
         const b=document.querySelector('#plot').getBBox();
         return document.documentElement.scrollWidth<=innerWidth &&
          b.x>=0 && b.y>=0 && b.x+b.width<=620 && b.y+b.height<=338 &&
          [...document.querySelectorAll('button,aside,article,header,.pick,.line')].every(e=>e.scrollWidth<=e.clientWidth+1)
        }''')
    assert p.locator('#valB').text_content()=='100.000%'
    total=0
    for w in [320,375,540,768,850,920,1150]:
        p.set_viewport_size({'width':w,'height':850})
        for n,klist in enumerate([[2/3],[.5,1],[1/3,1]]):
            p.locator('[data-n="%d"]'%n).click()
            p.locator('#late').click()
            assert p.locator('#valB').text_content()==('100.000%' if n==0 else '0.338%')
            for j,k in enumerate(klist):
                p.locator('#mode').select_option(index=j)
                layout()
                p.locator('#first').click()
                assert p.locator('#phase').text_content()=='1.00'
                p.locator('#early').click()
                assert p.locator('#valB').text_content()=='100.000%'
                x=3-sqrt(5+4*cos(pi*k))
                r=1+(6-x)*(3-x)*((3-x)**2-3)/216
                data=p.evaluate('''()=>{
                 const slider=document.getElementById('time'), v=[];
                 for(let x=0;x<=1400;x+=5){
                    slider.value=x;
                    slider.dispatchEvent(new Event('input'));
                    v.push(['valA','valB'].map(k=>parseFloat(document.getElementById(k).textContent)));
                 }return v;
                }''')
                for t,pair in enumerate(data):
                    for y,rate in zip(pair,[1,r]):
                        assert abs(y-100*cos(t*pi/20*rate)**2)<.000501
                    total+=1
            p.locator('summary').click()
            layout()
        print(w,'px. All grids, modes, controls and text widths passed.')
    b.close()
    assert not errors,errors
    print(total,'pairs of probabilities passed. No external requests or page errors.')
