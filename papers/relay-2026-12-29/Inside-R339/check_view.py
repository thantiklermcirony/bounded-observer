"""Offline layout and numerical checks for the R339 demo."""
import os
from math import sin,cos,sqrt,hypot,pi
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
        for h in [False,True]:
            p.locator('#long' if h else '#short').click()
            for v in [50,100,0,35,20,89]:
                if v in [50,100,0]:
                    p.locator({50:'#half',100:'#equal',0:'#blind'}[v]).click()
                else:
                    p.locator('#speed').fill(str(v))
                    p.locator('#hold').fill(str(v*4))
                u=((32 if v else 64)*pi if h else (.35 if v else 2*pi)) if v in [0,50,100] else (v*4*64*pi/800 if h else v*4/100)
                x=(v or 50)/100
                args=[u*(1-x),u*(1+x)]
                def pblank(z,m):
                    import cmath
                    return abs(sum(cmath.exp(1j*z*j/m) for j in range(m))/m)**2
                def model(m):
                    if h:return 1-(1-(1-pblank(args[0],m))*(1-pblank(args[1],m)))**2
                    a,b=args
                    if m==16:return 2/3*(sin(a)*sin(b))**2
                    return 2/3*(1-(cos(a)*cos(a*sqrt(2)))**2)*(1-(cos(b)*cos(b*sqrt(2)))**2)
                assert p.locator('#ratio').text_content()=='%.2f'%x
                for name,m in [('#a',1024),('#b',16)]:
                    want=fmt(model(m)).replace('-0.000%','0.000%')
                    assert p.locator(name).text_content()==want,(h,v,name,want)
                if v==50 and not h:assert p.locator('#value').text_content()=='905 trials'
                if v==0 and not h:assert p.locator('#value').text_content()=='No signal'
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
