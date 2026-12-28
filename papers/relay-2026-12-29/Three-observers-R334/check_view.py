"""Cross-check every displayed count with independent search on the graph."""
import os
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from playwright.sync_api import sync_playwright
with redirect_stdout(StringIO()):
    from nested import balls
rows=list(zip(*(balls((0,0,k,0),80,32) for k in (0,40,81))))
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.getenv('BROWSER_PATH') or None,headless=True)
    for w in (320,390,768,1220):
        page=browser.new_page(viewport={'width':w,'height':910},offline=True)
        errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto((Path(__file__).resolve().parent/'index.html').as_uri())
        assert page.locator('#now').text_content()=='30 steps'
        for n in range(3,33):
            data=page.evaluate('''n=>{
                const slider=document.querySelector('#n');
                slider.value=n;slider.dispatchEvent(new Event('input'));
                return [Array.from(document.querySelectorAll('article b')).map(e=>Number(e.textContent.replaceAll(',',''))),
                document.documentElement.scrollWidth===innerWidth]
            }''',n)
            assert data==[list(rows[n-1]),True],(data,n)
        for n in (4,10,20,30):
            page.get_by_role('button',name=str(n),exact=True).click()
            assert page.locator('#now').text_content()==str(n)+' steps'
        assert not errors,errors
        print(w,'px. 30 settings, 3 origins, exact graph search, preset buttons and layout passed.')
        page.close()
    browser.close()
