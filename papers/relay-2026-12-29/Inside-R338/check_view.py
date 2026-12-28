"""Offline layout and numerical checks for the R338 demo."""
import os
from math import sin,cos,sqrt,hypot
from pathlib import Path
from playwright.sync_api import sync_playwright
def fmt(z):
    return '%.3f%%'%(100*z)
with sync_playwright() as pw:
    cfg={'executable_path':os.environ['BROWSER_PATH']} if os.getenv('BROWSER_PATH') else {}
    b=pw.chromium.launch(headless=True,**cfg)
    p=b.new_page(offline=True)
    errors=[]
    p.on("pageerror",lambda e:errors.append(str(e)))
    p.on("request",lambda r:errors.append(r.url) if not r.url.startswith('file:') else None)
    p.goto(Path(__file__).with_name('index.html').resolve().as_uri())
    total=0
    for w in [320,375,540,768,820,950,1150]:
        p.set_viewport_size({'width':w,'height':880})
        for h in [True,False]:
            p.locator('#hidden' if h else '#motion').click()
            for v in [100,50,0 if h else 20,36,89]:
                if v in [100,50]:
                    p.locator('#equal' if v==100 else '#example').click()
                else:
                    p.locator('#valueRange').fill(str(v))
                x=v/100
                a,beta=(.38*hypot(x,1+x-x**3),.38*hypot(x,1-x+x**3)) if h else (.74,.74*x)
                C,D=cos(a),cos(beta)
                assert p.locator('#num').text_content()=='%.2f'%x
                assert p.locator('#p').text_content()==fmt((C+D)**2/4)
                assert p.locator('#r').text_content()==fmt((C*C+D*D-1)**2)
                assert p.locator('#gap').text_content()=='%.6f'%((C-D)**2/2)
                want=('Passes here' if x in (0,1) else 'Difference found') if h else fmt(1-sin((a-beta)/2)**2)
                assert p.locator('#value').text_content()==want
                assert p.evaluate("""()=>{
                  const box=document.querySelector('svg').getBoundingClientRect();
                  return document.documentElement.scrollWidth<=innerWidth &&
                    [...document.querySelectorAll('svg text,path,circle')].every(k=>{
                       const r=k.getBoundingClientRect();
                       return r.left>=box.left-2 && r.right<=box.right+2 && r.top>=box.top-2 && r.bottom<=box.bottom+6
                    }) && [...document.querySelectorAll('button,aside,article,header')].every(k=>k.scrollWidth<=k.clientWidth+1)
                }"""),(w,h,x)
                total+=1
    b.close()
    assert not errors,errors
    print(total,'offline cases. Both modes and seven widths. No remote requests or script errors.')
