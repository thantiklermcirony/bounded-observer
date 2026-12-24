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
def rows(s,text):return re.findall(s,text)
e=get(here.parent/'Evidence/results.txt')
g=get(here.parent/'Game/results.txt')
items=rows(r'\d{3} D2 ([\d.]+) three-label error ([\d.]+)',e)
scores=rows(r'chosen game  early ([\d.]+) late ([\d.]+)',g)
cl=rows(r'classical chosen early = late ([\d.]+)',g)
assert len(items)==len(scores)==len(cl)==len(archive)==3
for j,(d,f,x,y,c) in enumerate(archive):
    assert [d,f,x,y,c]==list(map(float,items[j]+scores[j]+(cl[j],)))
D=.5+math.hypot(45,36)/250
assert (D+.68)/2<.712<(2*D+.68)/3
assert all(f<.0125<d for d,f,*_ in archive)
print('Three archive tables, model scores and resource threshold passed.')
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
        assert tx('bias')=='0.88235' and tx('undo')=='0.60000'
        pg.select_option('#mode','copy')
        assert tx('bias')=='0.60000'
        pg.select_option('#mode','fresh')
        pg.locator('#u').press('Home')
        assert tx('bias')=='0.60000'
        pg.click('#t1')
        assert tx('late')=='71.367%'
        check()
        for l in range(1,13):
            pg.locator('#L').fill(str(l))
            assert abs(float(tx('late').strip('%'))-100*(D*(l-1)+.68)/l)<.00051
        for k in ['keep','parity','ideal']:
            pg.select_option('#rule',k)
            assert tx('late')==('68.000%' if k=='keep' else '73.051%')
            check()
        pg.click('#t2')
        for j in range(3):
            pg.select_option('#layout',str(j))
            assert abs(float(tx('gap').split()[0])-100*(archive[j][3]-archive[j][2]))<.00051
            check()
        print(width,'px: update, 12 levels, return, parity, free choice and 3 layouts passed.')
        pg.close()
    b.close()
