"""R133 offline replay. No access to earlier working directories is needed."""
import argparse,hashlib,os,re,subprocess as sp,sys
from pathlib import Path
root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--portable',action='store_true')
args.add_argument('--lean',action='store_true')
args.add_argument('--browser')
opt=args.parse_args()
if not __debug__ or opt.portable and (opt.lean or opt.browser):
    raise RuntimeError('Assertions required. Use --portable alone.')
def read(p):return (root/p).read_text(encoding='utf8')
expected=read('SHA256SUMS.txt')
actual=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n'
  for p in sorted(root.rglob('*'),key=lambda p:p.relative_to(root).as_posix())
  if p.is_file() and p!=root/'SHA256SUMS.txt' and '__pycache__' not in p.parts)
assert expected==actual
for p in root.rglob('*.md'):
    for url in re.findall(r'\]\(([^ )]+)\)',read(p)):
        if not url.startswith(('https:', '#')):
            target=(p.parent/url.split('#')[0]).resolve()
            assert target.is_file() and target.is_relative_to(root),url
    assert all(line.count('$')%2==0 and line.strip()!='$' for line in read(p).splitlines())
    assert read(p).count('$$')%2==0
def lean_report(base,ns,n):
    src=read(base+'.lean')
    assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',src)
    lines=read(base+'-log.txt').strip().splitlines()
    names=[k if '.' in k else ns+'.'+k for k in re.findall('(?m)^#print axioms (.*)$',src)]
    assert len(lines)==len(names)==n
    assert [ns+'.'+k for k in re.findall(r'(?m)^theorem (\w+)',src)]==names
    for line,name in zip(lines,names):
        assert line.startswith("'"+name+"' ")
        if line.endswith('does not depend on any axioms'):continue
        deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
        assert set(deps)<={'propext','Classical.choice','Quot.sound'}
lean_report('Bridge/Bridge', 'Bridge', 11)
lean_report('Swap/Swap', 'Swap', 17)
lean_report('Floor/Floor', 'Floor', 11)
lean_report('Clock/Clock', 'Clock', 20)
lean_report('Blind/Blind', 'Blind', 24)
lean_report('Composition/Composition', 'Composition', 15)
lean_report('Writer/Writer', 'Writer', 13)
lean_report('Echo/Echo', 'Echo', 7)
print(len(expected.splitlines()),"files matched. 118 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Bridge/check', 'Swap/check', 'Floor/check', 'Clock/check', 'Blind/check', 'Composition/check', 'Writer/check', 'Echo/check', 'Timing/check', 'Return/check', 'Return/first'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Bridge/Bridge', 'Swap/Swap', 'Floor/Floor', 'Clock/Clock', 'Blind/Blind', 'Composition/Composition', 'Writer/Writer', 'Echo/Echo'):
        run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')
if opt.browser:
    import json
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=browser.new_page(viewport={'width':w,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).text_content()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=w
            ok()
            def links(here):
                for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                    if f.startswith('https://'): continue
                    if f.startswith('#'):
                        assert page.locator(f).count()==1
                        continue
                    dest=(here/f).resolve()
                    assert dest.is_file() and dest.is_relative_to(root)
            links(root)


            from math import cos,pi,sqrt,log
            for i,m in enumerate((1,2,4)):
                page.locator('#waves button').nth(i).click()
                for step in (1,1.25,2.155,3.75,4):
                    page.locator('#position').fill(str(step))
                    expected=1+(cos(2*pi*m*step)-cos(4*pi*m*step))/4
                    assert abs(float(value('bend'))-expected)<=.000501
                    ok()
                page.click('#whole')
                assert value('bend')=='1.000'
                page.click('#between')
                assert value('bend')=='0.500'
            for i in range(3):
                page.locator('#models button').nth(i).click()
                assert abs(float(value('momentum')) - (log(2)/log(1.5) if i==1 else 1))<.0005
                assert float(value('energy')) == (1 if i==1 else .6)
                assert ('falsely' in value('blurb'))==(i==2)
                ok()
            for z in (0,.05,.14,.145,.18,.20,.35,.4):
                page.locator('#bonus').fill(str(z))
                u=7*z-1
                assert abs(float(value('left')[:-1])-(50+50*u/(4+abs(u))))<.00501
                assert ('costs less' in value('result'))==(z>1/7)
                for b in (.01,.05,.12,.4):
                    page.locator('#blur').fill(str(b))
                    fee=(2*b*(sqrt(1+b*b)-b)-z)/(1+2*b*b)
                    assert abs(float(value('fee'))-fee)<=.00000501
                    assert ('fails' in value('meaning'))==(fee<0)
                    ok()
            page.click('#simple')
            assert value('left')=='40.00%'
            page.click('#extra')
            assert value('right')=='45.45%'
            page.click('#sharpen')
            assert float(value('fee'))<0
            page.click('#soften')
            assert float(value('fee'))>0
            links(root)
            page.goto((root/'Return/index.html').as_uri())
            rows=json.loads((root/'Return/aggregate.json').read_text(encoding='utf8'))
            for condition in ['2','3']:
                page.select_option('#promise',condition)
                for i in range(5):
                    page.locator('#mentions').fill(str(i))
                    for k in range(1,5):
                        page.locator('#targets').fill(str(k))
                        labels=page.locator('#joint-rows b').all_text_contents()
                        for j,g in enumerate(['E3','E4']):
                            mat=rows[g+'-'+condition]['counts']
                            total=sum(map(sum,mat))
                            both=sum(sum(r[k:]) for r in mat[:i+1])
                            assert labels[j].startswith(f'{both} / {total} '),labels
                        ok()
            page.click('#reset-study')
            assert value('mentions-val')=='0' and value('targets-val')=='3'
            assert page.locator('#promise').input_value()=='3'
            assert '26 / 52' in value('joint-rows') and '4 / 51' in value('joint-rows')
            ok()

            links(root/'Return')
            page.close()
        browser.close()
        print('Four widths, all chart controls, three clock models, 32 charge and blur settings, 40 IDA settings, local links passed.')
print('PASS')
