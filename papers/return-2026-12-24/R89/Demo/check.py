"""Check R89's clock independently. Optional offline Playwright replay."""
from argparse import ArgumentParser
from html.parser import HTMLParser
from math import comb, fsum, isclose, pi, sin
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")
PAGE = Path(__file__).resolve().with_name("index.html")


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
        self.refs = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        assert "src" not in attrs and tag != "link"
        if "id" in attrs:
            key = attrs["id"]
            assert key not in self.ids, key
            self.ids[key] = attrs
        for key in ("for", "aria-describedby"):
            self.refs.extend(attrs.get(key, "").split())


def near(x, y):
    assert isclose(x, y, rel_tol=2e-11, abs_tol=1e-290), (x, y)


def reference(h, tick, a):
    # Independent probability update, one layer at a time, then weight every j.
    p = sin(pi * min(tick, 200-tick) / 200)**2
    raw = [1.]
    for _ in range(h):
        raw = [(1-p)*x+p*y for x, y in zip(raw+[0.], [0.]+raw)]
    joint = [x*(a**j/max(1., a**h))**2 for j, x in enumerate(raw)]
    success = fsum(joint)
    kept = [x/success for x in joint]
    q = fsum(j*x for j, x in enumerate(kept))/h
    return raw, kept, success, q


def check():
    audit = Audit()
    audit.feed(PAGE.read_text(encoding="utf-8"))
    assert set(audit.refs) <= set(audit.ids)
    for name, expected in [("h", (1,32,1,16)), ("t", (0,2,.01,.5)), ("a", (.25,4,.05,2))]:
        assert tuple(float(audit.ids[name][key]) for key in ("min","max","step","value")) == expected
    print("PASS local HTML, labels, references, control ranges and defaults")
    count = 0
    for h in range(1,33):
        for tick in range(101):
            p = sin(pi*tick/200)**2
            for a in (.25,.55,1.,1.95,2.,4.):
                raw, kept, success, q = reference(h, tick, a)
                near(fsum(raw), 1.)
                near(fsum(kept), 1.)
                d = 1-p+a*a*p
                near(success, (d/max(1., a*a))**h)
                near(q, a*a*p/d)
                z, b = 2*p-1, (a*a-1)/(a*a+1)
                assert abs((z+b)/(1+z*b)-(2*q-1)) < 1e-13
                for j, (x, y) in enumerate(zip(raw, kept)):
                    near(x, comb(h,j)*p**j*(1-p)**(h-j))
                    near(y, comb(h,j)*(a*a*p/d)**j*((1-p)/d)**(h-j))
                count += 1
    print("PASS", count, "independent layer recursions, success costs, conditional bars and bounded addition")


def browser(path):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as play:
        app = play.chromium.launch(headless=True, executable_path=path)
        for width in (320,390,800,1220):
            page = app.new_page(viewport={"width": width,"height": 920})
            issues = []
            page.on("pageerror", lambda err: issues.append(str(err)))
            page.on("request", lambda req: None if req.url.startswith("file:") else issues.append(req.url))
            page.goto(PAGE.as_uri())
            get = lambda name: page.locator("#"+name)
            assert get("mean").inner_text() == "8.000"
            assert get("given").inner_text() == "12.800"
            assert get("pass").inner_text() == "0.05421%"
            before = get("bars").inner_html()
            get("swap").click()
            assert get("t").input_value() == "1.5" and "return" in get("branch").inner_text()
            assert before == get("bars").inner_html()
            get("enabled").uncheck()
            assert get("a").is_disabled() and get("pass").inner_text() == "100%"
            assert get("mean").inner_text() == get("given").inner_text()
            get("enabled").check()
            page.locator("details:last-of-type summary").click()
            for h, tick, a in [(1,0,4), (32,200,4), (32,100,.25), (32,99,.25), (7,141,.8), (17,2,1)]:
                for key, value in (("h",h),("a",a),("t",tick/100)):
                    get(key).fill(str(value))
                assert get("swap").is_disabled() == (tick==100)
                assert len(page.locator("#table tr").all()) == h+1
                assert len(page.locator(".pair").all()) == h+1
                assert page.evaluate("document.documentElement.scrollWidth") <= width, (width,h,tick,a)
                raw, kept, success, q = reference(h,tick,a)
                assert abs(float(get("given").inner_text())-q*h) < .00051
                if tick != 100:
                    before = get("table").inner_html()
                    get("swap").click()
                    assert before == get("table").inner_html()
            get("reset").click()
            assert get("time").inner_text() == "0.50" and get("layers").inner_text() == "16"
            assert get("gain").inner_text() == "2.00" and get("pass").inner_text() == "0.05421%"
            if width==1220:
                cases = [(h,t,a) for h in range(1,33) for t in (0,1,21,50,75,100,108,199,200)
                         for a in (.25,.55,1,2,4)]
                actual = page.evaluate("rows => rows.map(([h,t,a])=>experiment(h,t/100,a))", cases)
                assert len(actual) == len(cases)
                for (h,t,a), row in zip(cases,actual):
                    raw, kept, success, q = reference(h,t,a)
                    near(row["q"],q)
                    near(row["success"],success)
                    assert len(row["raw"]) == len(row["kept"]) == h+1
                    for x,y in zip(row["raw"]+row["kept"],raw+kept):
                        assert isclose(x,y,rel_tol=1e-9,abs_tol=1e-290), (h,t,a,x,y)
                    assert abs(row["after"]-(row["z"]+row["b"])/(1+row["z"]*row["b"])) < 1e-13
                print("PASS",len(cases),"JavaScript distributions against independent Python weights")
            assert not issues, issues
            page.close()
            print("PASS offline layout, all controls, endpoint and mirror checks at width",width)
        app.close()


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--browser",metavar="CHROMIUM_PATH",help="add Playwright checks")
    args=parser.parse_args()
    check()
    if args.browser:
        browser(args.browser)
