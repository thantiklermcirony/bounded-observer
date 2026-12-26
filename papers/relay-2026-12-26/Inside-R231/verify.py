"""R231 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':10}
for name,count in reports.items():lean_report(name,name+'231',count)
assert sum(reports.values())==10
print(len(expected.splitlines()),"files matched. 10 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('stream','certificate','sector','physical','device','dust','fall','weak'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled231-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

def plot_data(result):
    from fractions import Fraction as F
    s=result.splitlines()
    rec=F(s[1].split()[0])
    L,R,G,base,rest,total=map(F,s[4].split())
    assert L==0 and G-rec==F(7,8)
    for i in (3,4,5):
        q,r,g,j,h,t=map(F,s[i].split())
        assert r==R and g==G and j==base+2*q and h==g-rec+j/100 and h+rec==t
    return dict(rec=float(rec),dust=float(G-rec),base=float(base))
if not opt.portable:
    import json
    embedded=json.loads(read("index.html").split('id="data" type="application/json">')[1].split('</script>')[0])
    assert plot_data(read("device.txt"))==embedded
    print('Figure constants and three exact event tests matched.',flush=True)

if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':860})
            errors=[]
            page.on('pageerror',lambda exc:errors.append(str(exc)))
            page.goto((root/'index.html').as_uri())
            out=page.evaluate("""()=>{
              const el=x=>document.getElementById(x),txt=x=>el(x).textContent;
              let vals=[];
              function sample(){
                const dot=el('chart').querySelector('circle')
                vals.push([+txt('lv'),+txt('bv'),+txt('total'),+txt('rec'),+txt('res'),
                  txt('status').startsWith('Fails'),txt('ends').startsWith('Both'),
                  document.documentElement.scrollWidth,+dot.getAttribute('cx'),+dot.getAttribute('cy')]);
              }
              for(const id of ['ref','test','small','flip']){el(id).click();sample()}
              for(let l=-100;l<=100;l+=10){
                el('l').value=l;el('l').dispatchEvent(new Event('input'))
                for(const b of [-.015,-.01,-.0045,-.0044,0,.0043,.0044,.01,.015]){
                  el('b').value=b;el('b').dispatchEvent(new Event('input'));sample()
                }
              }
              return vals;
            }""")
            assert len(out)==193 and [r[:2] for r in out[:4]]==[[-100,0],[-100,.01],[-100,.004],[100,-.01]]
            for L,b,total,rec,left,failed,both,w,x,y in out:
                f=lambda q:7/8+b*(2*q-19218227/8388608)
                assert abs(f(L)-left)<.00000051 and abs(total-f(L)-495/2048)<.00000051
                assert abs(rec-495/2048)<.00000051 and failed==(f(L)<0)
                assert both==(min(f(-100),f(100))>=0) and w<=width
                assert abs(x-64-2.25*(L+100))<1.e-9 and abs(y-149+33*f(L))<1.e-9
            assert not errors,errors
            print("Browser",width,"px. 193 slider and preset cases passed.")
            page.close()
        browser.close()
print("R231 replay complete.")
