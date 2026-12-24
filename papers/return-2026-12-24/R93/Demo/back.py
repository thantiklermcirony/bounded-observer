from pathlib import Path
import sys
from math import sqrt
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(headless=True, executable_path=sys.argv[1],args=['--disable-background-networking'])
    page=b.new_page(viewport=dict(width=1100,height=1060))
    page.context.set_offline(True)
    errors=[]
    page.on("pageerror",lambda err: errors.append(str(err)))
    page.goto((root/'backwards.html').as_uri())
    if len(sys.argv)>2: page.screenshot(path=sys.argv[2],full_page=True)
    for width in (320,390,820,1100):
        page.set_viewport_size(dict(width=width,height=1050))
        for q in (.18,.27,.4,.63,.88):
            for z in (0,.5,1.35,3):
                for h,j in ((.05,.95),(.45,.55),(.22,.75)):
                    data=page.evaluate("""y=>{
                        ids.forEach((id,i)=>el(id).value=y[i])
                        update()
                        return [el('ratio').innerText,el('scales').innerText,document.documentElement.scrollWidth,
                        ...[y[2],y[3]].map(v=>crossing(x=>{
                        const n=1/(1+y[1]),u=n*(1-y[0]**2)/2,c=n*(1-y[0])/2
                        return (x*(u-x)/(1-2*x/n)/(c*c))**3},
                        (1-y[0]**2)/2/(1+y[1]),(1-y[0])/2/(1+y[1]),v))]}""",[q,z,h,j])
                    assert data[2]<=width and abs(float(data[0][:-1])/100-q)<1e-8
                    M=1/(1+z)
                    assert data[1]==f'Apparent masses {M:.5f} \u2192 {M*q:.5f}'
                    for row,v in zip(data[3:],(h,j)):
                        prod=(M*(1-q)/2)**2*v**(1/3)
                        s=M*(1-q*q)/2+2*prod/M
                        assert abs(row['p']-s)<1e-11 and abs(row['q']-prod)<1e-11
        page.get_by_text('Reset',exact=True).click()
        assert page.locator('#ratio').inner_text()=='40.00%'
        print('PASS inverse and forward calculations, reset and layout at width',width)
    assert not errors
    print('PASS 240 synthetic inversions and 480 crossing pairs offline')
    b.close()
