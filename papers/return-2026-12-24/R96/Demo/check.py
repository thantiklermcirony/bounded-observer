"""R96 paired clocks. Standard Python checks and optional offline Playwright replay."""
from argparse import ArgumentParser
from html.parser import HTMLParser
from math import acosh, cos, exp, fsum, log, pi, sin, sqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

PAGE = Path(__file__).with_name("index.html").resolve()
TABLES = [(25, [(6, 8), (7, 8), (7, 9)], [(7, 7), (6, 9), (8, 8)]),
          (100, [(7, 40), (23, 44), (24, 27)], [(7, 44), (23, 24), (27, 40)])]


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = {}, set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        assert "src" not in a and tag not in ("link", "iframe", "object")
        if "id" in a:
            assert a["id"] not in self.ids
            self.ids[a["id"]] = a
        if "href" in a:
            self.links.add(a["href"])


def audit():
    page = Audit()
    page.feed(PAGE.read_text(encoding="utf8"))
    assert page.links == {"../README.md", "../Opposite/README.md"}
    for key in ["modern", "A", "large"]:
        assert page.ids[key]["aria-pressed"] == "true"
    print("PASS local links, no external dependencies, HTML and initial controls")


def moments(x, y):
    # Floating-point consistency check against the analytic formula in Opposite.
    m, u, z = .25, 15/32, 1-x-y
    t = x+y-u
    assert 0 < t < 2*x*y and z > m
    def f(x):
        return x*log(2*x)
    def mix(x, y):
        return f(x)+f(y)-(x+y)*log(m)
    g = 2*z*z-m*m
    recoil = (g*g-m**4/2)*acosh(g/m**2)/sqrt(g*g-m**4)
    common = .5-2*(z*z-m*m/2)*acosh(z/m)/sqrt(z*z-m*m)-2*(f(x)+f(y))
    P = common+m*m/2+2*(f(t)+mix(u-y, u-x))
    Q = common+recoil+f(2*x*x)+f(2*y*y)+2*(f(2*x*y-t)+mix(2*x*z-u+y, 2*y*z-u+x))
    return P, Q


def law(unit, rows):
    P, Q = [fsum(v)/3 for v in zip(*(moments(a/unit, b/unit) for a, b in rows))]
    return P, Q/P


def arithmetic():
    spread = []
    for unit, a, b in TABLES:
        assert sorted(sum(a, ())) == sorted(sum(b, ()))
        assert sorted(map(sum, a)) == sorted(map(sum, b))
        P, r = law(unit, a)
        P2, s = law(unit, b)
        assert abs(P-P2) < 1.e-12
        spread.append(r-s)
        print(f"unit 1/{unit}, P={P:.12f}, rho_A={r:.12f}, rho_B={s:.12f}")
    assert 142.555 < spread[1]/spread[0] < 142.565
    t, n = 2.8, 128
    def limits(d):
        return exp(-d/(1-d/n)), exp(-d*(1-t*t*(1-.25**2)**2/(3*n*P)))
    def parity(rho):
        a, b = limits(t*t*(1-rho))
        c, d = limits(t*t*(1+rho))
        return (a-d)/2, (b-c)/2
    low, high = parity(r)[0], parity(s)[1]
    assert low > .24430330 and high < .18660807
    assert min(low-.215, .215-high) > .028
    failure = exp(-12000*.028**2/2)
    assert failure < .00906
    print(f"PASS raw gain={spread[1]/spread[0]:.6f} A lower={low:.9f} B upper={high:.9f} bound={failure:.9f}")


def streams(seed):
    mask = 2**32-1
    while True:
        seed ^= (seed << 13) & mask
        seed ^= seed >> 17
        seed ^= (seed << 5) & mask
        yield (seed+.5)/(mask+1)


def reference(table, choice, n, seed, windows):
    # Reconstruct Cartesian momenta with an independent orthonormal basis.
    unit, *choices = TABLES[table]
    rows = choices[choice]
    P, _ = law(unit, rows)
    rnd = streams(seed)
    left = right = agree = 0
    first = []
    for index in range(windows):
        total = [0., 0.]
        for _ in range(n):
            i, j = rows[int(3*next(rnd))]
            a, b = i/unit, j/unit
            ct = 1-(a+b-15/32)/(a*b)
            st = sqrt(1-ct*ct)
            z, phi, psi = 2*next(rnd)-1, 2*pi*next(rnd), 2*pi*next(rnd)
            u = sqrt(1-z*z)
            X = (u*cos(phi), u*sin(phi), z)
            Y = (z*cos(phi), z*sin(phi), -u)
            Z = (-sin(phi), cos(phi), 0.)
            p = [a*x for x in X]
            q = [b*(ct*x+st*(cos(psi)*y+sin(psi)*h)) for x, y, h in zip(X, Y, Z)]
            recoil = [-x-y for x, y in zip(p, q)]
            for e, (x, y, h) in [(a, p), (b, q), (1-a-b, recoil)]:
                total[0] += (x*x-y*y)/(e-h)
                total[1] += (x*x-y*y)/(e+h)
        l, r = (v/sqrt(n*P) for v in total)
        pl, pr = (1+sin(2.8*l))/2, (1+sin(2.8*r))/2
        u, v = [1 if next(rnd) < p else -1 for p in (pl, pr)]
        if index < 12:
            first.append((l, r, pl, pr, u, v))
        left += u == 1
        right += v == 1
        agree += u == v
    return first, (left, right, agree)


def layout(page, width):
    res = page.evaluate("""() => {
        const controls=[...document.querySelectorAll("button,select,output,section,figure,details,svg")];
        return [document.documentElement.scrollWidth,controls.every(node=>{
          const r=node.getBoundingClientRect();
          return r.left>=-.5 && r.right<=innerWidth+.5 && node.scrollWidth<=node.clientWidth+1;
        })];
    }""")
    assert res[0] <= width and res[1], (width, res)


def sweep(page):
    for table in (0, 1):
        for choice in (0, 1):
            for n in (128, 256, 384, 512):
                params = [table, choice, n, 960604, 12]
                val = page.evaluate("p=>simulate(...p)", params)
                first, counts = reference(*params)
                for row, observed in zip(first, val["first"]):
                    assert max(abs(observed[k]-a) for k, a in zip(("l", "r", "pl", "pr", "u", "v"), row)) < 1.e-8
                assert counts == tuple(val["stats"][0][k] for k in ("left", "right", "agree"))
    print("PASS 192 simulated windows, 61440 rotated three-body events, both local signs and agreement")


def browser(path, capture):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        app = p.chromium.launch(executable_path=path, headless=True)
        for width in (320, 390, 620, 810, 1200):
            page = app.new_page(viewport={"width": width, "height": 950}, offline=True)
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("request", lambda req: None if req.url.startswith("file:") else errors.append(req.url))
            page.goto(PAGE.as_uri())
            layout(page, width)
            assert page.locator("#gain").inner_text() == "142.56×"
            assert page.locator("#mean").inner_text() == "0.2433"
            assert page.locator("#bits button").count() == 12
            if width == 1200 and capture:
                page.screenshot(path=str(capture), full_page=True)
            page.click("#col1")
            assert page.locator("#product").inner_text() == "Agree · +1"
            page.click("#small")
            assert page.locator("#mean").inner_text() == "0.1400"
            assert "miss" in page.locator("#verdict").inner_text()
            page.click("#mid")
            assert page.locator("#mean").inner_text() == "0.2180"
            page.click("#B")
            page.click("#large")
            assert page.locator("#mean").inner_text() == "0.1778"
            page.click("#old")
            assert page.locator("#scale").is_hidden()
            assert page.locator("#mean").inner_text() == "0.0090"
            page.click("summary")
            layout(page, width)
            if width == 1200:
                page.select_option("#events", "512")
                page.click("#new")
                assert page.locator("#seed").inner_text() == "960605"
                assert "512 decays" in page.locator("#explain").inner_text()
                sweep(page)
            page.click("#reset")
            assert page.locator("#scale").is_visible()
            assert page.locator("#mean").inner_text() == "0.2433"
            assert not errors, errors
            page.close()
            print("PASS offline display, law and table switches, paired signs and sample sizes at width", width)
        app.close()


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--browser", metavar="PATH", help="optional Chromium executable for Playwright")
    parser.add_argument("--capture", type=Path, help="optional local PNG for the initial desktop state")
    args = parser.parse_args()
    audit()
    arithmetic()
    if args.browser:
        browser(args.browser, args.capture)
