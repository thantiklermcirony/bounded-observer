"""Run with Playwright and Chromium. Set BROWSER_PATH to use local Edge."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from cmath import exp,pi
import os

root = Path(__file__).resolve().parent


def reference(t,word,extra):
    omega = [-2*pi/3,2*pi*extra,2*pi/3]
    amp = [sum(exp(-1j*(t-j)*z) for z in omega)/3 for j in range(3)]
    return [sum(abs(c)**2 for c,w in zip(amp,word) if w==a) for a in sorted(set(word))]


with sync_playwright() as pw:
    opts = dict(headless=True)
    if 'BROWSER_PATH' in os.environ:
        opts['executable_path'] = os.environ['BROWSER_PATH']
    b = pw.chromium.launch(**opts)
    for w in [350,390,768,1220]:
        p = b.new_page(viewport={'width':w,'height':860})
        errors = []
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.goto((root/'index.html').as_uri())

        def txt(i):
            return p.locator('#'+i).text_content()

        def measure(word):
            t = float(txt('now'))
            a,c = [reference(t,word,x) for x in [0,1]]
            assert p.locator('#rows tr').count()==len(a)
            for k,values in [('a',a),('b',c)]:
                for j,v in enumerate(values):
                    assert abs(float(txt(k+str(j))[:-1])/100-v)<0.000051
            idx = txt('symbol')
            assert txt('readA')==txt('a'+idx) and txt('readB')==txt('b'+idx)
            expected = sum(max(x,y) for x,y in zip(a,c))/2
            assert abs(float(txt('success')[:-1])/100-expected)<0.000051
            assert p.evaluate('document.documentElement.scrollWidth')==w
            assert p.locator('#presets [aria-pressed=true]').count()==int(t*2==int(t*2))
            assert p.locator('#rows [aria-pressed=true]').count()==1

        measure('012')
        assert [txt(i) for i in ['a0','a1','a2','b2','success']]==['44.44%','44.44%','11.11%','100.00%','94.44%']
        assert txt('symbol')=='2'
        assert p.locator('#centerCurve').evaluate('n=>n.getTotalLength()')>220
        assert p.locator('#extraCurve').evaluate('n=>n.getTotalLength()')>220
        if 'SCREENSHOTS' in os.environ and w in [390,1220]:
            p.screenshot(path=str(Path(os.environ['SCREENSHOTS'])/f'clock{w}.png'),full_page=True)
        for word in ('012','001'):
            if word=='001':
                p.locator('label:has(#merged) span').click()
                assert txt('symbol')=='1'
            for i in range(7):
                p.locator('#presets button').nth(i).click()
                measure(word)
                assert float(txt('now'))==i/2
            p.locator('#pick0').click()
            assert txt('symbol')=='0'
            for key in ['Home','ArrowRight','PageUp','End','ArrowLeft']:
                p.locator('#time').press(key)
                measure(word)
            p.locator('#plot').click(position={'x':109,'y':90})
            measure(word)
            assert 0<float(txt('now'))<3
            values=p.evaluate('Array.from({length:301},(_,i)=>predict(i/100))')
            for i,v in enumerate(values):
                for e in (0,1):
                    target=reference(i/100,word,e)
                    assert all(abs(actual[e]-x)<1e-12 for actual,x in zip(v,target))
        p.locator('#reset').click()
        measure('012')
        assert txt('now')=='0.50' and txt('symbol')=='2'
        assert not errors,errors
        p.close()
        print(w,'both words, 301 times per word, presets, keyboard, chart, reset and layout passed.')
    b.close()
