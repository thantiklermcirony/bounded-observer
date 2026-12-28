"""R315 exercise the working page against exact rational predictions."""
from fractions import Fraction as F
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
from math import comb

root=Path(__file__).resolve().parent
assert __debug__
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ['BROWSER_PATH'],headless=True)
    for width in (350,390,770,1220):
        p=b.new_page(viewport=dict(width=width,height=850))
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto((root/'index.html').as_uri())
        def txt(i):
            return p.locator('#'+i).text_content()
        def inspect(k):
            assert p.evaluate('document.documentElement.scrollWidth')==width
            assert txt('score')==f'{k} of 57'
            assert p.locator('.col.active').count()==58-k
            for name,q,js in [('fp',F(5,6),range(k,58)),('fn',F(99,100),range(k))]:
                value=sum(comb(57,j)*q**j*(1-q)**(57-j) for j in js)
                if txt(name).startswith('<'):
                    assert value<F(1,1000000)
                else:
                    assert abs(float(txt(name)[:-1])-value*100)<.000051
        assert txt('avg')=='83.33%'
        inspect(54)
        if width in (390,1220) and os.environ.get('SCREENSHOTS'):
            p.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'phase{width}.png'),full_page=True)
        p.locator('#bit').click()
        assert txt('avg')=='75.00%'
        p.locator('#three').click()
        assert txt('avg')=='100.00%'
        p.locator('#two').click()
        assert txt('avg')=='83.33%'
        p.locator('#cut').press('Home')
        for k in range(42,58):
            if k>42:p.locator('#cut').press('ArrowRight')
            inspect(k)
        p.locator('#reset').click()
        inspect(54)
        assert not errors,errors
        p.close()
        print(width,"px. Three strategies and every threshold passed. No overflow or page errors.")
    b.close()
