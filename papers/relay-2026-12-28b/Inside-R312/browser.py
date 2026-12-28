"""R312 exercise the working page against exact rational predictions."""
from fractions import Fraction as F
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
from group import joined,hidden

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
        def inspect(n,j,x):
            assert p.evaluate('document.documentElement.scrollWidth')==width
            assert txt('length')==txt('clock')=='1.000'
            assert int(txt('jj'))==j
            assert abs(float(txt('second'))-joined(j,n,x))<5.01e-7
            assert abs(float(txt('weight').split()[-1])-hidden(j,n,x))<5.01e-7
            assert p.locator('#mixed rect').count()==n
            assert p.locator('#outcomes button').count()==n//2+1
            assert int(txt('bits').split()[0])==(n//2).bit_length()
            assert p.locator('#outcomes [aria-pressed=true]').text_content()==str(j)
        assert p.locator('#answer').is_hidden()
        p.locator('#join').click()
        assert p.locator('#answer').is_visible()
        inspect(16,8,F(1,4))
        if width in (390,1220) and os.environ.get('SCREENSHOTS'):
            p.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'room{width}.png'),full_page=True)
        for n in [4,8,16,17,32,64]:
            p.locator('#n').select_option(str(n))
            for x in ['.1','.25','.4']:
                p.locator('#x').select_option(x)
                p.locator('#j').press('End')
                inspect(n,n//2,F(x))
            p.locator('#outcomes button').nth(1).click()
            inspect(n,1,F(2,5))
            p.locator('#j').press('Home')
            inspect(n,0,F(2,5))
        p.locator('#join').click()
        assert p.locator('#answer').is_hidden()
        p.locator('#reset').click()
        inspect(16,8,F(1,4))
        assert not errors,errors
        p.close()
        print(width,"px. 32 comparisons passed, all controls, no overflow or page errors.")
    b.close()
