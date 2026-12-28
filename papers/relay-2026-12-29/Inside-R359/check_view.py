"""R359 offline viewer. Python, Playwright, and Chromium at BROWSER_PATH."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import isclose, sqrt
import os
from pathlib import Path

from playwright.sync_api import sync_playwright


if not __debug__:
    raise RuntimeError('Assertions must be enabled.')

getcontext().prec = 42
root = Path(__file__).resolve().parent
widths = (320, 360, 390, 480, 570, 571, 820, 865, 866, 1200)
signs = [-1, -1, 1, 1, 1, -1, 1, -1, 1, -1, -1, 1]


def close(actual, expected):
    assert isclose(actual, float(expected), abs_tol=2e-12), (actual, expected)


def reference(k, tick):
    """Independent decimal evaluation of the theorem and trial law."""
    error = D(tick)/3600
    w = D(3)/4-3*D(3).sqrt()*error
    minimum = max(D(0), (9*(2*w-1)/(k-9)-(1-w)**2)/27)
    if tick == 0:
        close(float(minimum), F(81-k, 432*(k-9)))
    h = w**2 + minimum*27
    population = [h if i == j == 0 else
                  (w-h)/3 if i*j == 0 else (1-2*w+h)/9
                  for i in range(4) for j in range(4)]
    result = [D(1)/2 + D(1)/(2*D(3).sqrt())]
    result += [D(1)/2 + D(1)/(6*D(3).sqrt())]*3
    marginal = sum(result[i]*population[4*i+j] for i in range(4) for j in range(4))
    both = sum(result[i]*result[j]*population[4*i+j] for i in range(4) for j in range(4))
    close(float(both-marginal**2), minimum)
    return w, minimum, population, marginal


def counterexample():
    """Compute the 144 corrected cell differences with rational arithmetic."""
    a = [F(99, 100), F(10049, 10000), F(10049, 10000)]
    errors = [(1-F(5, 6)/v)/2 for v in a]
    s = 1-sum(errors)
    neither = 9*(2*s-1)/71
    blocks = [[x*y*((neither if i == j == 0 else 0)-errors[i]*errors[j])/3
               for j, y in enumerate(a)] for i, x in enumerate(a)]
    values = [blocks[i//4][j//4] for i in range(12) for j in range(12)]
    assert abs(sum(values)/144) < F(1, 432*71)
    assert sum(values)/144 < 0
    return values


def verify_domain(page):
    rows = page.evaluate("""() => {
      const all=[];
      for(let k=33;k<=81;k++)for(let t=0;t<=20;t++){
        const r=ratio(k,t/3600), a=table(leastTable(r),'match');
        all.push([k,t,r.w,r.gap,r.supply,r.ratio,a.rms,a.mean,a.marginal[0]]);
      }
      return all;
    }""")
    assert len(rows) == 1029
    for k, tick, w, floor, supply, actual, rms, mean, marginal in rows:
        expected_w, gap, expected_supply, p = reference(k, tick)
        close(w, expected_w)
        close(floor, gap)
        close(rms, gap)
        close(mean, gap)
        close(marginal, p)
        close(sum(supply), 1)
        close(actual, max(expected_supply)/min(expected_supply))
        assert actual <= k+2e-12 and len(supply) == 16
        for x, y in zip(supply, expected_supply):
            close(x, y)


def compare_matrix(page, match=True):
    expected = counterexample()
    if not match:
        expected = [v*signs[j//12]*signs[j % 12] for j, v in enumerate(expected)]
    actual = page.evaluate('current')
    assert len(actual['cells']) == 144
    close(actual['mean'], sum(expected)/144)
    close(actual['rms'], sqrt(sum(x*x for x in expected)/144))
    close(actual['limit'], F(1, 432*71))
    for v, ref in zip(actual['cells'], expected):
        close(v, ref)
    for i, p in enumerate(actual['marginal']):
        close(p, .5+5*(1 if match else signs[i])/(12*sqrt(3)))


with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=os.environ['BROWSER_PATH'], headless=True)
    for width in widths:
        page = browser.new_page(viewport={'width': width, 'height': 930}, has_touch=width < 500)
        problems = []
        page.on('pageerror', lambda e: problems.append(str(e)))
        page.route('http**/*', lambda r: r.abort())
        page.goto((root/'index.html').as_uri())

        def fit():
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
            assert page.evaluate("""() => [...document.querySelectorAll('button, input, .cell')]
              .every(e=>e.scrollWidth<=e.clientWidth+1 &&
                  e.getBoundingClientRect().left >= 0 && e.getBoundingClientRect().right <= innerWidth+.1)"""), width

        def text(key):
            return page.locator('#'+key).inner_text()

        def click(selector):
            page.locator(selector).click()

        fit()
        if width == 1200:
            verify_domain(page)
        assert text('gap') == '0.46296' and text('guess') == '75.00%'
        assert text('both') == '68.750%' and text('ind') == '56.250%'
        assert text('actual') == '33.000' and '0.1887' in text('info')
        assert page.locator('.cell').count() == 16 and page.locator('.spot').count() == 144
        assert text('mean') == '−0.001092 pp' and text('rms') == '0.660654 pp'
        compare_matrix(page)
        click('#s143')
        assert 'Z4 × Z4' in text('which') and '−' in text('which')
        page.locator('#s143').press('Home')
        page.locator('#s132').press('ArrowUp')
        page.locator('#s120').press('ArrowRight')
        assert 'Z3 × X2' in text('which')
        click('[data-outcome=plus]')
        compare_matrix(page, False)
        assert text('mean') == '0.000000 pp'
        click('#mine')
        close(page.evaluate('current.rms'), F(1, 216))
        assert text('mean') == '0.000000 pp'
        click('[data-outcome=match]')
        assert text('mean') == '+0.462963 pp'
        click('[data-k="81"]')
        assert text('gap') == '0.00000' and text('rms') == '0.000000 pp'
        assert text('both') == text('ind') and 'possible' in text('bridgeTitle')
        click('[data-k="33"]')
        click('[data-e="18"]')
        assert text('gap') == '0.34018' and text('errValue') == '0.5000 pp'
        click('[data-k="80"]')
        assert text('gap') == '0.00000' and float(text('actual')) < 80
        page.locator('#err').press('End')
        assert text('errValue') == '0.5556 pp'
        page.locator('#cap').press('ArrowLeft')
        assert text('capValue') == 'K = 79'
        click('#counter')
        compare_matrix(page)
        click('[data-e="0"]')
        click('[data-k="45"]')
        assert text('gap') == '0.23148'
        compare_matrix(page)
        assert text('extra0') == text('extra1') == '0.0000 pp'
        click('#newSupply')
        assert text('extra0') == '5.7292 pp' and text('extra1') == '0.0000 pp'
        assert '24.033%' in text('compareSupply')
        fit()
        click('#oldSupply')
        assert text('extra0') == text('extra1') == '0.0000 pp'
        for link in page.locator('summary').all():
            link.click()
        fit()
        assert not problems, problems
        page.close()
    browser.close()
print('Ten widths. 1029 supply and error combinations, 16 populations, 144 cells under both conventions, pooled failure, independent limit, cutoff controls, uniform intervention and keyboard navigation passed.')
