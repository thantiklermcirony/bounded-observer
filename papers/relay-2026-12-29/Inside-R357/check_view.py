"""Offline tests. Chromium executable specified by BROWSER_PATH."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
from test import score as decision
if not __debug__:raise RuntimeError("Assertions required.")
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ['BROWSER_PATH'],headless=True)
    for width in (320,360,390,480,670,671,740,820,1024,1200):
        page=browser.new_page(viewport={'width':width,'height':920},has_touch=width<500)
        errors=[]
        page.on('pageerror',lambda e:errors.append(e))
        page.route('http**/*',lambda route:route.abort())
        page.goto((root/'index.html').as_uri())
        def fit():
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        def text(q):return page.locator('#'+q).inner_text()
        fit()
        if width in (390,1024) and os.getenv("SAVE_SHOTS"):
            page.screenshot(path=os.path.join(os.environ["SAVE_SHOTS"],str(width)+'.png'),full_page=True)
        assert page.locator('.bar').count()==3 and 'agree' in text('verdict')
        page.locator('[data-q="4"]').click()
        assert page.locator('.bar').count()==4 and '10.01%' in text('bars')
        assert '66.25%' in text('bars') and '56.24' in text('verdict')
        for i,(x,y) in enumerate([('73.26%','9.51%'),('6.96%','75.81%')]):
            page.locator('[data-b="'+str(i)+'"]').click()
            assert text('first')==x and text('both')==y
            fit()
        for k in (1,3):
            page.locator('[data-k="'+str(k)+'"]').click()
            assert text('decision').startswith('Reject')
            t,cut=page.evaluate('judge()')
            hit=[int(page.locator('#n'+str(i)).input_value()) for i in range(4)]
            assert cut==4_800_000*k*k and t==decision(k,hit)
            page.locator('#clear').click()
            assert text('decision').startswith('Enter')
            page.locator('#example').click()
            page.locator('#n0').fill(str(4000*k+1))
            assert text('decision').startswith('Enter')
            page.locator('#n0').fill('2.5')
            assert text('decision').startswith('Enter')
            for i in range(4):page.locator('#n'+str(i)).fill('0')
            assert 'does not reject' in text('decision')
            fit()
        page.locator('summary').click()
        fit()
        assert not errors, errors
        page.close()
    browser.close()
print("Ten widths. Four returns, both alternating fits, both budgets, integer scores, invalid counts and resets passed.")
