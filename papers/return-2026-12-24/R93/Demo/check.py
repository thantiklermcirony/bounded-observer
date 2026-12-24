"""R93 offline photon model. Run normally or add --browser PATH for Playwright."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
from html.parser import HTMLParser
from math import fsum, isclose
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

PAGE = Path(__file__).resolve().with_name("index.html")


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.links, self.labels = {}, set(), set(), set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        assert "src" not in a and tag not in ("link", "iframe", "object")
        if "id" in a:
            assert a["id"] not in self.ids
            self.ids[a["id"]] = a
        for k in ("for", "aria-labelledby"):
            self.refs.update(a.get(k, "").split())
        if tag == "label":
            self.labels.add(a["for"])
        if "href" in a:
            self.links.add(a["href"])


def audit_page():
    audit = Audit()
    audit.feed(PAGE.read_text(encoding="utf8"))
    assert audit.refs <= set(audit.ids)
    assert audit.labels == {"mass", "z", "blend", "share"}
    assert audit.links == {"../README.md"}
    limits = {"mass": (1, 60, 1, 1), "z": (0, 2, .05, .30), "share": (1, 99, 1, 95)}
    for name, expected in limits.items():
        assert tuple(float(audit.ids[name][k]) for k in ("min", "max", "step", "value")) == expected
    assert "checked" not in audit.ids["blend"]
    assert audit.ids["real"]["aria-pressed"] == "true"
    assert audit.ids["complex"]["aria-pressed"] == "false"
    print("PASS offline HTML, labels, link, two branches, all controls and defaults")


def endpoint(d, m):
    M = m+d
    return (M*M-m*m)/(2*M)


# Direct rest-frame integration in E by composite Gauss-Legendre.
# JavaScript instead uses uniform Simpson steps in E/u.
GL8 = (
    (.1834346424956498, .3626837833783620),
    (.5255324099163290, .3137066458778873),
    (.7966664774136267, .2223810344533745),
    (.9602898564975363, .1012285362903763),
)


def quad(f, u, n=32):
    h = u/(2*n)
    return h*fsum(w*f(h*(2*j+1+sign*x)) for j in range(n)
                   for x, w in GL8 for sign in [-1, 1])


@lru_cache(None)
def rest(d, m):
    u = endpoint(d, m)

    def raw(e):
        if not 0 < e < u:
            return 0.
        # upper partner energy minus the kinematic line gives the phase-space width
        width = (u-e)*2*e/(m+d-2*e)
        return width**3

    norm = quad(raw, u)
    mean = quad(lambda e: e*raw(e), u)/norm
    assert isclose(norm, quad(raw, u, 64), rel_tol=3e-13)
    assert u/2 < mean < d/2
    return u, d/2, mean, lambda e: raw(e)/norm


def predictions(a, tick, z):
    m, scale = a*tick/3, 1+z
    res = []
    for d in (a, 1.):
        u, peak, mean, density = rest(d, m)
        res.extend([u/scale, peak/scale, mean/scale, scale*density(peak)])
        res.extend(scale*density(i*u/10) for i in range(11))
    return res + [res[2]/res[17], res[0]*scale, a/(res[15]*scale)]


def arithmetic():
    count = 0
    for a in (Q(3, 2), Q(9, 2)):
        for tick in range(1, 61):
            m = a*tick/3
            ua, ub = (endpoint(d, m) for d in (a, 1))
            assert ua < a/ub and ua/ub < a
            if a == Q(3, 2):
                assert a/ub <= Q(9, 4)
                assert (a/ub == Q(9, 4)) == (tick == 1)
            else:
                assert ua >= Q(45, 16)
                assert (ua == Q(45, 16)) == (tick == 1)
            for d in (a, Q(1)):
                M, u = m+d, endpoint(d, m)
                assert d/2 < u < m+d/2
                # Two roots and leading coefficient fix the derivative numerator.
                for x in (d/2, m+d/2):
                    assert u-2*x+2*x*x/M == 0
                for j in range(41):
                    scale = 1+Q(j, 20)
                    v = u/scale
                    assert (d/2)/scale < v
                    assert (M/scale)**2-2*(M/scale)*v == (m/scale)**2
                    count += 1
    assert Q(45, 16)-Q(9, 4) == Q(9, 16)
    print("PASS", count, "exact peak and endpoint cases, recoil and disjoint mean bounds")
    for a in (1.5, 4.5):
        for tick in range(1, 61):
            data = predictions(a, tick, .3)
            assert data[-2] < data[-3] < data[-1]
            if tick == 1:
                print(f"m/a=1/3, z=.30, peak A/B {a:.3f}, end A/B {data[0]/data[15]:.6f}, "
                      f"mean A/B {data[-3]:.6f}, bounds [{data[-2]:.6f}, {data[-1]:.6f}]")
            for d in (a, 1.):
                u, peak, mean, mass = rest(d, a*tick/3)
                for scale in (1., 1.3, 3.):
                    assert isclose(quad(lambda e: scale*mass(e*scale), u/scale), 1., rel_tol=3e-13)
                    assert isclose(quad(lambda e: e*scale*mass(e*scale), u/scale), mean/scale, rel_tol=3e-13)
    print("PASS 720 independent quadratures of observed normalization and mean")
    u, p, _, A = rest(1.5, .5)
    _, _, _, B = rest(1., .5)
    density = [.95*A(i*u/16000)+.05*B(i*u/16000) for i in range(16001)]
    peaks = [i for i in range(1, 16000) if density[i-1] < density[i] > density[i+1]]
    assert len(peaks) == 1 and isclose(peaks[0]*u/16000, p, abs_tol=.0001)
    print("PASS 95% A mixture at initial real-branch mass shows one maximum on a 16001-point grid")


def layout(page, width):
    result = page.evaluate("""() => {
       const r=document.getElementById('plot').getBoundingClientRect();
       const texts=[...document.querySelectorAll('#plot text')].map(t=>t.getBoundingClientRect());
       return [document.documentElement.scrollWidth, texts.length, texts.every(t=>
         t.left>=r.left-.5 && t.right<=r.right+.5 && t.top>=r.top-.5 && t.bottom<=r.bottom+.5),
         [...document.querySelectorAll('button,input,table,section,figure,summary,label')].every(t=>
           t.getBoundingClientRect().right<=innerWidth+.5 && t.getBoundingClientRect().left>=-.5)];
    }""")
    assert result[0] <= width and result[1] >= 11 and all(result[2:]), result


def check_values(page, a, tick, z):
    data = predictions(a, tick, z)
    expected = [data[i] for i in (1, 0, 2, 16, 15, 17)] + [a, data[0]/data[15], data[-3], data[-3]]
    names = ["ap", "au", "am", "bp", "bu", "bm", "rp", "ru", "rm", "ratio"]
    actual = page.evaluate("ids=>ids.map(id=>Number(document.getElementById(id).textContent))", names)
    for x, y in zip(actual, expected):
        assert abs(x-y) <= .00050001, (x, y)
    mark = page.evaluate("parseFloat(document.getElementById('pin').style.left)")
    assert abs(mark-(data[-3]-.5)*100/5.5) < .0001
    assert page.locator("#complex").get_attribute("aria-pressed") == str(a == 4.5).lower()


def compare(page):
    args = [[a, t, z] for a in (1.5, 4.5) for t in range(1, 61) for z in (0, .3, 1.75, 2)]
    rows = page.evaluate("""args=>args.map(([a,t,z])=>{
        const {A,B,ratio,lower,upper}=model(a,t,z);
        const vals=s=>[s.u,s.peak,s.mean,s.density(s.peak),
           ...Array.from({length:11},(_,i)=>s.density(s.u*i/10))];
        return [...vals(A),...vals(B),ratio,lower,upper];
    })""", args)
    assert len(rows) == len(args)
    worst = 0.
    for row, params in zip(rows, args):
        ref = predictions(*params)
        assert len(row) == len(ref)
        worst = max(worst, max(abs(x-y) for x, y in zip(row, ref)))
    assert worst < 2e-9, worst
    print("PASS", len(args), "JavaScript models vs independent energies, bounds and densities, error < 2e-9")


def browser(path):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        app = p.chromium.launch(executable_path=path, headless=True)
        for width in (320, 390, 620, 810, 1200):
            page = app.new_page(viewport={"width": width, "height": 930})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("request", lambda r: None if r.url.startswith("file:") else errors.append(r.url))
            page.goto(PAGE.as_uri())
            layout(page, width)
            check_values(page, 1.5, 1, .3)
            assert page.locator("#share").is_hidden()
            page.check("#blend")
            assert page.locator("#combinedLine").is_visible()
            before = page.locator("#combinedLine").get_attribute("d")
            page.locator("#share").press("Home")
            assert before != page.locator("#combinedLine").get_attribute("d")
            assert page.locator("#shareOut").text_content() == "1%"
            page.click("#complex")
            page.locator("#z").press("End")
            check_values(page, 4.5, 1, 2)
            layout(page, width)
            page.locator("#mass").press("End")
            page.locator("#z").press("Home")
            check_values(page, 4.5, 60, 0)
            page.click("#real")
            check_values(page, 1.5, 60, 0)
            page.click("summary")
            layout(page, width)
            page.click("#reset")
            check_values(page, 1.5, 1, .3)
            assert page.locator("#combinedLine").count() == 0
            assert page.locator("#share").is_hidden()
            if width == 1200:
                compare(page)
            assert not errors, errors
            page.close()
            print("PASS offline layout, controls, blend, table, marker, derivation and reset at width", width)
        app.close()


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--browser", metavar="PATH", help="optional Chromium executable for Playwright")
    options = parser.parse_args()
    audit_page()
    arithmetic()
    if options.browser:
        browser(options.browser)
