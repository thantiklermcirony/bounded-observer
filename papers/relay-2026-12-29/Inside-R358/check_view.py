"""Offline checks for the R358 viewer. Supply BROWSER_PATH to Chromium."""
import itertools
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from reference import score
from prices import brute, prices

if not __debug__:
    raise RuntimeError('Assertions required.')
root = Path(__file__).resolve().parent
options = (320, 360, 390, 480, 555, 556, 820, 860, 861, 1200)


def compare_loops(page):
    cases = page.evaluate("""
    () => {
      const result = [];
      for(let mask=0;mask<16;mask++) for(let strength=0;strength<16;strength++){
        dirs = names.map((_,j)=>(mask>>j)&1?-1:1);
        names.forEach((_,j)=>el('q'+j).value=(strength>>j)&1?101:100);
        draw();
        result.push([mask,strength,el('result').dataset.state,
                     names.map((_,j)=>el('node'+j).textContent)]);
      }
      el('reset').click();
      return result;
    }
    """)
    assert len(cases) == 256
    for mask, strength, status, nodes in cases:
        signs = [-1 if mask & (1 << j) else 1 for j in range(4)]
        conflict = strength == 15 and signs.count(-1) % 2 == 1
        if conflict:
            assert status == 'conflict' and nodes == ['?']*4
        else:
            assert status == 'fit' and all(v in ('+', '−') for v in nodes)
            for j, (start, end) in enumerate(itertools.product((0, 1), (2, 3))):
                if strength & (1 << j):
                    assert (nodes[start] == nodes[end]) == (signs[j] == 1)


def compare_scores(page):
    base = [560, 560, 980, 130, 130, 130, 310, 304, 396, 350]
    examples = [base]
    for i in range(10):
        for direction in [-1, 1]:
            a = base.copy()
            a[i] += direction
            if 3 <= i <= 6:
                a[3 if i == 6 else 6] -= direction
            examples.append(a)
    expected = [score(t[:3], t[3:7], t[7:]) for t in examples]
    assert len(set(expected)) == 3
    actual = page.evaluate("xs => xs.map(x => loadCounts(x, 'Example'))", examples)
    assert expected == actual


with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ['BROWSER_PATH'], headless=True)
    for width in options:
        page = browser.new_page(viewport={'width': width, 'height': 920}, has_touch=width < 500)
        errors = []
        page.on('pageerror', lambda err: errors.append(err))
        page.route('http**/*', lambda route: route.abort())
        page.goto((root/'index.html').as_uri())

        def fit():
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
            assert page.evaluate("""() => Array.from(document.querySelectorAll('button,input'))
                .every(e=>e.hidden || (e.getBoundingClientRect().left>=0 &&
                    e.getBoundingClientRect().right<=innerWidth+0.1))"""), width

        def text(q):
            return page.locator('#'+q).inner_text()

        def click(q):
            page.locator('#'+q).click()

        def key():
            return page.locator('#decision').get_attribute('data-key')

        fit()
        if width in (390, 1200) and os.getenv('SAVE_SHOTS'):
            page.screenshot(path=os.path.join(os.environ['SAVE_SHOTS'], str(width)+'.png'),
                            full_page=True)
        assert 'cannot coexist' in text('answer') and text('strong').lower() == '4 strong'
        assert '78.87%' in text('chance0') and key() == 'reject small class'
        assert text('bits') == '4.000 bits'
        if width == 1200:
            cases = page.evaluate('''() => {
              const found=[];
              for(let j=1;j<=8;j++) for(let k=0;k<64;k++){
                const q=[(k*17)%301,(k*41)%301,300,300-(k*23)%301];
                const prod=k%2?1:-1;
                el('copies').value=j; priceLoop(q,prod);
                found.push([j,q,prod,parseFloat(el('bits').textContent)]);
              }
              el('copies').value=4; draw(); return found;
            }''')
            for j,q,prod,got in cases:
                edges=[(k//2,2+k%2,prod if k==3 else 1,*prices(v/300,1/(2**j))) for k,v in enumerate(q)]
                assert abs(brute(edges)-got)<.000501
        click('weaken')
        assert 'works' in text('answer') and 'BB' in text('because') and '1/27' in text('vol3')
        assert page.locator('#mixrows tr').count() == 4
        assert page.locator('#mixrows tr').last.locator('td').all_text_contents() == ['-0.3333','0.0000','0.3333']
        assert '59.62%' in text('chance3') and text('strong').lower() == '3 strong'
        assert 'Sender A +' in text('assignment')
        click('reverse')
        assert 'Sender A −' in text('assignment')
        fit()
        page.locator('#q3').press('ArrowRight')
        assert 'cannot coexist' in text('answer')
        click('align')
        assert 'works' in text('answer')
        for i in range(4):
            click('flip'+str(i))
            assert 'cannot coexist' in text('answer')
            page.locator('#q'+str(i)).press('Home')
            assert 'works' in text('answer') and '50.00%' in text('chance'+str(i))
            page.locator('#q'+str(i)).press('End')
            click('flip'+str(i))
        click('reset')
        assert 'cannot coexist' in text('answer')
        if width == 1200:
            compare_loops(page)
        compare_scores(page)
        click('boundary')
        assert key() == 'reject small class'
        for field, value, result in [(0, '561', 'calibration inconclusive'),
                                     (7, '303', 'main test inconclusive'),
                                     (3, '131', 'invalid'), (1, '1001', 'invalid'),
                                     (3, '-1', 'invalid'), (6, '2.5', 'invalid'),
                                     (7, '701', 'invalid')]:
            page.locator('#n'+str(field)).fill(value)
            assert key() == result
            click('boundary')
        click('clear')
        assert key() == 'invalid'
        click('example')
        assert key() == 'reject small class' and text('sum') == 'Total 700 / 700'
        for summary in page.locator('summary').all():
            summary.click()
        click('weaken')
        assert page.locator('#mixture').is_visible()
        fit()
        assert not errors, errors
        page.close()
    browser.close()
print('Ten widths. All 256 sign and threshold patterns, endpoint fits, reversals, zero visibility, 512 entropy prices, 21 Python score comparisons per width, count validation and resets passed.')
