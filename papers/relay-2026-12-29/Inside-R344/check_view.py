"""Offline R344 chart checks. Python, Playwright, Chromium and NumPy.
Run python -B check_view.py [PATH_TO_R344 PATH_TO_R341].
"""
import os, sys, json, hashlib
from math import gcd
from pathlib import Path
from playwright.sync_api import sync_playwright

if not __debug__:
    raise RuntimeError("Use assertions.")
root=Path(__file__).resolve().parent
lib,source=(map(Path,sys.argv[1:]) if len(sys.argv)>1 else (root,root.parent/"Inside-R341"))
sys.path.insert(0,str(lib.resolve()))
sys.argv=["flag.py",str(source)]
os.environ["OPENBLAS_NUM_THREADS"]="1"
import flag as f
import numpy as np

widths=(320,375,530,560,670,800,815,900,1200)
strides=[m for m in range(1,121) if gcd(m,121)==1]
links={"README.md","Rewire.md","Probe.md","Checks.md"}

def readings(page):
    raw=page.locator("#hybrid").text_content()
    assert hashlib.sha256(raw.encode()).hexdigest()=="b6573cb9f75281371eb361e9674a0f2c6b01bf8b96c398c939af8600de6f5d65"
    data=json.loads(raw)
    assert set(page.locator("a").evaluate_all("a=>a.map(x=>x.getAttribute('href'))"))==links
    assert page.locator("#stride option").evaluate_all("a=>a.map(x=>+x.value)")==strides
    models=[f.matrix_model(first,True) for first in (True,False)]
    for v,model in zip(data["v"],models,strict=True):
        f.near(f.wanted(model,f.signal,f.reference),v)
    for L,m in [(121,m) for m in strides]+[(60,1)]:
        actual=page.evaluate("""([n,k])=>{
           if(n===60)by("short").click();
           else {stride.value=k;stride.dispatchEvent(new Event("change"))}
           return [rows,+step.value,["p","a","b","gap","PI","PII"].map(id=>by(id).textContent)]
        }""",[L,m])
        x,j,txt=actual
        angles=np.arange(L)*np.pi*m/L
        a,b=[f.observe(u,f.signal,f.reference,angles) for u in models]
        f.near(a[0],b[0])
        f.near(x,[a[0].real,a[4].real,b[4].real])
        p,u,v=np.array(x)[:,j]
        f.near(list(map(float,txt[:4])),[p,u,v,abs(u-v)],5.01e-7)
        if L==121:
            assert abs(u-v)>.59
            for t,r in zip(txt[4:],(a,b)):
                six=f.fft(r[:,np.argsort(np.arange(L)*m%L)],60)
                val=f.product(six)
                assert t==f"P = {0.0 if abs(val)<1e-12 else val:.8f}"
        else:
            f.near(a,b)
            assert txt[4:]==["Unresolved"]*2
    print("Hybrid matrices. Ordinary and both real flag traces match direct simulation at all 110 full strides.")
    print("Recovered products 0.00550891 and 0.00000000. All six channels agree on the 60-step grid.")

with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True,executable_path=os.environ.get("BROWSER_PATH") or None)
    p=browser.new_page(offline=True)
    errors=[]
    p.on("pageerror",lambda e:errors.append(str(e)))
    p.on("request",lambda r:None if r.url.startswith("file:") else errors.append(r.url))
    p.goto((root/"index.html").as_uri())
    readings(p)
    p.locator("summary").click()
    for w in widths:
        p.set_viewport_size({"width":w,"height":850})
        for mode,n in (("full",121),("short",60)):
            p.locator("#"+mode).click()
            assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
            assert p.evaluate("""n=>[...document.querySelectorAll('.plot polyline')].length===4 &&
             [...document.querySelectorAll('.plot polyline')].every(x=>x.points.length===n)""",n)
            assert p.locator("#stride").is_visible()==(n==121)
            p.locator("#step").press("Home")
            assert p.locator("#gap").inner_text()=="0.000000"
            p.locator("#step").press("End")
            assert p.locator("#j").inner_text()==str(n-1)
            p.locator("#ordinary").click()
            assert 0<int(p.locator("#j").inner_text())<n-1
    browser.close()
    assert not errors,errors
print("Offline Chromium. Nine widths from 320 to 1200 px, both cycles, slider, plot selection and links passed.")
