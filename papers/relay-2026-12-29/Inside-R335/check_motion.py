"""Offline checks for index.html. Requires Playwright and Chromium."""
import cmath
import math
import os
from pathlib import Path
from playwright.sync_api import sync_playwright


def close(a,b,tol=2e-9):
    assert max(abs(x-y) for x,y in zip(a,b)) < tol, (a,b)


def read(p):
    return p.evaluate("({sizes,ticks,gains,z,f,P,gap,r,target,swept,angle})")


def numerical(p,v,limit):
    p.evaluate("([v,n])=>{initialize(v);advance(n)}",[v,limit])
    data = read(p)
    gains = [(v[i]+v[(i+1)%3])/(2*sum(v)) for i in range(3)]
    z = [cmath.exp(2j*math.pi*i/3) for i in range(3)]
    for _ in range(data["ticks"]):
        h = sum(a*b for a,b in zip(gains,z))/2
        moved = [(w-h)/(1-h.conjugate()*w) for w in z]
        z = [w/abs(w) for w in moved]
    fs = [x*y for x,y in zip(gains,z)]
    r = [(fs[i-1]-fs[i])/3 for i in range(3)]
    close([complex(*w) for w in data["z"]],z)
    close(gains,data["gains"])
    close([complex(*w) for w in data["r"]],r)
    close([complex(*data["P"]),data["gap"]],[sum(fs),abs(sum(fs))])
    close([r[i]-r[i-1] for i in range(3)],[fs[i-1]-sum(fs)/3 for i in range(3)])
    # Independently check the swept sectors using angles of the record triangle.
    observed = [abs(cmath.phase((r[i-1]-r[i])/(r[(i+1)%3]-r[i])))/math.pi
                for i in range(3)]
    # Independent half-angle check of the target.
    a = [1/x for x in v]
    den = math.sqrt(sum(a[i]*a[i-1] for i in range(3)))
    target = [2*math.atan(x/den)/math.pi for x in a]
    close(observed,data["swept"]["shares"])
    close(target,data["target"])
    assert abs(sum(data["swept"]["shares"])-1) < 1e-12
    for css,values in [(".actual",observed),(".target",target)]:
        close([float(x.rstrip("%"))/100 for x in p.locator(css).all_text_contents()],
              values,5.1e-7)
    for start,width,key in data["swept"]["spans"]:
        d = cmath.exp(1j*math.radians(start+width/2))
        order = sorted(range(3),key=lambda i:(d*r[i]).real)
        assert order[1] == key
    if limit == 100000:
        assert data["gap"] < 1e-10 and data["ticks"] < limit
        close(observed,target,2e-7)
        print("sizes",tuple(v),"ticks",data["ticks"],
              "sweep",*(f"{x:.7f}" for x in observed))
    if v in ([1,512,512],[1536,1536,1]) and limit == 100:
        assert data["ticks"] == 100 and data["gap"] > .004
        assert max(abs(a-b) for a,b in zip(observed,target)) > .05


def layout(p):
    errors = p.evaluate("""() => {
      const bad=[];
      if(document.documentElement.scrollWidth>innerWidth)bad.push('page width');
      document.querySelectorAll('button,section,article,details,.data,header,nav,.rotate,.ports,.legend').forEach(n=>{
        if(n.scrollWidth>n.clientWidth+1)bad.push(n.id||n.className||n.tagName);
      });
      document.querySelectorAll('.chart').forEach(n=>{
        const b=n.getBBox(),v=n.viewBox.baseVal;
        if(b.x<-.01||b.y<-.01||b.x+b.width>v.width+.01||b.y+b.height>v.height+.01)
          bad.push('svg '+n.id);
      });
      return bad;
    }""")
    assert not errors,errors


def check():
    with sync_playwright() as pw:
        cfg = {"headless": True}
        if os.getenv("BROWSER_PATH"):
            cfg["executable_path"] = os.environ["BROWSER_PATH"]
        browser = pw.chromium.launch(**cfg)
        p = browser.new_page(offline=True)
        issues = []
        p.on("pageerror", lambda e: issues.append(str(e)))
        p.on("request", lambda r: issues.append(r.url)
             if not r.url.startswith("file:") else None)
        p.goto(Path(__file__).resolve().with_name("index.html").as_uri())
        presets = [[1,1,1],[1,3,7],[1,1,512],[1,512,512],[1,1,1536],[1536,1536,1]]
        examples = presets+[[512,1,512],[33,19,99],[7,421,8],[1600,9,3],[511,512,1]]
        for v in examples:
            for n in [0,1,10,100,100000]:
                numerical(p,v,n)
        print("55 states passed. Complex dynamics, gap, records, side identity, sweep,")
        print("projected ranks, independent half-angle targets and displayed percentages.")
        for width in (320,375,540,768,810,960,1200):
            p.set_viewport_size({"width":width,"height":900})
            for i,v in enumerate(presets):
                p.locator("[data-sizes]").nth(i).click()
                assert p.locator("[aria-pressed=true]").count() == 1
                assert read(p)["ticks"] == 0 and read(p)["sizes"] == v
                layout(p)
                if i:
                    p.locator("#step").click()
                    assert read(p)["ticks"] == 1
                    p.locator("#fast").click()
                    assert read(p)["ticks"] == 101 or read(p)["gap"] < 1e-10
                    layout(p)
                else:
                    assert p.locator("#run").is_disabled()
            p.locator("#reset").click()
            assert read(p)["ticks"] == 0
            p.locator("#a").fill("1600")
            p.locator("#a").press("Enter")
            assert read(p)["sizes"] == [1600,1536,1]
            p.locator("#angle").press("Home")
            p.locator("#angle").press("ArrowRight")
            assert read(p)["angle"] == .1
            p.locator("details:not(.deadline) summary").click()
            layout(p)
            p.locator("details:not(.deadline) summary").click()
            p.locator("#deadline summary").click()
            for j in (4,5,11,12):
                p.locator('[data-tick="'+str(j)+'"]').click()
                d = read(p)
                assert d["ticks"] == j and d["sizes"] == [1536,1536,1]
                z = d["swept"]["shares"][2]
                assert (str(j)+".") in p.locator("#verdict").text_content()
                p.locator("#loneLarge").click()
                d = read(p)
                assert d["ticks"] == j and d["sizes"] == [1,1,1536]
                v = d["swept"]["shares"][2]
                assert (z-v<=2/3) == (j==4)
                assert (v-z*max(0,4*z-3)**2/3 >= 0) == (j<=11)
                assert (2*z-1-(1-2*v)/2-math.sqrt(3*v*(1-v)) > 0) == (j==12)
                if width == 320:
                    print("deadline",j,"z",f"{z:.10f}","v",f"{v:.10f}")
                layout(p)
                p.locator("#loneSmall").click()
                assert read(p)["ticks"]==j and read(p)["sizes"] == [1536,1536,1]
            p.locator("#deadline summary").click()
            print(width,"px passed. Controls, extents, widths, notes and deadline comparisons.")
        p.locator("[data-sizes]").nth(1).click()
        p.locator("#run").click()
        p.wait_for_function("ticks>=2",timeout=5000)
        p.locator("#run").click()
        assert p.evaluate("!running && ticks>=2")
        p.locator("#spin").click()
        p.wait_for_function("angle>21",timeout=5000)
        p.locator("#spin").click()
        assert p.evaluate("!spinning")
        p.evaluate("initialize([1,1,1]);angle=90;drawRecords()")
        assert p.locator("#middle").text_content()=="Projection tie"
        assert not issues,issues
        print("Run, pause, rotate, pause turn and tie detection passed offline.")
        browser.close()


if __name__ == "__main__":
    check()
