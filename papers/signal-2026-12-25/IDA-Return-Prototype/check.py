from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
if not __debug__ or len(sys.argv)!=2:
    raise RuntimeError('Enable assertions and specify the path to Chromium')
card=Path(__file__).resolve().parent/'IDA-A-Way-Back.html'
with sync_playwright() as pl:
    browser=pl.chromium.launch(executable_path=sys.argv[1],headless=True)
    for w in [320,390,768,1200]:
        page=browser.new_page(viewport={'width':w,'height':870},device_scale_factor=.8)
        errs=[]
        nets=[]
        page.on('pageerror',lambda e:errs.append(str(e)))
        page.on('request',lambda r:nets.append(r.url) if not r.url.startswith('file:') else None)
        page.goto(card.as_uri())
        def ok(k):
            assert page.is_visible('#'+k) and not errs and not nets, (k,errs,nets)
            assert page.evaluate('document.documentElement.scrollWidth')<=w
        def click(k):page.click('#'+k)
        ok('start')
        click('quiet')
        ok('pause')
        assert not page.is_visible('#show')
        click('finish')
        ok('end')
        click('again')
        click('make')
        click('check')
        ok('write')
        assert page.inner_text('#status')
        sample='<script>hello</script> 1+1'
        page.fill('#step',sample)
        click('check')
        ok('card')
        assert page.inner_text('#paper')==sample
        click('hide')
        ok('pause')
        assert page.inner_text('#paper')=='' and not page.input_value('#step')
        click('show')
        ok('card')
        assert page.inner_text('#paper')==sample
        click('edit')
        page.fill('#step','z'*160)
        click('check')
        ok('card')
        click('done')
        ok('end')
        assert not page.inner_text('#paper') and not page.input_value('#step')
        click('again')
        click('make')
        page.fill('#step',sample)
        click('physical')
        click('hide')
        click('show')
        assert 'paper' in page.inner_text('#paper') and not page.input_value('#step')
        click('hide')
        click('erase')
        ok('end')
        click('again')
        click('stay')
        ok('end')
        click('again')
        click('make')
        page.fill('#step','discard after refresh')
        click('check')
        click('hide')
        page.reload()
        ok('start')
        assert not page.input_value('#step') and not page.inner_text('#paper')
        page.close()
        print(w,'px, pause, opt out, paper, read, literal text, edit, clear and reload. No network requests.')
    browser.close()
