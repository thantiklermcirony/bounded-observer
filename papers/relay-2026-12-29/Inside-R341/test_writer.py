"""Offline Playwright checks for the R341 interruption illustration. Use BROWSER_PATH for Chromium."""
import math
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

if not __debug__:
    raise RuntimeError("Use assertions.")


def layout(page):
    assert page.evaluate("""() => {
      const nodes=[...document.querySelectorAll("main,header,article,aside,section,button,footer,details,.row")];
      if (document.documentElement.scrollWidth>innerWidth ||
          nodes.some(e => e.scrollWidth>e.clientWidth+1)) return false;
      const s=document.querySelector("#bars"), box=s.getBoundingClientRect();
      return [...s.querySelectorAll("g.layer rect,circle,text")].every(e=>{
         const r=e.getBoundingClientRect();
         return r.left>=box.left-1 && r.right<=box.right+1 &&
                r.top>=box.top-1 && r.bottom<=box.bottom+1;
      });
    }""")


def experiment(page, n, t):
    # Compare the displayed values with a direct Python binomial sum.
    if t in (0, 25, 50, 100):
        page.locator(f'[data-time="{t}"]').click()
    else:
        page.locator("#time").fill(str(t))
    state = page.evaluate("""() => {
      const el=id=>document.getElementById(id);
      const layers=[...document.querySelectorAll(".layer")].map(g=>[
         +g.dataset.index,+g.dataset.p,
         ...[...g.querySelectorAll("rect")].map(r=>+r.getAttribute("height"))]);
      return {layers,time:el("timeOut").textContent,n:el("stepsOut").textContent,
        after:+el("after").dataset.p,before:+el("before").dataset.p,
        loss:+el("loss").dataset.p,mid:+el("midpoint").dataset.p,
        shownAfter:el("after").textContent,shownLoss:el("loss").textContent,
        active:[...document.querySelectorAll("button[aria-pressed=true]")].map(b=>+b.dataset.time),
        bar:el("afterBar").clientWidth, width:el("afterBar").parentElement.clientWidth,
        ref:el("beforeBar").clientWidth};
    }""")
    p = math.sin(math.pi*t/200)**2
    vals = [math.comb(n, j)*p**j*(1-p)**(n-j) for j in range(n+1)]
    target = sum(x*x for x in vals)
    assert state["time"] == str(t)+"%" and state["n"] == str(n)
    assert state["before"] == 1 and abs(state["after"]-target) < 2e-12
    assert abs(state["loss"]-(1-target)) < 2e-12
    assert abs(state["mid"]-math.comb(2*n, n)/4**n) < 2e-12
    if t == 50:
        assert abs(state["mid"]-target) < 2e-12
    if t in (0, 100):
        assert state["shownAfter"] == "100%" and state["shownLoss"] == "0%"
    assert state["active"] == ([t] if t in (0,25,50,100) else [])
    assert abs(state["bar"]-target*state["width"]) <= 1
    assert state["ref"] == state["width"]
    assert len(state["layers"]) == n+1
    scale = math.ceil(max(vals)*20-1e-9)/20
    for j, (k, prob, height, together) in enumerate(state["layers"]):
        assert j == k and abs(vals[j]-prob) < 2e-12
        assert abs(height-140*prob/scale) < 1e-8
        assert abs(together-140*prob**2/scale) < 1e-8
    layout(page)


with sync_playwright() as pw:
    cfg = {"executable_path": os.environ["BROWSER_PATH"]} if os.getenv("BROWSER_PATH") else {}
    browser = pw.chromium.launch(headless=True, **cfg)
    page = browser.new_page(offline=True)
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.on("request", lambda req: errors.append(req.url) if not req.url.startswith("file:") else None)
    page.goto(Path(__file__).with_name("writer.html").resolve().as_uri())
    assert page.locator("a").evaluate_all("a=>a.map(x=>x.getAttribute('href'))") == ["README.md", "Interruption.md"]
    assert page.locator("#after").inner_text()=="16.12%"
    widths = [320, 375, 530, 768, 840, 950, 1150]
    count=0
    for width in widths:
        page.set_viewport_size({"width":width,"height":880})
        for n in (1,2,9,12,29,60):
            page.locator("#steps").fill(str(n))
            for t in (0,1,25,37,50,75,99,100):
                experiment(page,n,t)
                count+=1
        page.locator("#steps").fill("12")
        page.locator('[data-time="50"]').click()
        page.locator("#inspect").press("Home")
        assert page.locator("#selected").inner_text().startswith("Layer 0 of 12 ")
        page.locator("#inspect").press("ArrowRight")
        assert page.locator("#selected").inner_text().startswith("Layer 1 of 12 ")
        page.locator("#inspect").press("End")
        assert page.locator("#selected").inner_text().startswith("Layer 12 of 12 ")
        page.locator("#bars").scroll_into_view_if_needed()
        box=page.locator("#bars").bounding_box()
        page.mouse.click(box["x"]+46+(box["width"]-49)/2,box["y"]+90)
        assert page.locator("#selected").inner_text().startswith("Layer 6 of 12 ")
        page.locator("summary").click()
        layout(page)
        page.locator("summary").click()
    browser.close()
    assert not errors, errors
    print(f"{count} transfer cases across {len(widths)} widths from 320 to 1150 px.")
    print("Binomial probabilities, squared contributions, final success and midpoint identity checked.")
    print("Time shortcuts, layer selection by pointer and keyboard, and disclosure tested.")
    print("No layout overflow, remote requests or script errors.")

