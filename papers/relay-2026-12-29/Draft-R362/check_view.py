"""Offline viewing and control checks. Set BROWSER_PATH to Chromium or Edge."""
import os
from math import sqrt,cos,sin,asin,pi
from pathlib import Path
from playwright.sync_api import sync_playwright

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
root=Path(__file__).resolve().parent
widths=[320,360,390,520,680,690,691,820,1000,1280]
with sync_playwright() as pw:
    b=pw.chromium.launch(headless=True,executable_path=os.getenv("BROWSER_PATH"))
    for w in widths:
        page=b.new_page(viewport={'width':w,'height':810})
        errors=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.route("https://**/*",lambda req:req.abort())
        page.goto((root/'index.html').as_uri())
        def text(name):
            return page.locator('#'+name).inner_text()
        def fit():
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),w
        assert text("win")=="96.23%" and text("diff")=="27.20 points"
        assert text("contrast")=="27.20 points" and text("limit")=="7.40 points"
        old=text("notes")
        fit()
        if w in (390,1280) and os.environ.get("SAVE_SHOTS"):
            page.screenshot(path=str(Path(os.environ["SAVE_SHOTS"])/f"notes{w}.png"),full_page=True)
        page.locator("#flip").check()
        assert text("win")=="69.04%" and text("notes")==old
        page.locator("#fresh").click()
        assert text("win")=="85.36%" and text("diff")=="0.00 points"
        page.locator("#target").click()
        page.locator("#mix").press("ArrowRight")
        assert text("d")=="0.07700"
        for flip in (True,False):
            page.locator("#flip").set_checked(flip)
            for j in [0,3,500,750,1000,2000,2600]:
                page.locator("#mix").fill(str(j))
                d=j/13000
                # Parametrize the prepared amplitudes directly.
                a=asin(sqrt(d/2))
                v=(1+cos(pi/4+(2*a if flip else -2*a)))/2
                assert text('win')==f"{100*v:.2f}%"
                assert text('classical')==f"{100*(1-(1-sin(2*a))**2/4):.2f}%"
                assert all(t==f"{100*d/2:.2f}%" for t in page.locator('.error').all_text_contents())
                assert text('contrast')==f"{100*sin(2*a)/sqrt(2):.2f} points"
                assert text('limit')==f"{50*d*(2-d):.2f} points"
                assert abs(float(page.locator('#bothPoint').get_attribute('cx'))-194-184*cos(2*a)/sqrt(2))<1.e-9
                fit()
        assert not errors, errors
        page.close()
    b.close()
print("Ten widths, 140 amplitude and shared-history comparisons, four-pattern region, local marginals, flip, presets and keyboard selection passed.")
