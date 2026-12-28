"""Offline browser and independent exact interval checks for the R360 viewer."""
from fractions import Fraction as F
from itertools import combinations, product
from math import acos, asin, atan, isclose, pi, sqrt
import os
from pathlib import Path
from random import Random
from playwright.sync_api import sync_playwright


if not __debug__:
    raise RuntimeError('Assertions are required.')

root = Path(__file__).resolve().parent
widths = (320, 360, 390, 480, 560, 561, 820, 850, 851, 1200)


def check_exact(raw, answer):
    """Independently certify an optimum by the column interval test from Late.md.

    Scale all entries by 100 and the squared length by 10000. The intervals
    for eta times the squared length have centers ab and squared radii
    (h^2-a^2)(h^2-b^2). Above the entry bound, a touching pair certifies
    that decreasing the length would separate the intervals.
    """
    x = F(answer['exact'])*10000
    eta = F(answer['align'])
    floor = max(v*v for v in raw)
    assert -1 <= eta <= 1 and x >= floor
    if x == 0:
        assert all(t == 0 for t in raw)
    intervals = []
    for a, b in zip(raw[:3], raw[3:]):
        center = a*b
        radius2 = (x-a*a)*(x-b*b)
        assert (x*eta-center)**2 <= radius2
        intervals.append((center, radius2))
    if x > floor:
        touching = False
        for (a, u), (b, v) in combinations(intervals, 2):
            d = (a-b)**2-u-v
            if d >= 0 and d*d == 4*u*v:
                touching = True
        assert touching, (raw, x, eta)
    assert answer['same'] == (x == floor)
    assert isclose(answer['early'], asin(sqrt(floor)/100)/2, abs_tol=1e-14)
    if x > 10000:
        assert answer['late'] is None
    else:
        assert isclose(answer['late'], asin(sqrt(x/10000))/2, abs_tol=1e-14)


def all_cases(page):
    rng = Random(360)
    cases = list(product((-100, 0, 100), repeat=6))
    cases.extend([rng.randint(-100, 100) for _ in range(6)] for _ in range(500))
    for _ in range(20):
        a = [rng.randint(-100, 100) for _ in range(3)]
        cases.extend([a+a, a+[-v for v in a], a+[0, 0, 0]])
    cases.extend(page.evaluate('Object.values(examples)'))
    answers = page.evaluate('data => data.map(solve)', cases)
    assert len(answers) == len(cases) == 1295
    for raw, result in zip(cases, answers):
        check_exact(raw, result)


with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ['BROWSER_PATH'], headless=True)
    for width in widths:
        page = browser.new_page(viewport={'width': width, 'height': 930}, has_touch=width < 500)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.route('http**/*', lambda r: r.abort())
        page.goto((root/'index.html').as_uri())

        def fit():
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
            assert page.evaluate("""() => [...document.querySelectorAll('button,input,output,b')]
                .every(e=>!e.clientWidth || (e.scrollWidth<=e.clientWidth+1 &&
                e.getBoundingClientRect().left>=0 &&
                e.getBoundingClientRect().right<=innerWidth+.1))"""), width

        def text(id_):
            return page.locator('#'+id_).inner_text()

        def click(name, value):
            page.locator('[data-'+name+'="'+value+'"]').click()

        def budget_state():
            return page.locator('#thirdResult').get_attribute('data-state')

        fit()
        assert 'Twice' in text('ratio') and 'π/8' in text('earlyEndpoint')
        assert 'π/4' in text('lateEndpoint')
        assert page.locator('#certificate').is_hidden()
        click('start', 'seed')
        assert page.locator('#certificate').is_visible()
        assert '3.705' in text('ratio') and '0.21522385' in text('certificate')
        assert '0.21522386' in text('certificate')
        for t in (.21522385, .21522386):
            assert format(atan(t), '.11f') in text('certificate')
            assert format(pi/(4*atan(t)), '.3f') in text('ratio')
        page.locator('#replay').click()
        assert '367 rectangles' in text('replayResult') and 'depth 12' in text('replayResult')
        fit()
        click('start', 'pair')
        assert text('earlyEndpoint') == text('lateEndpoint') == '0'
        assert page.locator('#certificate').is_hidden()
        click('start', 'product')
        if width == 1200:
            all_cases(page)
        click('pick', 'bell')
        assert text('square') == '49/50'
        click('h', 'early')
        assert 'no common' in text('intervalNote')
        click('h', 'best')
        assert 'shared alignment' in text('intervalNote')
        click('pick', 'perfect')
        assert text('square') == '2' and text('late') == 'Impossible'
        click('h', 'cap')
        assert 'no common' in text('intervalNote')
        click('pick', 'same')
        assert text('square') == '16/25' and text('alignment') == '1'
        click('pick', 'zero')
        assert text('square') == '0' and text('early') == text('late')
        click('pick', 'two')
        assert text('early') == text('late') == f'{asin(.7)/2:.6f} rad'
        click('pick', 'mixed')
        page.locator('#c5').press('ArrowLeft')
        assert text('o5') == '+0.59'
        check_exact(page.evaluate('chosen.raw'), page.evaluate('chosen'))
        click('t', '3900')
        assert budget_state() == 'stop'
        click('rows', '2')
        assert budget_state() == 'fit'
        click('rows', '3')
        click('t', '4600')
        assert budget_state() == 'open'
        click('t', '4800')
        assert budget_state() == 'fit'
        for steps in (3876, 3877, 4499, 4500, 4769, 4770):
            page.locator('#angle').fill(str(steps))
            t = steps/10000
            assert budget_state() == ('stop' if t <= acos(sqrt(30/37)) else
                                      'fit' if t >= acos(2221/2500) else 'open')
        for entry in page.locator('summary').all():
            if entry.is_visible():
                entry.click()
        fit()
        assert not errors, errors
        page.close()
    browser.close()
print('Ten widths. Three starting resources, 367-rectangle integer endpoint certificate, 1295 exact two-row optima checked independently by rational intervals, presets, keyboard edits and three-row boundaries passed.')
