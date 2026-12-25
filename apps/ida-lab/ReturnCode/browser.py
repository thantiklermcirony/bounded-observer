"""Rehearse synthetic paths. Supply a Chromium binary or use Playwright's."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
if not __debug__: raise RuntimeError('Enable assertions')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=sys.argv[1] if len(sys.argv)>1 else None,headless=True)
    for width in (320,390,768,1200):
        page=b.new_page(viewport={'width':width,'height':870})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda req:errors.append(req.url) if not req.url.startswith('file:') else None)
        page.goto(Path(__file__).with_name('index.html').as_uri())
        def check():
            assert page.evaluate('document.documentElement.scrollWidth')<=width and not errors,errors
        def jump(button='next'):
            page.locator('#'+button).click()
            check()
        check()
        for k in range(3):
            jump('k'+str(k))
            for m in (1,4,8,64):
                page.locator('#states').fill(str(m))
                n=8**(2-k)
                value=page.locator('#best').text_content()
                assert float(value[:-1])==100*min(1,m/n)
                assert page.locator('#dots i.covered').count()==min(m,n)
                check()
        for target in (0,1):
            for saved in (0,1):
                page.evaluate('''([t,s])=>{let v=[t*.75,s*.75,0,.125,.75,.875]; Math.random=()=>v.shift()}''',[target,saved])
                jump()
                def stage():return page.locator('#stage').inner_text()
                assert 'Return to row '+'AB'[target] in stage()
                assert page.locator('.keep').all_inner_texts()==[['1','2'],['7','8']][saved]
                jump()
                assert 'Take the time' in stage()
                assert page.locator('.ticket').count()==0 and page.locator('#lab').is_hidden()
                jump()
                assert 'effort' in stage() and page.locator('.ticket').count()==0
                jump()
                assert page.locator('.keep').all_inner_texts()==[['1','2'],['7','8']][saved]
                jump()
                assert ('was '+['1 2','7 8'][target]+'.') in stage()
                jump()
                assert page.evaluate('digits===null && goal===null && saved===null')
        page.reload()
        for at in range(1,5):
            for _ in range(at):jump()
            jump('stop')
            assert page.evaluate('digits===null && goal===null && saved===null && step===0')
        jump()
        page.reload()
        assert page.evaluate('step===0 && digits===null && !localStorage.length && !sessionStorage.length')
        check()
        page.close()
        print(width,'px: four assignments, four stops, reload, twelve calculator cases, no external requests.')
    b.close()
