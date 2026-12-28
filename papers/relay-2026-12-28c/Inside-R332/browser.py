"""Offline browser check. Playwright and a Chromium browser required."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from math import sqrt,atan,pi
import os
from shares import share,center

root=Path(__file__).resolve().parent
with sync_playwright() as pw:
    opts={'headless':True}
    if 'BROWSER_PATH' in os.environ:
        opts['executable_path']=os.environ['BROWSER_PATH']
    b=pw.chromium.launch(**opts)
    for width in (350,390,768,1220):
        p=b.new_page(viewport={'width':width,'height':940})
        errors=[]
        p.on('pageerror',lambda err: errors.append(str(err)))
        p.goto((root/'index.html').as_uri())

        def check(inputs):
            assert p.evaluate('document.documentElement.scrollWidth')==width
            nums=p.locator('td').all_text_contents()
            target=share(inputs)
            assert abs(float(p.locator('#inner').text_content().split()[-1])-center(inputs))<5.1e-5
            for i in range(3):
                assert abs(float(nums[3*i][:-1])-100*target[i])<.00051
                assert nums[3*i]==nums[3*i+1]
            points=p.locator('#web circle').evaluate_all('(nodes)=>nodes.map(n=>["cx","cy","r"].map(k=>Number(n.getAttribute(k))))')
            x,y,r=points[3]
            for a,c,d in points[:3]:
                assert abs(((a-x)**2+(c-y)**2)**.5-d-r)<1e-5
            err=float(p.locator('#err').text_content().split()[0])
            assert (err==0)==(len(set(inputs))==1)
            if err>0:
                def loss(t):
                    return max(abs(target[i]*(sum(1/(1-target[j]+t) for j in range(3) if i!=j)-1))
                               for i in range(3))
                assert abs(min(loss(k/10000) for k in range(30001))*100-err)<.003
        check([1,4,8])
        if 'SCREENSHOTS' in os.environ and width in [390,1220]:
            p.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'view332-{width}.png'),full_page=True)
        p.locator('#match').click()
        check([4,4,4])
        p.locator('#r0').press('End')
        p.locator('#r1').press('Home')
        check([9,1,4])
        p.locator('#reset').click()
        check([1,4,8])
        assert not errors
        print(width,'layout, slider keys, reset, shares, inner tangencies and rival minimization passed.')
        p.close()
    b.close()
