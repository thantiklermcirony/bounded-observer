from playwright.sync_api import sync_playwright
from pathlib import Path
import os
root = Path(__file__).resolve().parent
with sync_playwright() as pw:
    opts = dict(headless=True)
    if 'BROWSER_PATH' in os.environ:
        opts['executable_path'] = os.environ['BROWSER_PATH']
    b=pw.chromium.launch(**opts)
    for w in [350,390,768,1220]:
        p=b.new_page(viewport={'width':w,'height':860})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto((root/'index.html').as_uri())
        def txt(i):
            return p.locator('#'+i).text_content()
        assert p.evaluate('document.documentElement.scrollWidth')==w
        assert [txt(i) for i in ['p0','p1','false','miss']]==['12.50%','38.41%','0.9204%','0.9357%']
        if 'SCREENSHOTS' in os.environ and w in [390,1220]:
            p.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'corner{w}.png'),full_page=True)
        p.locator('#same').click()
        assert txt('p0')==txt('p1') and abs(float(txt('false')[:-1])+float(txt('miss')[:-1])-100)<.00011
        p.locator('#exception').click()
        assert 'four-sign' in txt('explain')
        p.locator('#trials').press('End')
        assert txt('miss')=='100.0000%' and txt('false')=='0.0000%'
        p.locator('#trials').press('Home')
        assert txt('miss')=='0.0000%' and txt('false')=='100.0000%'
        p.locator('#reset').click()
        assert txt('cut')=='14'
        assert not errors
        p.close()
        print(w,'default predictions, controls, extremes, layout and browser checks passed.')
    b.close()
