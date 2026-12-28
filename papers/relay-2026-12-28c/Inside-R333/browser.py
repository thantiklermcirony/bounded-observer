"""Offline replay with Playwright, Chromium and the accompanying orders.py."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
from orders import grid, low, high, indices

root = Path(__file__).resolve().parent
vertices, faces = grid(6)
expected = []
for kind in (low, high):
    world = []
    for vals in kind(vertices, 6):
        sorted_values = sorted(vals.values())
        ranks = [1 + sorted_values.index(vals[p]) for p in vertices]
        ix = indices(vertices, faces, vals)
        world.append([ranks, [ix[p] for p in vertices]])
    expected.append(world)


def check(p):
    assert p.evaluate("document.documentElement.scrollWidth === innerWidth")
    assert p.evaluate("""() => [...document.querySelectorAll('article, button, .case')]
                          .every(x=>x.scrollWidth <= x.clientWidth + 1)""")
    assert p.locator('#maps b').all_text_contents() == ['Q₁ = 4', 'Q₁ = 72']


with sync_playwright() as pw:
    opts = {'headless': True}
    browser_path = os.getenv('BROWSER_PATH')
    if browser_path:
        opts['executable_path'] = browser_path
    b = pw.chromium.launch(**opts)
    for width in (320, 390, 700, 768, 1220):
        p = b.new_page(viewport={'width': width, 'height': 940}, offline=True)
        errors = []
        p.on('pageerror', lambda e: errors.append(str(e)))
        p.goto((root / 'index.html').as_uri())
        check(p)
        actual = p.evaluate("worlds.map(w=>w.map(v=>[v.ranks,v.idx]))")
        assert actual == expected
        assert p.evaluate("bad") == [264, 0]
        assert p.evaluate("""() => faces.length === 72 && worlds.every(w => faces.every(f => {
          const counts = new Map();
          for (const v of w) {
            const key = f.slice().sort((a,b)=>v.ranks[a]-v.ranks[b]).join(',');
            counts.set(key,1+(counts.get(key)||0));
          }
          return counts.size===6 && [...counts.values()].every(c=>c*6===w.length);
        }))""")
        assert p.locator('.metric b').all_text_contents() == ['11/18', '0']
        p.locator('#scope button').first.click()
        assert p.locator('.metric b').all_text_contents() == ['1/6', '1/6']
        assert p.locator('.reading').count() == 2
        check(p)
        before = p.locator('#sample').input_value()
        p.locator('#switch').click()
        assert p.locator('#sample').input_value() == before
        assert p.locator('.reading').count() == 4
        for i, order in enumerate(('ABC','ACB','BAC','BCA','CAB','CBA')):
            p.locator('#orders button').nth(i).click()
            c, d, e, f = p.locator('.reading strong').all_text_contents()
            assert c == e == ' < '.join(order)
            assert d != f and c.replace('C','D') == f
            assert p.evaluate('chosen().map(w=>w.length)') == [72,1]
            assert p.evaluate('chosen()[0].filter(x=>x.mismatch).length') == [60,12,60,12,60,60][i]
            p.locator('#switch').click()
            c, d, e, f = p.locator('.reading strong').all_text_contents()
            assert c == e and d == f
            check(p)
        p.locator('#sample').press('End')
        assert p.locator('#number').text_content().endswith('72 of 72')
        p.locator('#sample').press('Home')
        assert p.locator('#number').text_content().endswith('1 of 72')
        for j in (1,0):
            p.locator('#mode button').nth(j).click()
            nums = list(map(int,p.locator('#maps circle + text').all_text_contents()))
            assert nums == p.evaluate("chosen().flatMap(w=>w[0]." + ('ranks','idx')[j] + ")")
            check(p)
        p.locator('summary').click()
        check(p)
        assert not errors, errors
        print(width, 'px passed. All 438 rank maps and indices match orders.py. Uniform orders on 72 faces, both views, rates, controls and layout passed.')
        p.close()
    b.close()
