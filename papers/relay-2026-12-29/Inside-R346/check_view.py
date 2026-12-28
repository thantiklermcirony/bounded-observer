"""Local Chromium check. Set BROWSER_PATH to a Chromium executable."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
if not __debug__:raise RuntimeError('Assertions required.')
root=Path(__file__).resolve().parent
with sync_playwright() as api:
    b=api.chromium.launch(executable_path=os.environ['BROWSER_PATH'],headless=True)
    for width in (320,360,390,480,745,748,820,1024,1200):
        page=b.new_page(viewport={'width':width,'height':940},has_touch=width<500)
        errors=[]
        page.on('pageerror',lambda e:errors.append(e))
        page.route('http**/*',lambda route:route.abort())
        page.goto((root/'index.html').as_uri())
        for alt in (False,True):
            page.locator('#alternate' if alt else '#frozen').click()
            assert page.locator('#switch').is_visible()!=alt
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert page.locator('#one').text_content()==('9.55%' if alt else '3.24%')
            assert page.locator('#two').text_content()==('2.19%' if alt else '7.56%')
            for n in range(1,13):
                v=n%2*18 if alt else (0,18,36,18)[n%4]
                page.locator('#n').fill(str(n))
                assert page.locator('#nread').text_content()==f'{n} · both {v}%'
                assert float(page.locator('[data-rate]').nth(n-1).get_attribute('data-rate'))==v/100
            if not alt:
                page.locator('#switch').tap() if width<500 else page.locator('#switch').click()
                assert page.locator('#one').text_content()=='1.62%'
                assert page.locator('#two').text_content()=='3.78%'
        page.locator('#frozen').click()
        assert not errors
        if os.getenv('AUDIT_CAPTURE') and width in (390,1024):
            page.screenshot(path=str(Path(os.environ['AUDIT_CAPTURE'])/f'{width}.png'),full_page=True)
        page.close()
    b.close()
print('Two models in each of two comparisons, 12 counts per comparison and both midpoint instruments.')
print('Nine widths from 320 to 1200 pixels, mobile touch and all 216 rate readings passed offline.')
