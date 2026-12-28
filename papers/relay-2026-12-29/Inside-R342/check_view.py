"""R342 offline clock and archive illustration. Playwright with a Chromium executable."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

if not __debug__: raise RuntimeError("Use assertions.")

def layout(page):
    assert page.evaluate("""() => {
      const tree=document.querySelector("#tree"), box=tree.getBoundingClientRect();
      const clear=[...document.querySelectorAll("article,aside,main,button,nav,header,footer,.price,.row,.lineitem,details")]
         .every(e=>e.scrollWidth<=e.clientWidth+1);
      return clear && document.documentElement.scrollWidth<=innerWidth && [...tree.querySelectorAll("circle,path")].every(e=>{
        const r=e.getBoundingClientRect();
        return r.left>=box.left-1 && r.right<=box.right+1 && r.top>=box.top-1 && r.bottom<=box.bottom+1;
      });
    }""")

with sync_playwright() as pw:
    cfg={"executable_path":os.environ["BROWSER_PATH"]} if os.getenv("BROWSER_PATH") else {}
    browser=pw.chromium.launch(headless=True,**cfg)
    page=browser.new_page(offline=True)
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("request",lambda r:errors.append(r.url) if not r.url.startswith("file:") else None)
    page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
    assert set(page.locator("a").evaluate_all("a=>a.map(x=>x.getAttribute('href'))"))=={
        "README.md","Clock.md","Return.md","Archive.md","Errors.md","Checks.md"}
    assert page.locator("#total").inner_text()=="848"
    widths=(320,375,530,768,840,950,1150)
    cases=0
    for width in widths:
        page.set_viewport_size({"width":width,"height":920})
        for k in range(1,6):
            page.locator('[data-k="'+str(k)+'"]').click()
            assert page.locator("button[aria-pressed=true]").inner_text()==str(k)
            for n in (1,7,29,60):
                page.locator("#ticks").fill(str(n))
                state=page.evaluate("""() => {
                   const by=id=>document.getElementById(id).textContent;
                   return [["tickOut","yes","both","two","back","work","ends","total"].map(k=>+by(k)),
                     ["circle.prefix","circle.leaf","path"].map(s=>document.querySelectorAll("#tree "+s).length),
                     by("returnTime"),by("encoding"),by("soft"),by("limits")];
                }""")
                leaves=2**k
                work=2*n*(leaves-1)
                total=work+leaves
                q=(total-1).bit_length()
                assert state[0]==[n,2*n,2*n+1,2*n+2,4*n,work,leaves,total]
                assert state[1]==[leaves-1,leaves,2*leaves-2]
                assert f"tick {2*n}," in state[2]
                assert f"{q} qubits ({2**q} directions)" in state[3]
                assert f"to {work+1} directions" in state[4]
                assert ("bounds give 4" if n==1 else f"between {2*n+2} and {4*n} directions") in state[5]
                layout(page)
                cases+=1
        page.locator("summary").click()
        layout(page)
        page.locator("summary").click()
    browser.close()
    assert not errors,errors
    print(f"{cases} clock and archive cases across {len(widths)} widths from 320 to 1150 px.")
    print("Minimum dimensions, return bounds, history trees, tick-only minima and qubit capacity checked.")
    print("No layout overflow, remote requests or script errors.")

