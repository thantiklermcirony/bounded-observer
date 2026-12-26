"""R228 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':16}
for name,count in reports.items():lean_report(name,name+'228',count)
assert sum(reports.values())==16
print(len(expected.splitlines()),"files matched. 16 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('coupled','count','gravity','recoil','modes','labels','bench','certify'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled228-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

if not opt.portable:
    import json
    import numpy as np
    import bench
    embedded=json.loads(read("index.html").split('id="records">')[1].split('</script>')[0])
    fresh=bench.data()
    for key in ('path','tie'):
        np.testing.assert_allclose(embedded[key],fresh[key],atol=2.e-9,rtol=0)
    print("Both 41-angle curves and the between-step alias matched.")
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':820})
            errors=[]
            page.on('pageerror',lambda exc:errors.append(str(exc)))
            page.goto((root/'index.html').as_uri())
            out=page.evaluate("""()=>{
              const sel=x=>document.getElementById(x), txt=x=>sel(x).textContent;
              const change=(x,v)=>{sel(x).value=v;sel(x).dispatchEvent(new Event('input'))};
              let vals=[],hits=[];
              sel('match').click();
              for(let j of [1,2,0]){sel('m'+j).click();hits.push([txt('ev'),txt('fv'),txt('gap')])}
              sel('reset').click();
              for(let j of [0,1,2]){
                sel('m'+j).click();
                for(let i=-20;i<=20;i++){
                  change('a',i);change('b',-i);
                  let n=1+(i+20)*37;
                  change('n',n);
                  vals.push([j,i,n,+txt('ev'),+txt('fv'),parseFloat(txt('ea')),parseFloat(txt('fa')),
                    document.documentElement.scrollWidth])
                }
              }
              sel('restore').click();
              return [hits,vals,txt('no')];
            }""")
            hits,vals,restored=out
            assert restored=='768' and hits[0][2]=='0 at the match'
            for (a,b,txt),j in zip(hits,(1,2,0)):
                assert abs(float(b)-embedded['tie'][j])<5.1e-8
                assert abs(float(a)-embedded['path'][0][20][j])<5.1e-8
            for j,i,n,e,f,ea,fa,w in vals:
                assert w<=width,(w,width)
                cases=embedded['path']
                for k,idx,x,y in [(0,i+20,e,ea),(1,20-i,f,fa)]:
                    assert abs(x-cases[k][idx][j])<5.1e-8
                    p=np.sin((cases[k][idx][0]-.97)/2)**2
                    miss=(1-p)**(n-1)*(1+(n-1)*p)
                    assert abs(y-100*(1-miss if k else miss))<.000501
            assert not errors,errors
            print("Browser",width,"px.",len(vals),"settings and three matched-pair comparisons passed.")
            page.close()
        browser.close()
print("R228 replay complete.")
