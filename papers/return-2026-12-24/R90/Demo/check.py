"""R90 offline clock demo. Optional Edge/Chromium test uses Playwright."""
from argparse import ArgumentParser
from cmath import exp
from functools import lru_cache
from html.parser import HTMLParser
from math import comb, fsum, isclose, pi, sin
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")
PAGE = Path(__file__).resolve().with_name("index.html")
B = [comb(16,k)/65536 for k in range(17)]


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
        self.refs = set()
        self.links = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        assert "src" not in attrs and tag not in ("link","iframe")
        if "href" in attrs:
            self.links.add(attrs["href"])
        if "id" in attrs:
            assert attrs["id"] not in self.ids
            self.ids[attrs["id"]] = attrs
        self.refs.update(attrs.get("for","").split())


@lru_cache(None)
def bias(m,mode,erase):
    if erase:
        return [0.]*17
    if mode=="rare":
        return [1.]+[-1.]*16
    if m==8:
        return [0.]*17
    # Multiply the 2m+1 complex linear factors in a different order to JS.
    c = [1.]
    for j in range(-m,m+1):
        root = exp(2j*pi*j/17)
        c = [u-root*v for u,v in zip([0.]+c,c+[0.])]
    assert max(abs(x.imag) for x in c)<2e-10
    scaled = [x.real/b for x,b in zip(c+[0.]*(17-len(c)),B)]
    norm = max(map(abs,scaled))
    assert isclose(norm,65536)
    return [x/norm for x in scaled]


def close(x,y,atol=1e-12):
    assert isclose(x,y,abs_tol=atol,rel_tol=1e-11),(x,y)


def reference(m,mode,erase,tick):
    d = bias(m,mode,erase)
    theta = pi*tick/1700
    v = [b*exp(1j*theta*k) for k,b in enumerate(B)]
    ideal = abs(sum(v))**2
    # Orthogonal branches projected onto their separately normalized starts.
    yes = 0.
    for sign in (-1,1):
        split = [(1+sign*x)/2 for x in d]
        mass = fsum(b*x for b,x in zip(B,split))
        yes += abs(sum(z*x for z,x in zip(v,split)))**2/mass
    if mode=="rare" and not erase:
        gap = abs(1-sum(v))**2/65535
        assert gap<=4/65535<62e-6
    else:
        gap = abs(sum(z*x for z,x in zip(v,d)))**2
    close(yes,ideal+gap,2e-14)
    assert 0<=yes<=1+1e-13
    p = sin(theta/2)**2
    positions = [comb(16,k)*p**k*(1-p)**(16-k) for k in range(17)]
    close(fsum(positions),1.)
    close(positions[0],ideal)
    return ideal,gap,yes,d,positions


def check():
    doc = Audit()
    doc.feed(PAGE.read_text(encoding="utf8"))
    assert doc.refs<=set(doc.ids)
    assert doc.links=={"../Recovery/README.md","../README.md"}
    for name,expected in [("theta",(0,1700,1,1600)),("tests",(1,9,1,8))]:
        assert tuple(int(doc.ids[name][k]) for k in ("min","max","step","value"))==expected
    print("PASS standalone HTML, links, form labels, ranges and defaults")
    for m in range(9):
        fit = bias(m,"fit",False)
        close(fsum(b*x for b,x in zip(B,fit)),0.)
        assert max(map(abs,fit))==(1. if m<8 else 0.)
        for j in range(9):
            _,gap,*_ = reference(m,"fit",False,200*j)
            if j<=m:
                assert gap<1e-29
            else:
                assert gap>1e-13
            alt = reference(m,"rare",False,200*j)
            assert (alt[1]<1e-28)==(j==0)
    print("PASS all 81 check pairs, conjugate cancellations, every omitted check, rare tag")
    samples = 0
    for mode,erase in [("fit",False),("rare",False),("fit",True)]:
        for m in range(9) if mode=="fit" and not erase else [8]:
            for tick in range(1701):
                reference(m,mode,erase,tick)
                samples += 1
    print("PASS",samples,"branch projector calculations and 17-position laws")
    gap = reference(7,"fit",False,1600)[1]
    print(f"Eight-check bias at the ninth angle {gap*1e6:.9f} ppm")
    print(f"All-angle rare-tag bound {4e6/65535:.9f} ppm")


def browser(path):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as playwright:
        app = playwright.chromium.launch(executable_path=path,headless=True)
        for width in (320,390,810,1200):
            issues = []
            page = app.new_page(viewport={"width":width,"height":930})
            page.on("pageerror",lambda err:issues.append(str(err)))
            page.on("request",lambda req:None if req.url.startswith("file:") else issues.append(req.url))
            page.goto(PAGE.as_uri())
            get = lambda name:page.locator("#"+name)

            def layout():
                assert page.evaluate("document.documentElement.scrollWidth")<=width
                assert page.locator("#positions > div").count()==17
                assert page.locator("#leaks > div").count()==17
                assert page.locator(".probe").count()==9
                assert page.locator(".checkPoint").count()==9
                assert page.evaluate("""() => ['#dial','#curve'].every(key=>{
                  const svg=document.querySelector(key),box=svg.getBoundingClientRect();
                  return Array.from(svg.querySelectorAll('text')).every(e=>{
                    let r=e.getBoundingClientRect();
                    return r.left>=box.left-1 && r.right<=box.right+1;
                  })
                })""")
            layout()
            assert get("verdict").inner_text()=="8 of 8 pass exactly"
            assert get("gap").inner_text()=="0.498225"
            get("theta").fill("0")
            assert get("ideal").inner_text()=="1" and get("actual").inner_text()=="1"
            get("visit").click()
            assert get("theta").input_value()=="1600"
            get("add").click()
            assert get("tests").input_value()=="9" and get("gap").inner_text()=="0"
            assert get("visit").is_disabled() and get("add").is_disabled()
            get("mode").select_option("rare")
            assert get("verdict").inner_text()=="1 of 9 pass exactly"
            get("tolerant").check()
            assert get("verdict").inner_text()=="9 of 9 pass at 62 ppm"
            get("theta").fill("1700")
            close(float(get("gap").inner_text()),1e6/65535,1e-6)
            get("erase").check()
            assert get("actual").inner_text()==get("ideal").inner_text()=="0"
            get("erase").uncheck()
            page.locator("#leaks > div").nth(0).click()
            assert "P(+) 100%" in get("tagRead").inner_text()
            page.locator("#positions > div").nth(16).click()
            assert "100%" in get("posRead").inner_text()
            for j in range(2):
                page.locator("summary").nth(j).click()
            layout()
            get("reset").click()
            assert not get("tolerant").is_checked() and get("mode").input_value()=="fit"
            for count in range(1,10):
                get("tests").fill(str(count))
                get("theta").fill(str(200*(count-1)))
                assert get("gap").inner_text()=="0"
                layout()
            if width==1200:
                cases=[(m,mode,undo,tick) for m in range(9) for mode in ("fit","rare")
                       for undo in (True,False) for tick in (0,1,107,200,413,806,1200,1547,1600,1699,1700)]
                actual=page.evaluate("args=>args.map(row=>calculate(...row))",cases)
                for args,out in zip(cases,actual):
                    ideal,gap,yes,d,positions=reference(*args)
                    close(ideal,out["ideal"])
                    close(yes,out["actual"])
                    close(gap,out["gap"],1e-18)
                    for x,y in zip(d+positions,out["d"]+out["positions"]):
                        close(x,y)
                print("PASS",len(cases),"JS cases against Python, including every energy and position")
            assert not issues,issues
            print("PASS offline layout and controls at width",width)
            page.close()
        app.close()


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--browser",metavar="CHROMIUM_PATH",help="add Playwright layout and numerical replay")
    options=parser.parse_args()
    check()
    if options.browser:
        browser(options.browser)
