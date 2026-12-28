"""R320 offline chart controls and direct compliance comparison."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
from pattern import matrix,parity,paired,pi
import numpy as np
assert __debug__
root=Path(__file__).resolve().parent
def vals(b,f):
    return sum(matrix(*parity(4,flag),1+b*f)[0] for flag in [True,False]).diagonal()
def check(x,y):assert abs(float(x)-y)<5.01e-8,(x,y)
f=paired(4)
g=(-1.)**np.arange(32)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['BROWSER_PATH'],headless=True)
    for width in (350,390,770,1220):
        p=browser.new_page(viewport=dict(width=width,height=890))
        errors=[]
        p.on("pageerror", lambda err:errors.append(str(err)))
        p.goto((root/'index.html').as_uri())
        assert p.locator('#topval').inner_text()=='0.0000000'
        assert p.locator('#botval').inner_text()=='0.0452522'
        if width in (390,1220) and os.environ.get('SCREENSHOTS'):
            p.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'rates{width}.png'),full_page=True)
        p.locator('#choice').select_option('3')
        p.locator('#contrast').press('ArrowLeft')
        check(p.locator('#botval').inner_text(),vals(.45,f)[3])
        p.locator('#mix').click()
        word=p.evaluate('()=>a')
        assert len(word)==32 and sum(word)==0 and set(word)=={-1,1}
        check(p.locator('#topval').inner_text(),vals(.45,np.array(word))[3])
        p.locator('#reset').click()
        assert p.locator('#name').inner_text()=='Alternating'
        assert p.evaluate('()=>a')==g.tolist() and p.evaluate('()=>paired')==f.tolist()
        rows=p.evaluate("""() => {
          const data=[]
          for(let i=5;i<=85;i+=5)for(let j=0;j<4;j++){
            by('choice').value=j;by('contrast').value=i
            by('contrast').dispatchEvent(new Event('input'))
            data.push([i/100,j,by('topval').innerText,by('botval').innerText,
                Number(by('floor').innerText),document.body.scrollWidth])
          }
          return data
        }""")
        assert len(rows)==68 and not errors
        for b,j,x,y,bound,w in rows:
            assert w<=width
            check(x,vals(b,g)[j])
            check(y,vals(b,f)[j])
            assert 0<=(b/(2*pi))**2-bound<1.001e-7 and float(y)>=bound
        print('width',width,'passed',len(rows),'presets and shuffle, reset, input checks')
        p.close()
    browser.close()
