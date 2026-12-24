"""R98 Shift demonstration. Standard Python, optional offline Playwright audit."""
from argparse import ArgumentParser
from fractions import Fraction as F
from html.parser import HTMLParser
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

PAGE = Path(__file__).resolve().with_name("index.html")
PERMS = ("012", "120", "201", "021", "102", "210")
CASES = ("fresh", "copy", "flat", "uniform")
TAGS = range(3)


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = {}, set()

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        assert "src" not in attr and tag not in ("iframe", "link", "object", "embed")
        if "id" in attr:
            assert attr["id"] not in self.ids
            self.ids[attr["id"]] = attr
        if "href" in attr:
            self.links.add(attr["href"])


def audit():
    parser = Audit()
    html = PAGE.read_text(encoding="utf8")
    parser.feed(html)
    assert parser.links == {"../README.md", "../Shift/README.md"}
    assert not any(s in html for s in ("fetch(", "http:", "https:", "url("))
    attrs = parser.ids["scale"]
    assert [F(attrs[k]) for k in ("min", "max", "value", "step")] == [
        F(65, 100), F(135, 100), F(130, 100), F(1, 100)]
    print("PASS local links, no external dependencies, slider and unique HTML controls")


def det(M):
    a, b, c = M
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in TAGS)


def solve(M, rhs):
    D = det(M)
    if not D:
        return None
    return [det([[rhs[j] if i == k else M[j][i] for i in TAGS] for j in TAGS])/D
            for k in TAGS]


def model(t, case):
    p = [F(1, 3)+t*v/30 for v in ((0, 0, 0) if case == "uniform" else (8, -1, -7))]
    e = [F(1, 2)+v/t/10 for v in ((0, 0, 0) if case == "flat" else (3, -3, 0))]
    assert all(0 <= v <= 1 for v in p+e) and sum(p) == 1
    singles = [sum(p[i]*e[int(code[i])] for i in TAGS) for code in PERMS]
    b = singles[:3]
    # Enumerate the nine ordered inputs directly, including correlated control.
    c = [F(0)]*3
    for x in TAGS:
        for y in TAGS:
            prob = p[x]*((x == y) if case == "copy" else p[y])
            target = (y+x)%3
            assert (target-x)%3 == y
            for j in TAGS:
                c[j] += prob*e[(target+j)%3]
    fit = solve([[b[(i+j)%3] for i in TAGS] for j in TAGS], c)
    if case in ("flat", "uniform"):
        assert fit is None and b == c == [F(1, 2)]*3
    elif case == "copy":
        assert fit == [F(15, 19), F(-6, 19), F(10, 19)]
        assert sorted(c) == sorted(singles[3:])
    else:
        assert fit == p
        assert solve([[fit[(i-j)%3] for i in TAGS] for j in TAGS], b) == e
    return {"p": p, "e": e, "singles": singles, "c": c, "fit": fit}


def arithmetic():
    for case in CASES:
        A = model(F(1), case)
        for n in range(65, 136):
            t = F(n, 100)
            B = model(t, case)
            assert A["singles"] == B["singles"]
            if case == "fresh":
                assert B["c"] == [F(1, 2)+t*(v-F(1, 2)) for v in A["c"]]
                assert max(abs(u-v) for u, v in zip(A["c"], B["c"])) == abs(t-1)*F(63, 1000)
            else:
                assert A["c"] == B["c"]
        print(f"PASS {case}: all 71 slider positions and all six permutations")
    for t in (F(1), F(13, 10)):
        data = model(t, "fresh")
        print(f"Scale {t}: baseline", *data["singles"][:3], "paired", *data["c"])
    print("PASS reversible addition, exact source and detector inversions and three failure controls")


def layout(page, width):
    issues = page.evaluate("""() => {
      const nodes=[...document.querySelectorAll("section,figure,button,.track,.cols,.triplet,span,details,input,select,.reading")];
      return nodes.filter(n=>{
        const r=n.getBoundingClientRect();
        return r.left<-.5||r.right>innerWidth+.5||n.scrollWidth>n.clientWidth+1;
      }).map(n=>[n.id,n.className,n.innerText,n.clientWidth,n.scrollWidth]);
    }""")
    assert not issues, (width, issues)
    assert page.evaluate("document.documentElement.scrollWidth") <= width


def sweep(page):
    for case in CASES:
        obs = page.evaluate("k=>Array.from({length:71},(_,i)=>simulate((65+i)/100,k).B)", case)
        for n, row in enumerate(obs, 65):
            ref = model(F(n, 100), case)
            def close(values, field):
                assert len(values) == len(ref[field])
                assert max(abs(a-float(b)) for a, b in zip(values, ref[field])) < 2e-12
            for field in ("p", "e", "singles", "c"):
                close(row[field], field)
            if ref["fit"] is None:
                assert row["fit"] is None
            else:
                close(row["fit"]["p"], "fit")
                assert row["fit"]["valid"] == (case == "fresh")
                if case == "fresh":
                    close(row["fit"]["e"], "e")
    print("PASS JavaScript and independent rational calculation agree in all 284 settings")


def browser(path, capture):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        app = p.chromium.launch(executable_path=path, headless=True)
        for width in (320, 390, 620, 810, 1200):
            page = app.new_page(viewport={"width": width, "height": 950}, offline=True)
            errors = []
            page.on("pageerror", lambda err: errors.append(str(err)))
            page.on("request", lambda req: None if req.url.startswith("file:") else errors.append(req.url))
            page.goto(PAGE.as_uri())
            layout(page, width)
            assert "1.890" in page.locator("#verdict").inner_text()
            if width == 1200 and capture:
                page.screenshot(path=str(capture), full_page=True)
            for code, value in zip(PERMS, (59, 35, 56, 65, 41, 44)):
                page.click("#p"+code)
                assert page.locator("#singleA").inner_text() == f"{value}.00%" == page.locator("#singleB").inner_text()
            page.locator("#scale").press("Home")
            assert "2.205" in page.locator("#verdict").inner_text()
            page.select_option("#scenario", "copy")
            assert "-31.58%" in page.locator("#recovered").inner_text()
            layout(page, width)
            for k in ("flat", "uniform"):
                page.select_option("#scenario", k)
                assert "Underdetermined" in page.locator("#recovered").inner_text()
                layout(page, width)
            page.click("summary")
            page.click("#reset")
            assert page.locator("#factor").inner_text() == "1.30"
            assert "68.00%" in page.locator("#recovered").inner_text()
            assert page.locator("#p012").get_attribute("aria-pressed") == "true"
            layout(page, width)
            if width == 1200:
                sweep(page)
            assert not errors, errors
            page.close()
            print("PASS offline controls, layout, recovery, three failures and reset at width", width)
        app.close()


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--browser", metavar="PATH", help="Chromium executable for Playwright")
    parser.add_argument("--capture", type=Path, help="optional PNG of the initial desktop state")
    args = parser.parse_args()
    audit()
    arithmetic()
    if args.browser:
        browser(args.browser, args.capture)
