"""Offline R94 photon pairing demo. Add --browser PATH to test with Playwright."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from html.parser import HTMLParser
from itertools import product
from math import exp, fsum, sqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

PAGE = Path(__file__).resolve().with_name("index.html")
PAIRS = {"A": [(6, 8), (7, 8), (7, 9)],
         "B": [(7, 7), (6, 9), (8, 8)],
         "C": [(6, 7), (7, 8), (8, 9)]}


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.links = {}, set(), set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        assert "src" not in a and tag not in ("link", "iframe", "object")
        if "id" in a:
            assert a["id"] not in self.ids
            self.ids[a["id"]] = a
        for k in ("for", "aria-labelledby"):
            self.refs.update(a.get(k, "").split())
        if "href" in a:
            self.links.add(a["href"])


def audit_page():
    a = Audit()
    a.feed(PAGE.read_text(encoding="utf8"))
    assert a.refs <= set(a.ids) and a.links == {"../README.md", "../Blank/README.md"}
    for name in PAIRS:
        assert a.ids[name]["aria-pressed"] == str(name == "B").lower()
    assert "checked" in a.ids["tags"]
    assert tuple(float(a.ids["rate"][k]) for k in ("min", "max", "step", "value")) == (0, 12, .25, 3)
    assert tuple(float(a.ids["scale"][k]) for k in ("min", "max", "step", "value")) == (1, 8, .05, 2)
    print("PASS offline HTML, labels, link and control defaults")


def recoil(i, j):
    E, G = F(i, 25), F(j, 25)
    cos_angle = 1-(E+G-F(15, 32))/(E*G)
    assert -1 < cos_angle < 1
    q2 = E**2+G**2+2*E*G*cos_angle
    assert (1-E-G)**2 == F(1, 16)+q2
    return q2


def values(name, scale):
    # Use the angle and individual photon momenta instead of the sum formula.
    en, pressure = [], []
    for i, j in PAIRS[name]:
        p2 = float(recoil(i, j))/scale**2
        D = sqrt(.25**2+p2)
        en.extend([D, i/25/scale, j/25/scale])
        pressure.extend([p2/D, i/25/scale, j/25/scale])
    return fsum(en)/3, fsum(pressure)/9


def gates():
    # One-event probabilities. Sum the no-detection branch over photon pairs.
    for name, pairs in PAIRS.items():
        for low, high in [(F(4, 5), F(0)), (F(2, 5), F(2, 5))]:
            detect = {6: low, 9: high}
            hits = [tuple(detect.get(e, 0) for e in pair) for pair in pairs]
            assert sum(i+j for i, j in hits)/3 == F(4, 15)
            p = sum((1-i)*(1-j) for i, j in hits)/3
            expected = F(59, 75) if name == "B" and high else F(11, 15)
            assert p == expected
            for rate in [0., .25, 3., 12.]:
                weight, total = exp(-rate), 0.
                for n in range(100):
                    total += weight*float(p**n)
                    weight *= rate/(n+1)
                assert abs(total-exp(rate*float(expected-1))) < 1e-14
    print("PASS binary filters, exact single-decay probabilities, equal means and Poisson mixtures")


def arithmetic():
    gates()
    for i, j in product(range(6, 10), repeat=2):
        recoil(i, j)
    for name, pairs in PAIRS.items():
        assert sorted(k for pair in pairs for k in pair) == [6, 7, 7, 8, 8, 9]
        assert sorted(map(sum, pairs)) == ([13, 15, 17] if name == "C" else [14, 15, 16])
    assert set(PAIRS["A"]).isdisjoint(PAIRS["B"])
    assert {j for pairs in PAIRS.values() for i, j in pairs if i == 6} == {7, 8, 9}
    moments = [[sum((i*j)**k for i, j in PAIRS[name]) for name in "AB"] for k in (1, 2)]
    assert moments[0][0] == moments[0][1] and moments[1][1]-moments[1][0] == 4
    print("PASS 16 exact angle tests, all marginals, partner sums, distinct joint records and moments")
    for k in range(281):
        x = 1+k/40
        a, b, c = [values(name, x) for name in PAIRS]
        assert max(abs(y-z) for y, z in zip(a, b)) < 1e-14
        assert -1e-14 < c[0]-a[0] < .0008
        if k:
            assert c[0] > a[0]
        else:
            assert all(abs(u[0]-1) < 1e-14 for u in (a, b, c))
            assert c[1] < a[1]
        if k in (0, 40, 280):
            print(f"a={x:g} A=B ({a[0]:.7f}, {a[1]:.7f}), C ({c[0]:.7f}, {c[1]:.7f})")
    print("PASS 281 scale factors for energy, pressure and chart range")


def layout(page, width):
    result = page.evaluate("""() => {
      const plots = [...document.querySelectorAll('svg')];
      const charts = plots.every(plot => {
        const r = plot.getBoundingClientRect();
        const text = [...plot.querySelectorAll('text')].map(node=>node.getBoundingClientRect());
        return text.length>=6 && text.every((q,i)=>q.left>=r.left-.5 && q.right<=r.right+.5 &&
          q.top>=r.top-.5 && q.bottom<=r.bottom+.5 &&
          text.slice(0,i).every(p=>q.right<=p.left || p.right<=q.left ||
             p.bottom<=q.top || q.bottom<=p.top));
      });
      const bounds = [...document.querySelectorAll(
          'button,input,table,section,figure,summary,label,footer')].every(node=>{
            const q=node.getBoundingClientRect();
            return q.right<=innerWidth+.5 && q.left>=-.5;
      });
      return [document.documentElement.scrollWidth, charts, bounds];
    }""")
    assert result[0] <= width and all(result[1:]), (width, result)


def check_display(page, name, scale, tagged):
    pressed = page.locator("button[aria-pressed=true]")
    assert pressed.count() == 2 and pressed.first.get_attribute("id") == name
    assert pressed.last.get_attribute("id") == "gate"+name
    assert page.locator("#tags").is_checked() == tagged
    assert page.locator("#factor").text_content() == f"{scale:.2f} ×"
    assert page.locator("#numbers .active th").text_content() == name
    pairs = page.locator("#pairs path").evaluate_all("arcs=>arcs.map(a=>a.dataset.pair)")
    expected = [f"{i}-{j}" for i, j in PAIRS[name]] if tagged else []
    assert Counter(pairs) == Counter(expected)
    labels = page.locator("#pairs text").all_text_contents()
    assert labels[-6:] == list("677889")
    if tagged:
        assert sorted(map(int, labels[:-6])) == sorted(map(sum, PAIRS[name]))
        partner = next(j for i, j in PAIRS[name] if i == 6)
        assert f"marked {partner}" in page.locator("#partners").text_content()
    assert page.locator("#three").get_attribute("aria-label") == (
        "Fits "+name if tagged else "Event tags off")
    assert page.locator("#two").get_attribute("aria-label") == (
        "Fits C" if name == "C" else "Fits A, B")
    vals = list(map(float, page.locator("#numbers td").all_text_contents()))
    assert len(vals) == 6
    ref = [v for mode in PAIRS for v in values(mode, scale)]
    assert max(abs(u-v) for u, v in zip(vals, ref)) < 5.01e-8
    assert abs(float(page.locator("#delta").text_content())-1e6*(ref[4]-ref[0])) < .00501


def check_gate(page, name, rate):
    assert page.locator("#rateValue").text_content() == f"{rate:.2f}"
    for item, key, exponent in (("first", "fillI", 4/15),
                                ("second", "fillII", 16/75 if name == "B" else 4/15)):
        expected = 100*exp(-rate*exponent)
        assert page.locator("#"+item).text_content() == f"{expected:.2f}%"
        width = page.locator("#"+key).evaluate("node=>parseFloat(node.style.width)")
        assert abs(expected-width) < .0001


def browser(path):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        app = p.chromium.launch(executable_path=path, headless=True)
        for width in (320, 390, 620, 810, 1200):
            page = app.new_page(viewport={"width": width, "height": 930}, offline=True)
            errors = []
            page.on("pageerror", lambda err: errors.append(str(err)))
            page.on("request", lambda req: None if req.url.startswith("file:") else errors.append(req.url))
            page.goto(PAGE.as_uri())
            check_display(page, "B", 2, True)
            check_gate(page, "B", 3)
            layout(page, width)
            page.click("#A")
            page.locator("#scale").press("Home")
            check_display(page, "A", 1, True)
            layout(page, width)
            page.uncheck("#tags")
            hidden = page.locator("#pairs").inner_html()
            for name in ("A", "B", "C"):
                page.click("#"+name)
                check_display(page, name, 1, False)
                assert hidden == page.locator("#pairs").inner_html()
            layout(page, width)
            page.check("#tags")
            page.locator("#scale").press("End")
            check_display(page, "C", 8, True)
            page.click("summary")
            layout(page, width)
            page.click("#gateB")
            page.locator("#rate").press("End")
            check_display(page, "B", 8, True)
            check_gate(page, "B", 12)
            page.click("#gateC")
            check_gate(page, "C", 12)
            page.locator("#rate").press("Home")
            check_gate(page, "C", 0)
            page.click("#reset")
            check_gate(page, "B", 3)
            check_display(page, "B", 2, True)
            if width == 1200:
                rows = page.evaluate("""() => Array.from({length:141},(_,k)=>
                  names.flatMap(name=>{const v=model(name,1+k/20);return [v.energy,v.pressure]}))""")
                assert len(rows) == 141
                for k, row in enumerate(rows):
                    ref = [v for mode in PAIRS for v in values(mode, 1+k/20)]
                    assert max(abs(u-v) for u, v in zip(row, ref)) < 1e-14
                scans = page.evaluate("""() => Array.from({length:49},(_,k)=>
                  names.flatMap(name=>blank(name,k/4)))""")
                for k, row in enumerate(scans):
                    ref = [exp(-k*q/4) for q in (4/15, 4/15, 4/15, 16/75, 4/15, 4/15)]
                    assert max(abs(u-v) for u, v in zip(row, ref)) < 1e-14
                print("PASS both filters in all three models and all 49 rates")
                print("PASS every slider value in all 3 JavaScript pairings versus angle-based Python results")
            assert not errors, errors
            page.close()
            print("PASS offline controls, detector, arcs, energy, chart layout and reset at width", width)
        app.close()


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--browser", metavar="PATH", help="optional Chromium executable for Playwright")
    args = parser.parse_args()
    audit_page()
    arithmetic()
    if args.browser:
        browser(args.browser)
