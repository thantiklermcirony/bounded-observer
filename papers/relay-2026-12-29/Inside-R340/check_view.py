"""Offline numerical and layout checks for the R340 page. Python 3 + Playwright."""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright


def percent(value):
    return f"{100*value:.2f}".rstrip("0").rstrip(".")+"%"


def layout(page, width):
    assert page.evaluate("""() => {
        const nodes = [...document.querySelectorAll("main,header,article,aside,section,button,footer,details,.row")];
        if (document.documentElement.scrollWidth > innerWidth ||
            nodes.some(x => x.scrollWidth > x.clientWidth+1)) return false;
        const svg = document.querySelector("#diagram");
        if (!svg.clientWidth) return true;
        const box = svg.getBoundingClientRect();
        return [...svg.querySelectorAll("path,circle")].every(x => {
            const r=x.getBoundingClientRect();
            return r.left>=box.left-1 && r.right<=box.right+1 &&
                   r.top>=box.top-1 && r.bottom<=box.bottom+1;
        });
    }"""), width


with sync_playwright() as pw:
    cfg = {"executable_path": os.environ["BROWSER_PATH"]} if os.getenv("BROWSER_PATH") else {}
    browser = pw.chromium.launch(headless=True, **cfg)
    page = browser.new_page(offline=True)
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.on("request", lambda req: errors.append(req.url) if not req.url.startswith("file:") else None)
    page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
    assert page.locator("a").evaluate_all("(a)=>a.map(x=>x.getAttribute('href'))") == ["README.md", "Catalyst.md"]
    assert page.locator("#swaps").inner_text() == "93.75%"
    widths = [320, 375, 540, 768, 820, 950, 1150]
    first = second = 0
    for width in widths:
        page.set_viewport_size({"width":width, "height":880})
        page.locator("#battery").click()
        for levels in (2, 4, 8, 16):
            page.locator(f'[data-count="{levels}"]').click()
            for name, shift in [("up", 1), ("down", -1)]:
                page.locator("#"+name).click()
                assert page.locator("#swaps").inner_text() == percent(1-1/levels)
                paths = page.locator(".route").evaluate_all("(a)=>a.map(x=>[+x.dataset.start,+x.dataset.end])")
                assert paths == [[i, max(0, min(levels-1, i+shift))] for i in range(levels)]
                assert len([1 for i, j in paths if i == j]) == 1
                assert page.locator("#direction [aria-pressed=true]").count() == 1
                layout(page, width)
                first += 1
        page.locator("#loss").click()
        for value in (0, 35, 100, 175, 250, 300):
            if value in (0, 100, 300):
                page.locator(f'[data-value="{value}"]').click()
            else:
                page.locator("#gap").fill(str(value))
            x = value/100
            r = 1/(1+x*x)
            assert page.locator("#ratio").inner_text() == f"{x:.2f}"
            assert page.locator("#arrive").inner_text() == percent(r)
            assert page.locator("#miss").inner_text() == percent(1-r)
            assert page.locator("#signal").inner_text() == f"{r:.3f}"
            actual = page.locator("#arriveBar").evaluate("b=>b.getBoundingClientRect().width/b.parentElement.getBoundingClientRect().width")
            assert abs(actual-r) < .0002
            for choice in ["arrivals", "all"]:
                page.locator("#"+choice).click()
                assert page.locator("#reported").inner_text() == percent(r if choice == "all" else 1)
                assert page.locator("#denominator [aria-pressed=true]").count() == 1
                layout(page, width)
                second += 1
        page.locator("summary").click()
        layout(page, width)
        page.locator("summary").click()
    import math
    page.goto(Path(__file__).with_name("writer.html").resolve().as_uri())
    count=0
    for width in widths:
        page.set_viewport_size({"width":width,"height":880})
        for n,k in ((9,2),(9,1),(2,2),(12,5),(12,1)):
            page.locator("#m").fill(str(n))
            page.locator("#k").fill(str(k))
            L=2*n if k==1 else n-1
            q=math.ceil(n/k)
            assert page.locator("#bits circle").count()==2*n
            assert page.locator("#bits rect").count()==q
            assert page.locator("#power sup").inner_text()==str(q)
            for t in (0,28,50,97,100):
                if t in (0,28,100):page.locator('[data-t="'+str(t)+'"]').click()
                else:page.locator("#t").fill(str(t))
                x=math.pi*t/100
                op=math.cos(x/2)**(2*L)*math.sin(x)**(2*q)
                done=math.sin(x/2)**(2*L)*math.cos(x)**(2*q)
                for name,v in (("other",op),("done",done)):
                    assert abs(float(page.locator("#"+name).get_attribute("data-p"))-v)<1e-12
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                count+=1
    print(count,"static writer cases. Both probabilities and register groups checked.")
    browser.close()
    assert not errors, errors
    print(f"{first} battery cases and {second} postselection cases across {len(widths)} widths from 320 to 1150 px.")
    print("Battery routes, percentages, phase signals, bar widths and both report denominators checked.")
    print("No layout overflow, remote requests or script errors.")
