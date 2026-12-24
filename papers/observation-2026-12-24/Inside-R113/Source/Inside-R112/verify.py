"""R112 offline replay. No access to earlier working directories is needed."""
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
src=read('Bridge.lean')
assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',src)
log=read('Bridge-log.txt').strip().splitlines()
names=re.findall('(?m)^#print axioms (.*)$',src)
assert len(log)==len(names)==13
assert ['BO112.'+k for k in re.findall('(?m)^theorem (\\w+)',src)]==names
for line,n in zip(log,names):
    assert line.startswith("'"+n+"' ")
    if line.endswith('does not depend on any axioms'):continue
    deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
    assert set(deps)<={'propext','Classical.choice','Quot.sound'}
print(len(expected.splitlines()),'files matched. 13 saved dependency reports. Local Markdown links checked.',flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Equations','Single','Receiver'):
        run([sys.executable,'-B',name+'/check.py'],name+'/results.txt')
    for name in ('Meter/cert','Meter/inverse','Meter/replay'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:run(['lean','-j4','-DwarningAsError=true','Bridge.lean'],'Bridge-log.txt')
if opt.browser:
    from Meter.replay import evolve,obs,contrast,logc,pi
    sols=[evolve(eta=i) for i in (0,12)]
    contrasts=list(map(contrast,sols))
    settings=[(i,j) for i in (0.,3.,6.,9.,12.) for j in (-.00005,0.,.00005)]
    ref=[evolve(eta=i,xi=j,final=.24) for i,j in settings]
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=browser.new_page(viewport={'width':w,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).inner_text()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=w
            ok()
            def links(here):
                for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                    dest=(here/f).resolve()
                    assert dest.is_file() and dest.is_relative_to(root)
            links(root)
            for t in (.555,.5561,.56,.5632,.565):
                page.locator('#clock').fill(str(t))
                for shift in (-.003,0,.0027,.003):
                    page.locator('#shift').fill(str(shift))
                    a,b=[obs(sol,t,y=pi/10+shift) for sol in sols]
                    for offset in (-.0004,0,.0004):
                        page.locator('#offset').fill(str(offset))
                        for key,target in [('raw0',a),('raw12',b),('read0',a+offset),('read12',b+offset),
                            ('margin',min(a+offset-.0103,.0103-b-offset)),('contrast0',contrasts[0]),('contrast12',contrasts[1])]:
                            assert abs(float(value(key))-target)<1.1e-8,(key,value(key),target)
                        assert value('answer')=='One above, one below'
                        ok()
            for btn in ('early','late','low','reset'):
                page.click('#'+btn)
                ok()
            page.goto((root/'Meter/index.html').as_uri())
            links(root/'Meter')
            ok()
            for (eta,xi),model in zip(settings,ref):
                v=page.evaluate('([e,s])=>r112Inverse.sample(e,s)',[eta,xi])
                for k,t in [('early',.10),('late',.24)]:
                    assert abs(v[k]-logc(model,t))<2e-11,(k,v[k],logc(model,t))
            twin=page.evaluate("r112Inverse.twin")
            assert abs(twin-.00003427810)<1e-10
            for btn in ('fitEarly','fitLate','target','zero'):
                page.click('#'+btn)
                ok()
            page.close()
        browser.close()
        print('Both pages at 4 widths, 240 field settings and 60 ruler settings, controls and links passed.')
print('PASS')
