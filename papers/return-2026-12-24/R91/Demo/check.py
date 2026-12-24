"""Standalone replay. Optionally check the local page through Playwright."""
from argparse import ArgumentParser
from cmath import exp
from fractions import Fraction as F
from functools import lru_cache
from html.parser import HTMLParser
from math import comb, fsum, isclose, pi, sqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")
PAGE=Path(__file__).resolve().with_name("index.html")
B=[comb(16,k)/65536 for k in range(17)]
U=[[exp(2j*pi*k*j/17)/sqrt(17) for k in range(17)] for j in range(17)]


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids={}
        self.refs=set()
        self.links=set()

    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        assert "src" not in attrs and tag not in ("link","iframe")
        if "href" in attrs:
            self.links.add(attrs["href"])
        if "id" in attrs:
            assert attrs["id"] not in self.ids
            self.ids[attrs["id"]]=attrs
        self.refs.update(attrs.get("for","").split())


def close(x,y,tol=2.e-12):
    assert isclose(x,y,rel_tol=2.e-11,abs_tol=tol),(x,y)


def site(k):
    # Generate coefficients of (1-x)^k (1+x)^(16-k).
    row=[1]
    for n in range(16):
        sign=-1 if n<k else 1
        row=[v+sign*w for v,w in zip(row+[0],[0]+row)]
    return [c*sqrt(B[k]/B[i])/256 for i,c in enumerate(row)]


H=[site(k) for k in range(17)]
modes=[[z*exp(-1j*pi*t*j) for j,z in enumerate(v)] for t in (0,.2,.5,.7) for v in H]


@lru_cache(None)
def reference(i,tick,delays):
    s=tick/100
    bias=[0.]*17
    bias[i],bias[16-i]=-s,s
    probs=[[(1+tag*x)/2 for x in bias] for tag in (-1,1)]
    visibility=fsum(sqrt(p[i]*p[16-i]) for p in probs)
    # Direct projection in both branches at a phase of maximum bias.
    wave=[b*exp(1j*k*pi/(16-2*i)) for k,b in enumerate(B)]
    yes=fsum(abs(sum(w*x for w,x in zip(wave,p)))**2/fsum(b*x for b,x in zip(B,p))
             for p in probs)
    gap=4*B[i]**2*s**2
    close(yes-abs(sum(wave))**2,gap)
    # Reconstruct every matching measurement, including the four delays.
    scores=[]
    for v in (modes if delays else U):
        scores.append(1-fsum(abs(sum(z.conjugate()*sqrt(x)*z for z,x in zip(v,p)))**2
                             for p in probs))
    for p in zip(*probs):
        close(fsum(p),1.)
    if delays:
        for k in range(51):
            close(scores[k],scores[k+17])
    else:
        for x in scores:
            close(x,scores[0])
    return visibility,gap,fsum(scores)/(68 if delays else 34),max(scores)


def calibration(i,tick,n,delays):
    visibility,gap,error,extra=reference(i,tick,delays)
    return dict(sign=(1+visibility)/2,visibility=visibility,gap=gap,error=error,
                detection=1-(1-error)**n,auxiliary=extra)


def retained(n,k,leaked):
    joint=passed=F(0)
    for j in range(n):
        targeted=j<k if not leaked else k>0
        chance=F(1,n*2**(k-int(targeted)))
        passed+=chance
        if targeted:
            joint+=chance
    return {"joint":joint,"pass":passed,"given":joint/passed}


def check():
    doc=Audit()
    doc.feed(PAGE.read_text(encoding="utf8"))
    assert doc.refs<=set(doc.ids)
    assert doc.links=={"../README.md","../Inside/README.md","../Baseline/Blind/README.md",
                       "../Baseline/Demo/index.html"}
    for name,expected in [("pair",(0,7,1,0)),("leak",(0,100,1,100)),("n",(1,500,1,100)),
                          ("batch",(2,32,1,16)),("bad",(0,16,1,1))]:
        assert tuple(int(doc.ids[name][key]) for key in ("min","max","step","value"))==expected
    print("PASS standalone HTML, labels, links, control ranges and defaults")
    for i,v in enumerate(H):
        for j,w in enumerate(H):
            close(fsum(a*b for a,b in zip(v,w)),int(i==j))
            close(v[j]**2,v[16-j]**2)
    for i in range(8):
        for tick in range(101):
            visibility,gap,error,extra=reference(i,tick,False)
            s=tick/100
            close(visibility,sqrt(1-s*s))
            loss=2-sqrt(1-s)-sqrt(1+s)
            close(error,.5*(1-(1-loss/17)**2))
            close(error,reference(0,tick,False)[2])
            scores=[1-(1-loss*v[i]**2)**2 for v in H]
            _,_,derr,peak=reference(i,tick,True)
            close(derr,fsum(scores)/17)
            close(peak,max(scores))
    assert reference(7,100,False)[1]/reference(0,100,False)[1]==130873600
    print("PASS 808 tag channels, return checks, 34 energy/Fourier and 68 position challenges")
    print(f"Full edge leak, peak return bias {reference(0,100,False)[1]*1e9:.9f} ppb")
    for delays in (False,True):
        sample=calibration(0,100,100,delays)
        name="Four delays" if delays else "Energy + Fourier"
        print(f"{name}, mean error {sample['error']:.9f}, detection in 100 uses {sample['detection']:.9f}")
    count=0
    for n in range(2,33):
        for k in range(n+1):
            private=retained(n,k,False)
            assert private["joint"]<=F(1,n)
            assert (private["joint"]==F(1,n))==(k in (1,2))
            assert private["given"]==F(2*k,n+k)
            assert retained(n,k,True)["given"]==int(k>0)
            count+=2
    print("PASS",count,"private and leaked index cases")


def browser(path):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as playwright:
        app=playwright.chromium.launch(executable_path=path,headless=True)
        for width in (320,390,810,1200):
            issues=[]
            page=app.new_page(viewport={"width":width,"height":930})
            page.on("pageerror",lambda err:issues.append(str(err)))
            page.on("request",lambda req:None if req.url.startswith("file:") else issues.append(req.url))
            page.goto(PAGE.as_uri())
            def get(name):
                return page.locator("#"+name)

            def layout():
                assert page.evaluate("document.documentElement.scrollWidth")<=width
                for key in ("bin","flat"):
                    assert page.locator("#"+key+" > div").count()==17
                    assert page.locator("#"+key+" .hit").count()==2
                assert page.evaluate("""() => Array.from(document.querySelectorAll('.hist')).every(plot=>{
                    const labels=Array.from(plot.querySelectorAll('span'),s=>s.getBoundingClientRect());
                    return labels.every((box,i)=>i===0||box.left>=labels[i-1].right);
                })""")

            layout()
            assert get("guess").inner_text()=="50%"
            assert get("bias").inner_text()=="0.9313 ppb"
            assert get("error").inner_text()=="3.386%"
            assert get("detect").inner_text()=="96.81%"
            get("delays").check()
            assert get("error").inner_text()=="6.609%"
            assert get("detect").inner_text()=="99.89%"
            get("mub").check()
            get("center").click()
            assert get("levels").inner_text()=="7 & 9"
            assert get("bias").inner_text()=="12.19%"
            assert get("error").inner_text()=="3.386%"
            get("edge").click()
            get("repair").click()
            assert get("guess").inner_text()=="100%" and get("detect").inner_text()=="0%"
            for i in range(8):
                get("pair").fill(str(i))
                get("leak").fill(str(99-i))
                get("n").fill("500")
                get("delays" if i%2 else "mub").check()
                layout()
            for index in range(2):
                page.locator("summary").nth(index).click()
            assert get("joint").inner_text()=="6.25%"
            get("expose").check()
            assert get("joint").inner_text()=="100%" and get("given").inner_text()=="100%"
            get("batch").fill("32")
            get("bad").fill("32")
            layout()
            assert page.locator("#pairs .bad").count()==32
            get("batch").fill("2")
            assert get("bad").input_value()=="2"
            get("bad").fill("0")
            assert get("pass").inner_text()=="100%" and get("given").inner_text()=="0%"
            get("reset").click()
            assert not get("expose").is_checked() and get("mub").is_checked()
            assert get("joint").inner_text()=="6.25%" and get("detect").inner_text()=="96.81%"
            layout()
            if width==1200:
                cases=[(i,t,n,d) for i in range(8) for t in range(101) for n in (1,100,500)
                       for d in (False,True)]
                actual=page.evaluate("rows=>rows.map(args=>calculate(...args))",cases)
                assert len(actual)==len(cases)
                for args,row in zip(cases,actual):
                    for key,x in calibration(*args).items():
                        close(row[key],x,1e-17 if key=="gap" else 2e-12)
                audits=[(n,k,leak) for n in range(2,33) for k in range(n+1) for leak in (False,True)]
                outcomes=page.evaluate("rows=>rows.map(args=>retained(...args))",audits)
                assert len(outcomes)==len(audits)
                for args,row in zip(audits,outcomes):
                    ref=retained(*args)
                    for key,x in ref.items():
                        close(row[key],float(x))
                print("PASS",len(cases),"JS challenges and",len(audits),"JS retention cases against Python")
            assert not issues,issues
            print("PASS offline display, labels and controls at width",width)
            page.close()
        app.close()


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--browser",metavar="CHROMIUM_PATH",help="add Playwright layout and numerical replay")
    options=parser.parse_args()
    check()
    if options.browser:
        browser(options.browser)
