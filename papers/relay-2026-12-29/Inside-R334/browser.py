"""Offline Playwright replay. Python uses actual radii and the triangle inradius."""
from math import atan, pi, sqrt
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
CODES = ('00', '01', '10', '11')
FACTORS = (1, 2, 4, 8, 16)


def predict(code, question, q):
    x, y = [3 if i == '1' else -3 for i in code]
    c = (9 - x - y) // 3
    prefix = [c + x, c + y, c]
    suffix = [3, 0, 3] if question == 0 else [0, 3, 3]
    assert sum(prefix) == 9 and min(prefix) >= 0
    radii = [1, 1, 1]
    for phase in (prefix, suffix):
        for which, count in enumerate(phase):
            for _ in range(count):
                for i in range(3):
                    if i != which:
                        radii[i] *= q
    a, b, c = radii
    rho = sqrt(a * b * c / (a + b + c))
    p = [2 * atan(rho / r) / pi for r in radii]
    assert abs(sum(p) - 1) < 1e-14
    success = p[question] if code[question] == '1' else 1 - p[question]
    return prefix, suffix, p, success


def percent(x):
    return '<0.001%' if 0 < x < .000005 else f'{100 * x:.3f}%'


def check_layout(page):
    assert page.evaluate("document.documentElement.scrollWidth === innerWidth")
    assert page.evaluate("""() => [...document.querySelectorAll('button, .trackBox, table, .card')]
                       .every(el => el.scrollWidth <= el.clientWidth + 1)""")


def check_draw(page, code, question):
    page.locator('#read').click()
    text = page.locator('#sample').text_content()
    label = 'ABC'.index(text.split()[2])
    guess = int(label == question)
    assert f'guess {guess}.' in text
    assert text.endswith('Correct.' if guess == int(code[question]) else 'Incorrect.')
    assert not page.locator('#read').is_visible()


def exercise(page):
    assert page.locator('#avg').text_content() == '97.570%'
    assert page.locator('#tape .empty').count() == 6
    assert page.locator('#read').count() == 0
    assert page.locator('#bench b').all_text_contents()[1:] == [
        percent((2 + sqrt(2)) / 4), percent((5 + sqrt(5)) / 8), '100.000%']
    check_layout(page)
    for index, q in enumerate(FACTORS):
        page.locator('#scale button').nth(index).click()
        scores = []
        for k, code in enumerate(CODES):
            page.locator('#bits button').nth(k).click()
            assert page.locator('#tape .empty').count() == 6
            assert page.locator('#counts .prob').all_text_contents() == ['—'] * 3
            for question in (0, 1):
                page.locator('#ask button').nth(question).click()
                before, add, probs, success = predict(code, question, q)
                scores.append(success)
                data = page.evaluate("""() => ({
                  tape: [...document.querySelectorAll('.slots')].map(e=>e.textContent),
                  rows: [...document.querySelectorAll('#counts td')].map(e=>e.textContent),
                  score: document.querySelector('#message b').textContent,
                  exact: trial(code,ask,q).p
                })""")
                assert data['tape'] == [''.join(v * n for v, n in zip('ABC', phase))
                                        for phase in (before, add)]
                for i, (x, y, prob) in enumerate(zip(before, add, probs)):
                    assert abs(data['exact'][i] - prob) < 1e-14
                    assert data['rows'][4*i:4*i+4] == [str(x), f'+{y}', str(x+y), percent(prob)]
                assert data['score'] == percent(success) + ' chance of success'
                check_layout(page)
        assert page.locator('#trials button').all_text_contents() == list(map(percent, scores))
        assert page.locator('#avg').text_content() == percent(sum(scores) / 8)
        check_draw(page, '11', 1)
    page.locator('#trials button').nth(4).click()
    assert page.locator('#bits [aria-pressed="true"]').text_content() == '10'
    assert page.locator('#ask [aria-pressed="true"]').text_content() == 'First bit'
    check_draw(page, '10', 0)
    for summary in page.locator('summary').all():
        summary.click()
        check_layout(page)


if __name__ == '__main__':
    with sync_playwright() as pw:
        options = {'headless': True}
        browser_path = os.getenv('BROWSER_PATH')
        if browser_path:
            options['executable_path'] = browser_path
        browser = pw.chromium.launch(**options)
        for width in (320, 390, 768, 1220):
            page = browser.new_page(viewport={'width': width, 'height': 920}, offline=True)
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto((ROOT / 'index.html').as_uri())
            exercise(page)
            assert not errors, errors
            print(width, 'px passed. 40 trials, direct radii, probabilities, averages, bounds, handoff, single draw and layout.')
            page.close()
        browser.close()
    for q in FACTORS:
        avg = sum(predict(code, t, q)[3] for code in CODES for t in (0, 1)) / 8
        print(f'q={q}   mean success {avg:.12f}')
