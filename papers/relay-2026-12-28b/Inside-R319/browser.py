"""R319 offline interactive controls and real matrix checks."""
from pathlib import Path
from math import comb
from playwright.sync_api import sync_playwright
from legendre import columns
import os
import numpy as np

assert __debug__
root=Path(__file__).resolve().parent
ref={}
for d in range(1,13):
    x,U,w=columns(d)
    for L in range(4,65):
        a=U.T@(w*np.exp(2j*np.pi*x/L))
        ref[d,L]=np.abs(a)**2

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['BROWSER_PATH'],headless=True)
    for width in (350,390,770,1220):
        p=browser.new_page(viewport=dict(width=width,height=890))
        errors=[]
        p.on("pageerror", lambda err:errors.append(str(err)))
        p.goto((root/'index.html').as_uri())
        assert p.locator('#one').inner_text()=='1.1476e−6'
        if width in (390,1220) and os.environ.get('SCREENSHOTS'):
            p.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'choice{width}.png'),full_page=True)
        p.locator('#dims').press('ArrowLeft')
        assert p.locator('#amount').inner_text()=='3'
        p.locator('#period').press('ArrowRight')
        assert p.locator('#layers').inner_text()=='17'
        data=p.evaluate("""() => {
          let rows=[]
          for(let d=1;d<=12;d++){
            el('dims').value=d
            for(let L=4;L<=64;L++){
              el('period').value=L
              el('period').dispatchEvent(new Event('input'))
              let a=Array.from(document.querySelectorAll('.bar'),v=>+v.dataset.value)
              rows.push([d,L,a,el('one').innerText,el('sum').innerText,document.body.scrollWidth])
            }
          }
          return rows
        }""")
        assert len(data)==732 and not errors
        for d,L,a,first,total,w in data:
            assert w<=width and len(a)==d
            y=ref[d,L]
            assert np.max(abs(y-a))<2.e-13
            assert abs(float(total.replace('−','-'))/sum(y)-1)<5.1e-5
            z=2*comb(2*d,d)/4**d*np.sin(np.pi/L)**(2*d)
            assert abs(float(first.replace('−','-'))/z-1)<5.1e-5
        print('width',width,'passed',len(data),'settings')
        p.close()
    browser.close()
