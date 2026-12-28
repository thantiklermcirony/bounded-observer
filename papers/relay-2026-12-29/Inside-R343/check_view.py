"""Offline R343 presentation checks. Python, Playwright and Chromium."""
from pathlib import Path
from fractions import Fraction as F
import csv, os, json, hashlib
from playwright.sync_api import sync_playwright

if not __debug__:
    raise RuntimeError("Use assertions.")
root=Path(__file__).resolve().parent
widths=(320,375,530,670,700,815,900,1071,1200)
links={"README.md","Copies.md","Depth.md","Relative.md","Reset.md","Checks.md","../Inside-R341/Sources.md"}

def check_rows(p):
    raw=p.locator("#measurements").text_content()
    assert hashlib.sha256(raw.encode()).hexdigest()=="ce8c4e95104ec81e84feee7e78415a6515fdaaedfb9cf3ba0af1e3fc6e42145e"
    rows=json.loads(raw)
    assert len(rows)==122
    # Compare every decimal, including trailing zeros, if the companion files are present.
    source=root.parent/"Inside-R341"/"Bao60.csv"
    yes=root/"witness"/"yes.csv"
    if source.is_file():
        assert [r[:3] for r in rows]==list(csv.reader(source.read_text(encoding="utf8").splitlines()))[1:]
    if yes.is_file():
        assert [r[3] for r in rows]==[r[-1] for r in csv.reader(yes.read_text(encoding="utf8").splitlines())]
    d=[(F(q)-F(m))/F(e) for a,m,e,q in rows]
    assert max(map(abs,d))<F("2.99920536")
    assert max(range(122),key=lambda i:abs(d[i]))==56
    assert p.locator(".value strong").all_text_contents()==["60","1,035","4,138","120"]
    assert "60 signal and 60 reference" in p.locator("#modelD").inner_text()
    assert "60"==p.locator(".depth strong").last.inner_text()
    assert "59 per group fails" in p.locator(".depth").inner_text()
    assert p.locator("#modelD a").get_attribute("href")=="Depth.md"
    assert set(p.locator("a").evaluate_all("a=>a.map(x=>x.getAttribute('href'))"))==links
    assert p.locator("#readout").inner_text()=="Row 57 of 122"
    visible=p.evaluate("""() => {
      const slider=document.querySelector('#index');
      return Array.from({length:122},(_,j)=>{
        slider.value=j+1;
        slider.dispatchEvent(new Event('input'));
        return [Array.from(document.querySelectorAll('#precise dd'),x=>x.textContent),
          document.querySelector('#gap').textContent]
      })
    }""")
    for i,(row,gap) in enumerate(visible):
        assert row==rows[i]
        assert abs(float(gap.split()[0].replace("−","-"))-float(d[i]))<5.001e-7

def layout(p,zoom,diff):
    seen=p.evaluate("""() => {
      const box=document.querySelector('#chart').getBoundingClientRect()
      const outside=Array.from(document.querySelectorAll('#chart circle,#chart path,#chart text,#chart line')).some(e=>{
         const b=e.getBoundingClientRect()
         return b.left < box.left-1 || b.right > box.right+1 || b.top<box.top-1 || b.bottom>box.bottom+1
      })
      const bad=Array.from(document.querySelectorAll('article,header,main,section,aside,button,footer,figure,dl,div,dd,p')).filter(e=>e.clientWidth && e.scrollWidth>e.clientWidth+1)
      return [outside,bad.map(e=>e.tagName+' '+e.className),document.documentElement.scrollWidth>innerWidth,
          document.querySelectorAll('#chart path.fit').length,document.querySelectorAll('#chart circle.published').length]
    }""")
    n=13 if zoom else 122
    assert seen==[False,[],False,n,0 if diff else n],seen
    assert p.locator("#legend").is_visible()!=diff
    assert p.locator("#diffLegend").is_visible()==diff

with sync_playwright() as pw:
    cfg={"executable_path":os.environ["BROWSER_PATH"]} if os.getenv("BROWSER_PATH") else {}
    b=pw.chromium.launch(headless=True,**cfg)
    p=b.new_page(offline=True)
    errors=[]
    p.on("pageerror",lambda e:errors.append(str(e)))
    p.on("request",lambda r:errors.append(r.url) if not r.url.startswith("file:") else None)
    p.goto((root/"index.html").as_uri())
    check_rows(p)
    assert '47.96%' in p.locator('#vacuum').inner_text()
    p.locator("summary").first.click()
    p.locator("summary").last.click()
    cases=0
    for width in widths:
        p.set_viewport_size({"width":width,"height":900})
        p.evaluate("()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve(true))))")
        for zoom,diff in [(False,False),(True,False),(True,True),(False,True)]:
            for mode,value in [("zoom",zoom),("residual",diff)]:
                button=p.locator("#"+mode)
                if (button.get_attribute("aria-pressed")=="true")!=value:
                    button.click()
                assert button.get_attribute("aria-pressed")==str(value).lower()
            for idx in (1,57,122):
                p.locator("#index").fill(str(idx))
                assert p.locator("#readout").inner_text()==f"Row {idx} of 122"
                assert p.locator("#prev").is_disabled()==(idx==1)
                assert p.locator("#next").is_disabled()==(idx==122)
                layout(p,zoom,diff)
                cases+=1
        p.locator("#peak").click()
        assert p.locator("#index").input_value()=="57"
        p.locator("#next").click()
        assert p.locator("#index").input_value()=="58"
        p.locator("#prev").click()
        p.locator("#index").press("ArrowLeft")
        assert p.locator("#index").input_value()=="56"
        p.locator("#zoom").click()
        p.locator('[data-row="54"] .fit').click()
        assert p.locator("#index").input_value()=="54"
    b.close()
    assert not errors,errors
print("122 measurements and 122 model probabilities matched the pinned decimals. All signed gaps verified.")
print(f"{cases} chart cases across {len(widths)} viewport widths, 320 to 1200 px.")
print("All four models, depth, chart selection, keyboard, zoom, row limits and links checked.")
print("No overflow, remote requests or script errors.")
