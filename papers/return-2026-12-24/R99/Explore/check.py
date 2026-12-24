"""Rebuild the displayed values independently of the HTML."""
import argparse,runpy,re,json
from pathlib import Path
import numpy as np
parser=argparse.ArgumentParser()
parser.add_argument('--browser')
args=parser.parse_args()
base=Path(__file__).resolve().parent
root=base.parent
hw=runpy.run_path(str(root/'Earlier/R98/Hardware/check.py'))
raw=hw['load']()
F=hw['F']
d={}
for row in hw['DATA'].read_text().splitlines()[1:]:
    w,*v=row.split()
    if '(Iz)' in w:
        d[w]=np.array(v).reshape(39,6)[:,2:].astype(int).reshape(39,2,2)
rows=np.array([[[[[int(d[i+'(Iz)'+j][t,b,0]),int(d[i+'(Iz)'+j][t,b].sum())] for j in F] for i in F for b in [0,1]] for t in range(39)]])[0]
idle=[sum(u[i+'Gi'+j] for i in F for j in F) for u in raw.values()]
stat=[float(t) for t in re.findall(r'(?m)^\s*\d{3,4} +([\d.]+) +[\d.]+\s*$',(root/'Minimum/results.txt').read_text())]
assert len(stat)==39
data=dict(rows=rows.tolist(),idle=idle,stat=stat)
source=json.dumps(data,separators=(',',':'))
p=base/'index.html'
assert 'const data='+source in p.read_text(encoding='utf8')
means=np.mean(rows[:,:,:,0]/rows[:,:,:,1],axis=2)
assert .3<means.min()<means.max()<.8
assert abs(means[13:,1].mean()-.414047686613)<1e-9 and sum(sum(row) for row in rows[13:,1,:,1])==4179
print('39 branch tables, control means and dimension statistics checked.')
if not args.browser: raise SystemExit(0)
from playwright.sync_api import sync_playwright
with sync_playwright() as pl:
    browser=pl.chromium.launch(executable_path=args.browser,headless=True)
    for width in (320,390,600,900,1200):
        page=browser.new_page(viewport={'width':width,'height':957})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:None if r.url.startswith('file:') else errors.append(r.url))
        page.goto(p.as_uri())
        tx=lambda name:page.locator('#'+name).inner_text()
        def check():
            assert page.evaluate('document.documentElement.scrollWidth')<=width
            assert not errors,errors
        check()
        assert tx('mean')=='41.40%' and tx('idle')=='50.30%' and tx('trials')=='4,179'
        assert page.locator('circle').count()==78
        if width==1200:
            for i in range(12):
                page.select_option('#branch',str(i))
                assert abs(float(tx('mean')[:-1])-100*means[13:,i].mean())<.005001
        page.locator('#time').press('End')
        assert '2,020 ns' in tx('ns')
        page.click('#tab1')
        check()
        assert all(t in tx('readouts') for t in ['94.88%','96.84%'])
        page.locator('#extra').press('Home')
        assert len(set(re.findall(r'[\d.]+%',tx('readouts'))))==1
        page.click('#tab2')
        check()
        assert '83.33%' in tx('opt') and tx('result')=='100.00%'
        page.click('#minus')
        assert page.locator('#matrix b').first.inner_text()=='0.00%'
        page.locator('#r').press('Home')
        assert tx('result')=='50.00%'
        page.click('#tab0')
        check()
        print(width,'passed')
        page.close()
    browser.close()
