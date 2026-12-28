"""Pass the absolute path of the Chromium executable as the first argument."""
from pathlib import Path
import sys,os
from math import pi,sqrt
import numpy as np
from playwright.sync_api import sync_playwright
assert __debug__
def reference(m,k):
    n=2*m*m-1
    s=np.arange(1001)/1000
    a=np.diag([-1.,2.])
    b=a+3*sqrt(n+1)/n*np.array([[0.,1.],[1.,0.]])
    g=1.5*s/n
    linked=np.kron([[0.,1.],[1.,0.]],np.eye(2))
    out=[]
    for H in (a,b):
        K=np.block([[a,np.zeros((2,2))],[np.zeros((2,2)),H]])
        E,V=np.linalg.eigh(K[None,:,:]+g[:,None,None]*linked[None,:,:])
        y=np.einsum('mij,mj->mi',V,V[:,0,:]*np.exp(-1j*(2*pi*n/3)*k*E))
        out.append((abs(y[:,2:])**2).sum(axis=1))
    return np.stack(out,axis=1)
root=Path(__file__).resolve().parent
ref={(m,k):reference(m,k) for m in (2,3,4,8) for k in (1,2,4,10)}
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=sys.argv[1],headless=True)
    for w in (340,390,820,1260):
        page=browser.new_page(viewport=dict(width=w,height=880))
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto((root/'Inside-the-switch-R323.html').as_uri())
        if w in (390,1260) and os.getenv('SCREENSHOTS'):
            page.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'Switch{w}.png'),full_page=True)
        for m,k in ref:
            page.select_option('#k',str(k))
            page.select_option('#m',str(m))
            vals=page.evaluate('([m,k])=>Array.from({length:1001},(_,i)=>prob(m,k,i/1000))',[m,k])
            assert np.max(abs(vals-ref[m,k]))<2e-11
            for key,j in [('off',0),('flip',500//k),('twice',1000//k)]:
                page.locator('#'+key).click()
                a,b=ref[m,k][j]
                assert page.locator('#score').inner_text()==('%.4f%%'%(50*(1+abs(a-b))))
                assert page.locator('#'+key).get_attribute('aria-pressed')=='true'
            assert page.evaluate('()=>document.body.scrollWidth')<=w
            assert page.evaluate('()=>el("score").scrollWidth<=el("score").clientWidth')
        page.locator('#s').press('ArrowLeft')
        assert page.locator('#setting').inner_text()=='0.099'
        assert not errors
        print(w,'passed 16016 points and all controls')
        page.close()
    browser.close()
