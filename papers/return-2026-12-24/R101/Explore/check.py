"""Check archived numbers and optionally inspect the standalone document."""
import argparse,json,re,math
from pathlib import Path
a=argparse.ArgumentParser()
a.add_argument('--browser')
args=a.parse_args()
here=Path(__file__).resolve().parent
def get(p):return p.read_text(encoding='utf8')
p=here/'index.html'
archive=json.loads(re.search(r'const archive=(\[.*\]);',get(p))[1].replace('[.','[0.').replace(',.',',0.'))
root=here.parent
import numpy as np,importlib.util
def compute():
    spec=importlib.util.spec_from_file_location("mapstudy",root/"Map/check.py")
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    rows=[]
    with np.load(root/'Map/moments.npz',allow_pickle=False) as z:
        for k in range(13):
            obs={s[4:]:z[s] for s in z.files if s.startswith(f'{k:03d}_')}
            l=m.replay(obs,'local')
            rows.append(m.canonical(np.c_[l['tracks'],l['contacts']]).tolist())
            assert rows[-1]==m.canonical(obs['truth']).tolist()
    return rows
assert archive==compute()
assert sum([884,3094,4760,4250,2380,833,168,15])==16384
print("13 reconstructed maps of 421 fields agree with the embedded permutations and scorer.")
if not args.browser:raise SystemExit
from playwright.sync_api import sync_playwright
with sync_playwright() as pl:
    b=pl.chromium.launch(executable_path=args.browser,headless=True)
    for width in [320,390,600,900,1200]:
        pg=b.new_page(viewport={'width':width,'height':970})
        errors=[]
        pg.on('pageerror',lambda e:errors.append(str(e)))
        pg.on('request',lambda r:None if r.url.startswith('file:') else errors.append(r.url))
        pg.goto(p.as_uri())
        def tx(i):return pg.locator('#'+i).inner_text()
        def check():
            assert pg.evaluate('document.documentElement.scrollWidth')<=width
            assert not errors,errors
        check()
        for k,row in enumerate(archive):
            pg.select_option('#layout',str(k))
            assert pg.locator('#map rect').count()==421
            for j in (0,20,21,177,420):
                pg.locator('#field').fill(str(row[j]))
                assert tx('hot')==('Data bit '+str(j+1) if j<21 else 'Track %d · round %d'%((j-21)//20+1,(j-21)%20+1))
            check()
        pg.click('#t1')
        for j,x,s in [(0,math.pi,1),(-1,2.012134338,.1053674405),(1,4.952588238,.0021066220)]:
            pg.select_option('#tail',str(j))
            assert abs(float(tx('xt'))-x)<.0000051
            assert abs(float(tx('ready')[:-1])-s*100)<.00051
            assert abs(float(tx('won')[:-1])-s*71.36)<.00051
            pg.locator('#z').press('Home')
            assert tx('ready')=='0.000%'
            pg.click('#mid')
            check()
        print(width,'px: all maps, selected fields, three curves and reset passed.')
        pg.close()
    b.close()
