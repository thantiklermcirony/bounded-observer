from pathlib import Path
import json, re, runpy, numpy as np, math, argparse
args=argparse.ArgumentParser()
args.add_argument('--browser')
opt=args.parse_args()
out=Path(__file__).resolve().parent
r98=out.parent
hw=runpy.run_path(str(r98/'Hardware/check.py'))
records=hw['load']()
data=[]
for row in (r98/'Residual/results.txt').read_text().splitlines():
    m=re.match(r'^\s*(\d+)\s+\[\s*([\d.]+),\s*([\d.]+)\]\s+([\d.]+)',row)
    if not m: continue
    t=int(m[1])
    lo,hi,floor=map(float,m.groups()[1:])
    values=[records[t][x+g+y] for g in ('Gi','Iz') for x in hw['F'] for y in hw['F']]
    a=np.array(values).reshape(12,6)/1024
    tstat=4*1024*sum(np.linalg.svd(a-a.mean(axis=0),compute_uv=False)[3:]**2)
    assert lo<=tstat<=hi
    assert max(0,math.floor(100000*(math.sqrt(lo)-math.sqrt(84))/(2*math.sqrt(72*1024))))==round(1000*floor)
    data.append([t,lo,hi,floor,values])
assert len(data)==39 and [row[0] for row in data]==list(range(500,2021,40))
assert len([a for a in data if a[3]>0])==10
print('39 enclosures, 39 RMS floors and 2808 counts verified')
pagepath=out/'index.html'
expected=json.dumps(data,separators=(',',':'))
assert ('const data='+expected) in pagepath.read_text(encoding='utf-8')
if not opt.browser: raise SystemExit(0)
from playwright.sync_api import sync_playwright
with sync_playwright() as pl:
    browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
    for width in [1200,320,390,580,844,1000]:
        page=browser.new_page(viewport={'width':width,'height':870},device_scale_factor=1)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on("request", lambda r: None if r.url.startswith("file:") else errors.append(r.url))
        page.goto(pagepath.resolve().as_uri())
        assert page.locator('#heat td').count()==72 and page.locator('#all tbody tr').count()==39
        page.check('#counts')
        page.locator('#time').press('End')
        assert page.locator('#floor').inner_text()=='0.000'
        assert page.locator('#status').inner_text()=='Inconclusive'
        assert list(map(int,page.locator('#heat td').all_text_contents()))==data[-1][-1]
        page.locator('#time').press('Home')
        page.click('#next')
        assert page.locator('#floor').inner_text()=='5.602'
        page.click('#prev')
        assert page.locator('#floor').inner_text()=='6.361'
        page.locator('#chart').click(position={'x':100,'y':180})
        assert int(page.locator('#time').input_value())>0
        page.click('summary')
        assert page.evaluate('document.documentElement.scrollWidth')<=width
        bounds=page.evaluate("""() => {
            const r=document.getElementById('chart').getBoundingClientRect();
            return [...document.querySelectorAll('#chart text')].map(t=>{
            let b=t.getBoundingClientRect();return [t.textContent,b.left-r.left,r.right-b.right,b.top-r.top,r.bottom-b.bottom]})
            }""")
        print(width, 'layout', [t for t in bounds if min(t[1:])<-1])
        assert not [t for t in bounds if min(t[1:])<-1]
        for url in page.locator('a').evaluate_all("as=>as.map(a=>a.getAttribute('href'))"):
            if not url.startswith('https:'):
                assert (out/url).exists(),url
        assert not errors,errors
        if width==1200:
            check=page.evaluate("""() => data.map((d,i)=>{select(i);return [Number($('floor').textContent),...Array.from(document.querySelectorAll('#heat td'),t=>Number(t.textContent))]})""")
            assert all(test==[row[3]]+row[-1] for test,row in zip(check,data))
        page.close()
    browser.close()
print('PASS local 1200, 320, 390, 580, 844, 1000 widths, 39 displayed matrices, interactions and links')
