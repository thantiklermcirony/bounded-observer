from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path=sys.argv[1])
    for width in [390,1220]:
        page=browser.new_page(viewport={'width':width,'height':920})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto((root/'index.html').as_uri())
        def el(s):return page.locator('#'+s)
        for n in [2,0,1,3,8,12,4,5,6,7,9,10,11]:
            el('jump'+str(n)).click()
            assert "recovered step "+str(n) in el('recovered').inner_text()
            el('budget').select_option('16')
            for places in [3,12]:
                el('digits').select_option(str(places))
                assert page.evaluate('document.documentElement.scrollWidth')<=width,(width,n,places)
                if n==2 and places==3:
                    assert el('count0').inner_text()=='5' and el('count1').inner_text()=='4'
                if n==0 and places==3:
                    assert '13' in el('actual0').inner_text() and '10' in el('actual1').inner_text()
                if n==8 and places==3:
                    assert el('leftReading').inner_text()=='1.000'
                    assert el('rightReading').inner_text()=='1.000'
                    el('precision').click()
                    assert el('leftReading').inner_text()!=el('rightReading').inner_text()
        el('jump2').click()
        el('forward').click()
        assert el('steps').inner_text()=='3'
        el('back').click()
        assert el('steps').inner_text()=='2'
        el('digits').select_option('3')
        el('observed').select_option('1.000')
        assert el('steps').inner_text()=='3'
        assert not errors,errors
        if len(sys.argv)>2:page.screenshot(path=str(Path(sys.argv[2])/('display'+str(width)+'.png')),full_page=True)
        print('PASS local rendering, all horizons, controls and rounding at width',width)
        page.close()
    browser.close()
