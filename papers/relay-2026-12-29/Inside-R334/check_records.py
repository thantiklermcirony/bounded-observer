"""Offline verification of records.html with Chromium and Playwright."""
import os
from math import acos, pi, sqrt
from pathlib import Path
from playwright.sync_api import sync_playwright


def shares(a, b, c, i):
    def squared(x, y):
        return x*x + y*y + 2*i*x*y

    def angle(x, y, z):
        cos = (x+y-z)/(2*sqrt(x*y))
        return acos(max(-1, min(1, cos))) / pi

    x, y, z = squared(a, b), squared(b, c), squared(c, a)
    return angle(x, z, y), angle(x, y, z), angle(y, z, x)


def expected(i):
    t = 512
    rows = [shares(*r, i) for r in [(t,t*t,1), (t,1,1), (1/t,t*t,1), (1/t,1,1)]]
    (u, o, _), (v, _, _), (w, r, _), (z, _, _) = rows
    s = (2-u-v+w+z)/4
    reward = 36+2*u-13*v-2*w+5*z-12*o-10*r
    return rows, s, reward, 2 + (s > .75) + (s > .875)


def verify_all(page):
    models = page.evaluate("Array.from({length:1001}, (_,i)=>model(i/1000))")
    for j, m in enumerate(models):
        rows, s, reward, binary = expected(j/1000)
        for observed, predicted in zip(m['rows'], rows):
            assert abs(sum(observed)-1) < 1e-13
            assert max(abs(x-y) for x, y in zip(observed, predicted)) < 5e-9
        assert abs(m['S']-s) < 1e-9
        assert abs(m['W']-reward) < 1e-7 and reward > 38
        assert abs(m['pred']-m['rows'][0][0]) < 1e-12
        assert m['binary'] == binary and m['full'] == max(3, binary)
    print('All 1001 slider positions passed independent cosine-law, score, alphabet and prediction checks.')


def layout(p):
    assert p.evaluate("document.documentElement.scrollWidth === innerWidth")
    assert p.evaluate("""() => [...document.querySelectorAll('button, section, article, table')]
                         .every(n => n.scrollWidth <= n.clientWidth + 1)""")


with sync_playwright() as pw:
    opts = {'headless': True}
    if os.getenv('BROWSER_PATH'):
        opts['executable_path'] = os.getenv('BROWSER_PATH')
    browser = pw.chromium.launch(**opts)
    for width in (320, 390, 768, 1220):
        p = browser.new_page(viewport={'width': width, 'height': 950}, offline=True)
        errors = []
        p.on('pageerror', lambda e: errors.append(str(e)))
        p.goto(Path(__file__).resolve().with_name('records.html').as_uri())
        if width == 320:
            verify_all(p)
        assert p.locator('#factor').input_value() == '0.5'
        for j, i in enumerate([0, .5, .501, .75, .9, 1]):
            p.locator('#keys button').nth(j).click()
            rows, s, reward, binary = expected(i)
            assert p.locator('#shown').text_content() == f'{i:.3f}'
            assert p.locator('#binary').text_content() == f'{binary} symbols'
            assert p.locator('#full').text_content() == f'{max(3,binary)} symbols'
            assert p.locator('#score').text_content() == f'{100*s:.4f}%'
            assert p.locator('#reward').text_content() == f'{reward:.4f} pts'
            assert p.locator('#pred').text_content() == f'{rows[0][0]:.6f}'
            assert p.locator('#actual').text_content() == f'{rows[0][0]:.6f}'
            for shown, val in zip(p.locator('td').all_text_contents(), sum(rows, ())):
                assert val < .00000051 if shown.startswith('<') else abs(float(shown)-val) < .00000051
            layout(p)
        p.locator('#factor').press('Home')
        p.locator('#factor').press('ArrowRight')
        assert p.locator('#shown').text_content() == '0.001'
        p.locator('summary').click()
        layout(p)
        assert not errors, errors
        print(width, 'px passed. Presets, slider keys, scores, costs, row probabilities, prediction and layout.')
        p.close()
    browser.close()
