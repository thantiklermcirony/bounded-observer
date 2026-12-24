"""R95 ring demo. Python 3.10+ with NumPy. Add --browser PATH for Playwright."""
from argparse import ArgumentParser
from html.parser import HTMLParser
from pathlib import Path

import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")

PAGE = Path(__file__).resolve().with_name("index.html")
EVENTS = [(6, 8), (7, 8), (7, 9), (7, 7), (6, 9), (8, 8)]
DIGITS = [0, 6, 4, 3, 2]
W = np.exp(2j*np.pi*np.arange(11)/11)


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
    html = Audit()
    html.feed(PAGE.read_text(encoding="utf8"))
    assert html.links == {"../README.md", "../Ring/README.md"}
    for name, expected in [("station", (1, 11, 1, 1)), ("turn", (0, 355, 5, 20))]:
        assert tuple(int(html.ids[name][k]) for k in ("min", "max", "step", "value")) == expected
    assert html.ids["rays"]["aria-pressed"] == "true" and "checked" not in html.ids["reveal"]
    print("PASS offline HTML, links, controls and defaults")


def measure(energies, turn):
    # Independent TT matrix projection at each station.
    E, F = np.array(energies)/25
    u = np.array([np.sqrt(.84), 0., .4])
    v = np.array([.104/u[0], 0., -.26])
    v[1] = np.sqrt(1-v@v)
    ct = 1-(E+F-15/32)/(E*F)
    assert abs(ct) < 1
    rays = np.array([u, ct*u+np.sqrt(1-ct**2)*v])
    c, s = np.cos(np.radians(turn)), np.sin(np.radians(turn))
    rays = rays@np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])
    p = rays*np.array([E, F])[:, None]
    p = np.vstack([p, -p.sum(axis=0)])
    mass = np.array([E, F, 1-E-F])
    assert np.allclose(mass**2-(p**2).sum(1), [0, 0, 1/16])
    n = np.stack([W.real, W.imag, W.real*0], axis=1)
    e = np.stack([-W.imag, W.real, W.real*0], axis=1)
    proj = np.eye(3)-n[:, :, None]*n[:, None, :]
    response = np.einsum("ij,ik,si->sjk", p, p, 1/(mass-n@p.T))
    T = proj@response@proj
    T -= proj*np.trace(T, axis1=1, axis2=2)[:, None, None]/2
    data = np.column_stack((T[:, 2, 2], (T[:, 2]*e).sum(axis=1)))
    return np.column_stack(([E, F], rays)), data


def solve(data):
    # Direct 11 by 11 system and companion-matrix roots. The browser instead
    # eliminates seven unknowns via DFT and uses simultaneous root iteration.
    Y = 4*W*(data[:, 0]-1j*data[:, 1])
    V = W[:, None]**np.arange(7)
    system = np.column_stack((V, -Y[:, None]*V[:, :4]))
    sol = np.linalg.solve(system, Y*W**4)
    N, D = sol[:7][::-1], np.r_[1, sol[7:][::-1]]
    z = np.roots(D)
    _, i, j = min((abs(b*a.conjugate()-1), i, j) for i, a in enumerate(z)
                  for j, b in enumerate(z[:i]))
    rows = []
    for b in np.delete(z, [i, j]):
        a = 1/b.conjugate()
        u = abs(a)**2
        res = np.polyval(N, b)/np.polyval(np.polyder(D), b)
        E = -res*(1+u)/(8*b*(b-a))
        rows.append([E.real, 2*a.real/(1+u), 2*a.imag/(1+u), (1-u)/(1+u)])
    return np.array(sorted(rows, key=lambda x: -x[-1]))


def arithmetic():
    errors = {d: [] for d in DIGITS}
    fixtures = []
    for i, event in enumerate(EVENTS):
        for turn in range(0, 360, 5):
            truth, data = measure(event, turn)
            for digits in DIGITS:
                measured = data.round(digits) if digits else data
                rec = solve(measured)
                assert np.all(np.isfinite(rec)) and np.min(rec[:, 0]) > 0.
                delta = rec-truth
                errors[digits].append([max(abs(delta[:, 0])),
                                       max(np.linalg.norm(delta[:, 1:], axis=1))])
                fixtures.append((i, turn, digits, measured, rec))
    for d in DIGITS:
        energy, angle = np.max(errors[d], axis=0)
        assert energy < (1e-11 if not d else 5*10**-d)
        assert angle < (1e-11 if not d else 10*10**-d)
        if d:
            print(f"{d} decimals, max energy error {energy:.4g}, unit-vector distance {angle:.4g}")
        else:
            print("PASS 432 full-precision TT inversions, energy and vector errors below 1e-11")
    return fixtures


def geometry(page, width):
    result = page.evaluate("""() => {
        const contained = [...document.querySelectorAll('svg')].every(panel=>{
            const box=panel.getBoundingClientRect();
            const labels=[...panel.querySelectorAll('text')].map(q=>q.getBoundingClientRect());
            return labels.length>=2 && labels.every((r,i)=>r.left>=box.left-.5 && r.top>=box.top-.5 &&
              r.right<=box.right+.5 && r.bottom<=box.bottom+.5 && labels.slice(0,i).every(p=>
                p.left>=r.right || r.left>=p.right || p.top>=r.bottom || r.top>=p.bottom));
        });
        const good=[...document.querySelectorAll("button,input,select,table,section,figure,label,summary")].every(x=>{
            const b=x.getBoundingClientRect();return b.left>=-.5 && b.right<=innerWidth+.5;
        });
        return [document.documentElement.scrollWidth,contained,good];
    }""")
    assert result[0] <= width and all(result[1:]), (width, result)


def display(page, i, turn, digits, index):
    _, data = measure(EVENTS[i], turn)
    data = data.round(digits) if digits else data
    rec = solve(data)
    shown = page.locator("#answer td").all_text_contents()
    assert len(shown) == 8
    error = np.abs(np.array(shown, dtype=float).reshape((2, 4))-rec)
    assert max(error[:, 0]) <= .00000501 and np.max(error[:, 1:]) <= .0000501
    readings = [float(page.locator("#"+key).text_content()) for key in ("plus", "cross")]
    assert max(abs(data[index-1]-readings)) < .00000051
    assert page.locator("#series circle").count() == 11 and page.locator("#series rect").count() == 11


def sweep(page, fixtures):
    for start in range(0, len(fixtures), 180):
        group = fixtures[start:start+180]
        browser = page.evaluate("""items=>items.map(([i,t,d])=>{
           const r=run(i,t,d);
           return [r.data,r.photons.map(v=>[v.E,...v.r]),r.mass2];
        })""", [row[:3] for row in group])
        assert len(browser) == len(group)
        for (data, rec, m2), ref in zip(browser, group):
            assert m2 > 0
            assert np.max(abs(data-ref[3])) < 1.e-12
            assert np.max(abs(rec-ref[4])) < 1.e-10
    truth, data = measure((6.31, 8.72), 49.37)
    answer = page.evaluate("v=>invert(v).photons.map(r=>[r.E,...r.r])", data.tolist())
    assert np.max(abs(answer-truth)) < 1.e-11
    print("PASS 2160 JavaScript fits vs independent Python solutions within 1e-10 plus off-menu source")


def browser(path, fixtures):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        app = p.chromium.launch(executable_path=path, headless=True)
        for width in (320, 390, 620, 810, 1200):
            page = app.new_page(viewport={"width": width, "height": 930}, offline=True)
            errors = []
            page.on("pageerror", lambda err: errors.append(str(err)))
            page.on("request", lambda req: None if req.url.startswith("file:") else errors.append(req.url))
            page.goto(PAGE.as_uri())
            display(page, 4, 20, 0, 1)
            geometry(page, width)
            page.click("#poles")
            assert page.locator("#sky rect").count() == 2
            page.select_option("#event", "2")
            page.select_option("#digits", "2")
            page.locator("#station").press("End")
            page.locator("#turn").press("End")
            page.check("#reveal")
            assert page.locator("#truth").is_visible()
            display(page, 2, 355, 2, 11)
            page.click("summary")
            geometry(page, width)
            page.click("#reset")
            assert page.locator("#truth").is_hidden()
            assert page.locator("#sky polygon").count() == 3
            display(page, 4, 20, 0, 1)
            if width == 1200:
                sweep(page, fixtures)
            assert not errors, errors
            page.close()
            print("PASS offline charts, controls, poles, source check and reset at width", width)
        app.close()


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--browser", metavar="PATH", help="optional Chromium executable for Playwright")
    args = parser.parse_args()
    audit()
    rows = arithmetic()
    if args.browser:
        browser(args.browser, rows)
