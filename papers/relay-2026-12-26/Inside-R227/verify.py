"""R227 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Recorder':27}
for name,count in reports.items():lean_report(name,name+'227',count)
assert sum(reports.values())==27
print(len(expected.splitlines()),"files matched. 27 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('coupled','memory','windows','pointers','rates','fluid','gas','probes'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled227-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

if not opt.portable:
    import json,runpy
    import numpy as np
    embedded=json.loads(read("index.html").split('id="records">')[1].split('</script>')[0])
    cp=runpy.run_path(str(root/'coupled.py'))
    sol=cp['evolve']()
    for noise in (0,1):
        for wide in (0,1):
            for n in (16,32,64,128,256):
                key=f"{noise}-{wide}-{n}"
                try:
                    rows=cp['evaluate'](sol,n,1.e-9*noise,series=True,wide=wide)
                    np.testing.assert_allclose(embedded['curves'][key],rows,atol=2.e-7,rtol=0)
                except cp['NonPositive'] as e:
                    assert key=='1-0-256' and abs(e.args[0]-embedded['curves'][key])<2.e-6
    mem=runpy.run_path(str(root/'memory.py'))['run'](1,10000)[-1][3:6]
    np.testing.assert_allclose(embedded['pointer'],mem,atol=2.e-8,rtol=0)
    print('All embedded curves, failed reconstruction and pointer state matched.')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':820})
            errors=[]
            page.on('pageerror',lambda exc:errors.append(str(exc)))
            page.goto((root/'index.html').as_uri())
            page.locator('#fail').click()
            assert page.locator('#found').inner_text()=='Rejected'
            page.locator('#fix').click()
            assert abs(float(page.locator('#found').inner_text())-1.24730)<.00001
            data=page.evaluate("""()=>{
              let states=[];
              const at=x=>document.getElementById(x);
              for(const ns of ['ideal','disturb'])for(const ws of ['near','wide'])
               for(const which of ['clock','space'])for(let j=4;j<=8;j++){
                at(ns).click();at(ws).click();at(which).click();at('step').value=j;
                at('step').dispatchEvent(new Event('input'));
                states.push([ns=='disturb'?1:0,ws=='wide'?1:0,which=='clock'?1:3,2**j,
                at('truth').textContent,at('found').textContent,at('error').textContent,
                document.documentElement.scrollWidth]);
              }
              let speed=[];
              for(let i=0;i<=100;i++){
                at('offset').value=i;at('offset').dispatchEvent(new Event('input'));
                speed.push([+at('soundA').textContent,+at('soundB').textContent]);
              }
              return [states,speed];
            }""")
            for ns,ws,k,n,t,r,err,w in data[0]:
                assert w<=width,(width,w)
                case=embedded['curves'][f'{ns}-{ws}-{n}']
                if isinstance(case,float):
                    assert r=='Rejected'
                    continue
                assert abs(float(t)-case[-1][k])<.00000051
                assert abs(float(r)-case[-1][k+1])<.00000051
                assert abs(float(err)-max(abs(y[k]-y[k+1]) for y in case))<.000000051
            _,m,b=mem
            energy=10*m+b
            for i,readings in enumerate(data[1]):
                for c,v in zip((0.,i/400),readings):
                    assert abs(4*(b-c*m)/(3*(3*energy+b-c*m))-v)<.00000051
            assert not errors,errors
            print("Browser",width,"px. 40 geometry settings and 101 sound comparisons passed.")
            page.close()
        browser.close()
print('R227 replay complete.')
