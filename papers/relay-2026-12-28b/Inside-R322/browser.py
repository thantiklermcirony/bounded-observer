"""R322 check all time positions against the 16-state Hamiltonians."""
from pathlib import Path
import os
from math import sqrt,pi
from playwright.sync_api import sync_playwright
from reserve import cell,fock
import numpy as np
assert __debug__
root=Path(__file__).resolve().parent
def ref(m,adjust):
    n=2*m*m-1
    x=sqrt((2*n+1)/2)/n if adjust else 2*m/n
    p=.5 if adjust else (n+2)/(2*(n+1))
    u=sqrt(p)*np.eye(16)[1]+sqrt(1-p)*np.eye(16)[2]
    T=2*pi*n/3
    t=T*np.arange(1001)/1000
    def path(beta):
        e,U=np.linalg.eigh(fock(*cell(1.,1.,-x,x,beta,0.)))
        return U@((U.T@u)[:,None]*np.exp(-1j*np.outer(e,t)))
    return 1-abs((path(0).conj()*path(sqrt(4.5))).sum(axis=0))**2

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['BROWSER_PATH'],headless=True)
    for width in (350,390,770,1220):
        page=browser.new_page(viewport=dict(width=width,height=890))
        errors=[]
        page.on("pageerror", lambda err:errors.append(str(err)))
        page.goto((root/'index.html').as_uri())
        assert page.locator('#prob').inner_text()=='0.00%'
        if width in (390,1220) and os.environ.get('SCREENSHOTS'):
            page.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'tick{width}.png'),full_page=True)
        for m in [2,3,4,8]:
            page.locator('#m').select_option(str(m))
            for adj in [False,True]:
                page.locator('#tune' if adj else '#orig').click()
                page.locator('#whole').click()
                assert page.locator('#prob').inner_text()==('100.00%' if adj else '0.00%')
                page.locator('#half').click()
                if not adj:assert page.locator('#prob').inner_text()=='100.00%'
                page.locator('#time').press('ArrowLeft')
                assert page.locator('#part').inner_text()=='0.499'
                values=page.evaluate('()=>Array.from({length:1001},(_,j)=>chance(j/1000,2*el("m").value**2-1))')
                y=ref(m,adj)
                assert np.max(abs(y-values))<1.e-11
                assert page.locator('#prob').inner_text()==('%.2f%%'%(100*y[499]))
                assert page.evaluate('()=>document.body.scrollWidth')<=width
        assert not errors
        print('width',width,'passed 8008 times and all controls')
        page.close()
    browser.close()
