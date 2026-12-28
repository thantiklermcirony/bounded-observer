"""Check the offline R345 viewer against marks.csv with Playwright.

Run python -B check_view.py [PATH_TO_CSV] [--browser PATH_TO_CHROMIUM].
BROWSER_PATH may supply the browser executable instead.
"""

import argparse
import csv
import io
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("csv_path", nargs="?", type=Path, default=root / "marks.csv")
parser.add_argument("--browser", default=os.environ.get("BROWSER_PATH"))
args = parser.parse_args()
raw = args.csv_path.read_text(encoding="utf8")
data = {"pi": [], "zero": []}
for row in csv.DictReader(io.StringIO(raw)):
    group = data[row["flux"]]
    assert int(row["sample"]) == len(group)
    t, left, right, joint = (float(row[k]) for k in ("t_ns", "L", "R", "LR"))
    total = left + right
    group.append((t, left, right, total, joint, joint - total))
assert all(len(rows) == 141 for rows in data.values())
assert data["pi"][0][3] > 1
assert max(range(141), key=lambda i: data["pi"][i][5]) == 19


def compare(page, flux):
    page.locator("#" + flux).click()
    values = page.evaluate("""() => {
      const get=id=>document.getElementById(id);
      const fields=["sample","time","left","right","sum","joint","gap","bit0","bit1","piW","zeroW"];
      return Array.from({length:141},(_,i)=>{
        get("step").value=i;
        get("step").dispatchEvent(new Event("input"));
        return fields.map(id=>parseFloat(get(id).textContent));
      });
    }""")
    for j, (result, row) in enumerate(zip(values, data[flux], strict=True)):
        t, left, right, total, joint, witness = row
        expected = [j, t, left, right, total, joint, witness,
                    100 * max(0, 1 - total), 100 * joint, data["pi"][j][5], data["zero"][j][5]]
        tolerances = [0, .005001, 1e-12, 1e-12, 1e-12, 1e-12, .00000501,
                      .005001, .005001, .00000501, .00000501]
        for value, goal, tol in zip(result, expected, tolerances, strict=True):
            assert abs(value - goal) <= tol, (flux, j, value, goal)
    # Recover the time and value of each SVG vertex independently.
    for name, k, low, high in [("sum", 3, 0, 1.06), ("LR", 4, 0, 1.06), ("W", 5, -1, 1)]:
        width, height, points = page.locator("#line-" + name).evaluate("""el => [
            el.ownerSVGElement.viewBox.baseVal.width,el.ownerSVGElement.viewBox.baseVal.height,
            Array.from(el.points,p=>[p.x,p.y])]""")
        for (x, y), row in zip(points, data[flux], strict=True):
            assert abs((x - 30) * 326 / (width - 39) - row[0]) < .0001
            assert abs(high - (y - 10) * (high - low) / (height - 34) - row[k]) < .00001


def selected(page):
    return int(page.locator("#sample").text_content())


def layout(page):
    page.locator("summary").click()
    for width in (320, 375, 500, 550, 670, 815, 875, 900, 1200):
        page.set_viewport_size({"width": width, "height": 810})
        for flux in ("pi", "zero"):
            page.locator("#" + flux).click()
            assert page.locator("#" + flux).get_attribute("aria-pressed") == "true"
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            assert page.evaluate("""() => [...document.querySelectorAll('.chart')].every(svg=>
                svg.viewBox.baseVal.width===svg.clientWidth && svg.clientWidth>220)""")
            page.locator("#step").press("Home")
            assert selected(page) == 0 and page.locator("#prev").is_disabled()
            if flux == "pi":
                assert float(page.locator("#sum").text_content()) > 1
                assert page.locator("#bit0").text_content() == "0.00%"
            page.locator("#step").press("End")
            assert selected(page) == 140 and page.locator("#next").is_disabled()
            page.locator("#prev").click()
            assert selected(page) == 139
            page.locator("#next").click()
            assert selected(page) == 140
            for plot in ("mainPlot", "witness"):
                page.locator("#" + plot).click()
                assert 55 < selected(page) < 80
        page.locator("#reset").click()
        assert selected(page) == 19 and page.locator("#pi").get_attribute("aria-pressed") == "true"


with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True, executable_path=args.browser or None)
    p = browser.new_page(offline=True)
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.on("request", lambda r: None if r.url.startswith("file:") else errors.append(r.url))
    p.goto((root / "index.html").as_uri())
    assert p.locator("#marks").text_content() == raw
    assert selected(p) == 19 and p.locator("#pi").get_attribute("aria-pressed") == "true"
    assert p.locator("#gap").text_content() == "+0.87282"
    assert p.locator("#bit0").text_content() == "92.13%"
    assert p.locator("#bit1").text_content() == "95.16%"
    hrefs = p.locator("a").evaluate_all("a=>a.map(x=>x.getAttribute('href'))")
    assert hrefs == ["README.md", "Experiment.md", "Checks.md", "https://arxiv.org/abs/2303.02170"]
    for name in data:
        compare(p, name)
    print("Embedded CSV and all 282 samples match. Checked 846 plotted vertices and both readout values.")
    print("Default pi sample 19. W = +0.87282, bit 0 bound 92.13%, bit 1 joint reading 95.16%.")
    layout(p)
    mobile = browser.new_page(offline=True, has_touch=True, is_mobile=True,
                              viewport={"width": 375, "height": 780})
    mobile.on("pageerror", lambda e: errors.append(str(e)))
    mobile.on("request", lambda r: None if r.url.startswith("file:") else errors.append(r.url))
    mobile.goto((root / "index.html").as_uri())
    mobile.locator("#zero").tap()
    assert selected(mobile) == 19 and mobile.locator("#gap").text_content() == "-0.75266"
    mobile.locator("#mainPlot").tap()
    assert 55 < selected(mobile) < 80
    mobile.locator("#reset").tap()
    assert selected(mobile) == 19
    browser.close()
    assert not errors, errors
print("Offline Chromium. Nine widths from 320 to 1200 px, mobile touch, controls and link targets passed.")
