"""R92 clock demo. Run normally or add --browser PATH for Playwright + Edge."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from html.parser import HTMLParser
from math import isclose,pi,sqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")
PAGE=Path(__file__).resolve().with_name("index.html")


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


def reference(j,tick):
    distance=Q(j,20)
    a=distance*tick/1000
    times=[distance/v for v in (1,Q(2,3))]
    return dict(phase=float(a),first=float(times[0]),second=float(times[1]),
                gap=float(times[1]-times[0]),fast=float(a/distance),
                slow=float(a*Q(2,3)/distance),longer=2*pi<=distance+times[1],
                reached=sum(t<=a for t in times))


def scores(u,t,w):
    # c2=u/600, s=t/20, f=w/10. Both sides multiplied by 3,600,000.
    return 10*(600-u)**2,w*(u-10*(20-t))**2


def check():
    audit=Audit()
    audit.feed(PAGE.read_text(encoding="utf8"))
    assert audit.refs<=set(audit.ids)
    assert audit.links=={"../README.md","../Ward/README.md","../Sound/README.md"}
    limits={"distance":(.15,3.1,.05,1.2),"phase":(0,1650,1,1200),
            "speed":(60,600,1,400),"drift":(-2,1,.05,0),"weight":(.1,2,.1,1)}
    for name,expected in limits.items():
        assert tuple(float(audit.ids[name][k]) for k in ("min","max","step","value"))==expected
    print("PASS local HTML, labels, links, five controls and defaults")
    # Squared speeds are the roots of a monic quadratic. Its inverse
    # clock component uses the rod cofactor u-l.
    g,r,d,l=Q(1,2),Q(1,2),Q(1,3),Q(8,9)
    fast,slow=Q(1),Q(2,3)
    assert 1/(r+g)==1
    assert fast**2+slow**2==g+l+(g-d)**2/r
    assert (fast*slow)**2==g*l
    weights=((fast**2-l)/(fast**2-slow**2),(l-slow**2)/(fast**2-slow**2))
    assert weights==(Q(1,5),Q(4,5))
    assert sum(weights)==1 and weights[0]*slow**2+weights[1]*fast**2==l
    print("PASS exact characteristic roots, two clock residues 1/5 and 4/5, unit kinetic weight")
    count=0
    for j in range(3,63):
        chi=Q(j,20)
        assert 0<chi<pi
        assert chi/slow-chi/fast==chi/2
        assert reference(j,1000)["slow"]==float(Q(2,3))
        assert reference(j,1500)["slow"]==1
        assert reference(j,1500)["longer"]==(j>=51)
        # Accumulate the paths independently in units of 1/60000 radians.
        lengths=[0,0]
        events=[]
        for tick in range(1651):
            assert sum(x>=3000*j for x in lengths)==int(tick>=1000)+int(tick>=1500)
            if 3000*j in lengths:
                events.append(tick)
            lengths[0]+=3*j
            lengths[1]+=2*j
            count+=1
        assert events==[1000,1500]
    print("PASS",count,"arrival states, direct phase gap and possible long-route crossover")
    count=0
    for w in range(1,21):
        for t in range(-40,21):
            root=sqrt(w/10)
            d=(20-t)/60
            # Solve the two linear inequalities obtained after square root.
            high=(1+root*d)/(1+root)
            low=(root*d-1)/(root-1) if root>1 else 0.
            for u in range(60,601):
                left,right=scores(u,t,w)
                assert (left>=right)==(low-1e-12<=u/600<=high+1e-12)
                if w==10 and t==0:
                    assert (left>=right)==(u<=400)
                if u==600:
                    assert (left>=right)==(t==-40)
                count+=1
    print("PASS",count,"speed/drift/weight combinations against the solved interval")


def browser(path):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as play:
        app=play.chromium.launch(headless=True,executable_path=path)
        for width in (320,390,810,1200):
            page=app.new_page(viewport={"width":width,"height":930})
            issues=[]
            page.on("pageerror",lambda err:issues.append(str(err)))
            page.on("request",lambda req:None if req.url.startswith("file:") else issues.append(req.url))
            page.goto(PAGE.as_uri())
            get=lambda name:page.locator("#"+name)

            def layout():
                assert page.evaluate("document.documentElement.scrollWidth")<=width
                assert page.evaluate("""() => Array.from(document.querySelectorAll('svg')).every(svg=>{
                    const box=svg.getBoundingClientRect();
                    return Array.from(svg.querySelectorAll('text')).every(el=>{
                      const r=el.getBoundingClientRect();
                      return r.left>=box.left-1 && r.right<=box.right+1;
                    })
                })""")
                assert page.evaluate("""() => Array.from(document.querySelectorAll('.bar > i')).every(el=>
                    el.getBoundingClientRect().width<=el.parentElement.getBoundingClientRect().width+1)""")
            layout()
            assert get("first").inner_text()=="1.200" and get("second").inner_text()=="1.800"
            assert get("clock").inner_text()=="1.440" and get("gap").inner_text()=="0.600"
            assert get("c2").inner_text()=="2/3"
            get("play").click()
            page.wait_for_function("Number(document.getElementById('phase').value)<1000")
            get("play").click()
            assert "Play" in get("play").inner_text()
            get("start").click()
            assert get("clock").inner_text()=="0.000"
            get("toFirst").click()
            assert "66.7%" in get("lane").text_content()
            assert get("clock").inner_text()==get("first").inner_text()
            get("toSecond").click()
            assert get("clock").inner_text()==get("second").inner_text()
            get("distance").fill("3.1")
            assert get("second").inner_text()=="4.650" and get("long").is_visible()
            get("phase").fill("1650")
            assert "Both arrivals" in get("status").inner_text()
            layout()
            get("distance").fill("0.15")
            assert get("long").is_hidden() and get("gap").inner_text()=="0.075"
            get("equal").click()
            assert "Excluded" in get("outcome").inner_text()
            get("free").click()
            assert get("left").inner_text()==get("right").inner_text()=="0"
            get("locked").click()
            assert "Exactly" in get("outcome").inner_text()
            get("speed").fill("401")
            assert "Excluded" in get("outcome").inner_text()
            get("drift").fill("-0.25")
            get("weight").fill("0.1")
            assert "Passes" in get("outcome").inner_text()
            for i in (0,1):
                page.locator("summary").nth(i).click()
            layout()
            get("reset").click()
            assert get("phase").input_value()=="1200" and get("locked").get_attribute("aria-pressed")=="true"
            if width==1200:
                cases=[(j,t) for j in range(3,63) for t in (0,1,999,1000,1001,1200,1499,1500,1501,1650)]
                rows=page.evaluate("rows=>rows.map(([j,t])=>arrivals(j/20,t))",cases)
                for args,row in zip(cases,rows,strict=True):
                    for key,value in reference(*args).items():
                        assert isclose(row[key],value,abs_tol=2e-12)
                vals=[(u,t,w) for u in (60,200,399,400,401,599,600)
                      for t in range(-40,21) for w in (1,2,10,15,20)]
                bounds=page.evaluate("vals=>vals.map(([u,t,w])=>bound(u/600,t/20,w/10))",vals)
                for args,row in zip(vals,bounds,strict=True):
                    left,right=scores(*args)
                    assert row["allowed"]==(left>=right) and row["equal"]==(left==right)
                    assert isclose(row["left"],left/3600000,abs_tol=2e-12)
                    assert isclose(row["right"],right/3600000,abs_tol=2e-12)
                print("PASS",len(cases),"JavaScript arrivals and",len(vals),"bounds against exact arithmetic")
            assert not issues,issues
            page.close()
            print("PASS offline layout, play/pause, arrival markers, warnings and speed test at width",width)
        app.close()


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--browser",metavar="CHROMIUM_PATH",help="add Playwright checks")
    options=parser.parse_args()
    check()
    if options.browser:
        browser(options.browser)
