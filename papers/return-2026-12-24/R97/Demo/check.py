"""R97 offline tag illustration. Python standard library, optional Playwright."""

from argparse import ArgumentParser
from cmath import exp
from fractions import Fraction as F
from html.parser import HTMLParser
from math import pi, sqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

PAGE = Path(__file__).resolve().with_name("index.html")
BRANCHES = {
    "real": ((1672, 1648, 1656, 1632), 528, F(3, 2)),
    "complex": ((2172, 2064, 2148, 2040), 1056, F(9, 2)),
}


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = {}, set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        assert "src" not in a and tag not in ("iframe", "link", "object", "embed")
        if "id" in a:
            assert a["id"] not in self.ids
            self.ids[a["id"]] = a
        if "href" in a:
            self.links.add(a["href"])


def audit():
    doc = Audit()
    html = PAGE.read_text(encoding="utf-8")
    doc.feed(html)
    assert doc.links == {"../README.md", "../Label/README.md"}
    assert not any(s in html for s in ("fetch(", "http:", "https:", "url("))
    for key in ["real", "cal"]:
        assert doc.ids[key]["aria-pressed"] == "true"
    assert "checked" in doc.ids["stagger"]
    for key, val in zip(("time", "g", "delta", "offset", "gain"), (1.25, .02, 1, .08, .72)):
        assert float(doc.ids[key]["value"]) == val
    print("PASS local links, unique controls, no external dependencies")


def reference(xi, odd, g, d, t):
    # Spectral decomposition of the 2x2 block. Each changed and unchanged
    # channel amplitude uses its own coupling to the two energy eigenvectors.
    gap = sqrt(d*d+4*g*g*xi)
    lo, hi = (d-gap)/2, (d+gap)/2
    ph0, ph1 = exp(-1j*t*lo), exp(-1j*t*hi)
    amplitude = g*(ph1-ph0)/gap
    changed = abs(amplitude*sqrt(odd))**2
    other = abs(amplitude*sqrt(xi-odd))**2
    blank = abs((hi*ph0-lo*ph1)/gap)**2
    assert abs(blank+changed+other-1) < 1e-13
    return changed+other, changed


def cases():
    for name, (xs, odd, target) in BRANCHES.items():
        for g in (0, .001, .02, .04):
            for d in (.8, 1, 2.4):
                for t in (0, .039, 1.25, 7.999, 2*pi/sqrt(d*d+4*g*g*xs[0])):
                    for shift in (False, True):
                        times = [t+u*shift for u in (0., .38, .94, 1.66)]
                        yield name, xs, odd, target, g, d, times


def arithmetic():
    for name, (xs, odd, target) in BRANCHES.items():
        q = [F(odd, x) for x in xs]
        assert (1/q[0]-1/q[1])/(1/q[0]-1/q[2]) == target
        for offset in (F(0), F(2, 25), F(1, 5)):
            for gain in (F(1, 100), F(18, 25), F(4, 5)):
                G, A, B, AB = [offset+gain*v for v in q]
                assert (G-A)*(B-AB)/((G-B)*(A-AB)) == target**2
        print(f"{name}: calibrated {target}, blind {target**2}, 9 exact affine controls")
    count = 0
    for _, xs, odd, _, g, d, times in cases():
        for x, t in zip(xs, times):
            p, j = reference(x, odd, g, d, t)
            assert p >= j >= 0
            if p > 1.e-25:
                assert abs(j/p-odd/x) < 1e-13
            count += 1
    print(f"PASS {count} spectral probability checks, with zeros and different times")


def layout(page, width):
    issues = page.evaluate("""() => {
      const nodes=[...document.querySelectorAll("section,figure,button,svg,.metric,.record,.head,span,details,input,.score")];
      return nodes.filter(n=>{
        const r=n.getBoundingClientRect();
        return r.left<-.5||r.right>innerWidth+.5||n.scrollWidth>n.clientWidth+1;
      }).map(n=>[n.id,n.className,n.innerText,n.clientWidth,n.scrollWidth]);
    }""")
    assert not issues, (width, issues)
    assert page.evaluate("document.documentElement.scrollWidth") <= width


def sweep(page):
    data = list(cases())
    args = [[name, g, d, times] for name, _, _, _, g, d, times in data]
    output = page.evaluate("""args=>args.map(([name,g,d,ts])=>{
      const m=models[name], rows=m.xi.map((x,i)=>sample(x,m.O,g,d,ts[i],.08,.72));
      return [rows,compare(rows,false),compare(rows,true)];
    })""", args)
    checked = 0
    for row, (name, xs, odd, target, g, d, times) in zip(output, data):
        observed, calibrated, blind = row
        for result, x, t in zip(observed, xs, times):
            p, j = reference(x, odd, g, d, t)
            assert abs(p-result["p"]) < 1e-12 and abs(j-result["joint"]) < 1e-12
            if p < 1.e-25:
                assert result["q"] is None and result["y"] is None
            else:
                assert abs(result["q"]-odd/x) < 1.e-13
                assert abs(result["y"]-.08-.72*odd/x) < 1.e-13
            checked += 1
        for expected, result, count in [(target, calibrated, 3), (target**2, blind, 4)]:
            if any(v["q"] is None for v in observed[:count]):
                assert result is None
            else:
                assert abs(result-float(expected)) < 1.e-10, (name, expected, result)
    print(f"PASS JavaScript and spectral reference agree on {checked} rows, both comparisons")


def set_value(page, key, val):
    page.locator("#"+key).evaluate(
        "(n,x)=>{n.value=x;n.dispatchEvent(new Event('input',{bubbles:true}))}", val)


def browser(path, capture):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        app = p.chromium.launch(executable_path=path, headless=True)
        for width in (320, 390, 620, 810, 1200):
            page = app.new_page(viewport={"width": width, "height": 945}, offline=True)
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("request", lambda r: None if r.url.startswith("file:") else errors.append(r.url))
            page.goto(PAGE.as_uri())
            layout(page, width)
            score = page.locator("#score")
            assert score.inner_text() == "1.5"
            assert page.locator("#share").inner_text() == "31.58%"
            assert page.locator("#raw").inner_text() == "63.14%"
            assert page.locator("#rows .record").count() == 4
            assert page.evaluate("read().rows[3].t") == 2.91
            if width == 1200 and capture:
                page.screenshot(path=str(capture), full_page=True)
            page.click("#stagger")
            assert page.evaluate("read().rows.every(r=>r.t===1.25)")
            page.click("#blind")
            assert score.inner_text() == "2.25"
            set_value(page, "offset", .19)
            set_value(page, "gain", .05)
            assert score.inner_text() == "2.25"
            page.click("#complex")
            assert score.inner_text() == "20.25"
            set_value(page, "delta", 2.25)
            set_value(page, "g", .039)
            set_value(page, "time", 7.999)
            assert score.inner_text() == "20.25"
            page.click("#node")
            assert score.inner_text() == "Undefined" and page.locator("#share").inner_text() == "—"
            layout(page, width)
            page.click("#plot", position={"x": 110, "y": 80})
            assert score.inner_text() == "20.25"
            set_value(page, "gain", 0)
            assert "Zero gain" in page.locator("#calc").inner_text()
            page.click("#cal")
            assert score.inner_text() == "4.5"
            set_value(page, "g", 0)
            assert score.inner_text() == "Undefined"
            page.click("summary")
            layout(page, width)
            page.click("#reset")
            assert score.inner_text() == "1.5" and page.locator("#stagger").is_checked()
            if width == 1200:
                sweep(page)
            assert not errors, errors
            page.close()
            print("PASS offline layout, label and gain controls, zeros, plot and reset at width", width)
        app.close()


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--browser", metavar="PATH", help="Chromium executable for Playwright")
    parser.add_argument("--capture", type=Path, help="optional local PNG, desktop layout")
    args = parser.parse_args()
    audit()
    arithmetic()
    if args.browser:
        browser(args.browser, args.capture)
