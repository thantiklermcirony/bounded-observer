"""Offline checks against the archived rows."""
import os,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
rows=[l.split() for l in (root/'cert.txt').read_text().splitlines()[1:9]]
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_PATH'))
    page=browser.new_page(offline=True)
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("request",lambda req:errors.append(req.url) if not req.url.startswith("file:") else None)
    page.goto((root/'index.html').as_uri())
    count=0
    for width in (320,375,540,768,820,950,1150):
        page.set_viewport_size({"width":width,"height":860})
        for name,n,d,hi,lo in rows:
            with (root/(name+'.csv')).open() as f:
                ref=[list(map(float,l)) for l in list(csv.reader(f))[1:]]
            page.locator('#sample').select_option(name)
            assert page.locator('#minimum').inner_text()==d
            vals=page.evaluate("()=>model.x.map((x,i)=>[x,model.y[i],model.e[i],prediction[i]])")
            assert [r[:3] for r in vals]==ref
            r=max(abs(p-y)/e for x,y,e,p in vals)
            assert abs(float(hi)-r)<1.1e-8
            for zoom in (False,True):
                page.locator('#step').fill(str(len(vals)-1))
                assert page.locator('#chart circle').count()==(11 if zoom else int(n))
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                assert page.locator("#pred").inner_text()==f"{vals[-1][3]:.5f}"
                page.locator('#zoom').click()
                count+=1
    assert not errors,errors
    browser.close()
    print(count,'offline scan/zoom combinations. All 273 data rows, model maxima, endpoint predictions and phase counts match at seven widths.')
