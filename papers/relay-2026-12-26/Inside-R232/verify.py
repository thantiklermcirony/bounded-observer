"""R232 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':14}
for name,count in reports.items():lean_report(name,name+'232',count)
assert sum(reports.values())==14
print(len(expected.splitlines()),"files matched. 14 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('certificate','readout','blind','paired','kinetic','quantum','budget'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled232-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

def plot_data():
    from fractions import Fraction as F
    cert=read('certificate.txt').splitlines()
    floors=list(map(float,map(F,cert[6].split()[-2:])))
    marks,upper,k,counts=zip(*[list(map(int,r.split()[:4])) for r in read('readout.txt').splitlines()[1:5]])
    assert sum(counts)==75
    return dict(marks=list(marks),upper=list(upper),k=list(k),floors=floors,gap=float(read("blind.txt").splitlines()[3].split()[-1]))
import json
embedded=json.loads(read('index.html').split('id="data" type="application/json">')[1].split('</script>')[0])
assert embedded==plot_data()
print("Figure constants match the saved calculations.")
if opt.browser:
    import math
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':860})
            errors=[]
            page.on('pageerror',lambda exc:errors.append(str(exc)))
            page.goto((root/'index.html').as_uri())
            output=page.evaluate("""()=>{
              const q=id=>document.getElementById(id), txt=id=>q(id).textContent;
              const w=()=>document.documentElement.scrollWidth;
              let slopes=[],banks=[];
              for (let i=-100;i<=100;i++){
                q('stress').value=i;q('stress').dispatchEvent(new Event('input'));
                slopes.push([i,+txt('low'),+txt('high'),w()]);
              }
              for (let mark=0;mark<4;mark++){
                q('mark').selectedIndex=mark;q('mark').dispatchEvent(new Event('change'));
                for (const item of ['one','lim','three','fake',0.1,1.0001,1.02,1.0325,2.6,12.345,56,0]){
                  if(typeof item==='string')q(item).click();
                  else {q('M').value=item;q('M').dispatchEvent(new Event('input'))}
                  banks.push([mark,+q('M').value,+q('bank').dataset.p,q('rings').children.length,
                     q('note').dataset.warn,w(),txt('single'),txt('bank')])
                }
              }
              return {slopes,banks,contrast:txt('contrast')};
            }""")
            assert len(output['slopes'])==201 and len(output['banks'])==48
            assert output['contrast']=="0.10888%"
            for i,low,high,w in output['slopes']:
                assert w<=width
                for j,sign,v in [(0,1,low),(1,-1,high)]:
                    pts=[]
                    for s,m in zip([-1,1,-1,1],embedded["marks"]):
                        M=1+s*i/3200
                        x=m*M
                        pts.append((x,sign*((x+x*x/576)**.75/M**1.5)+4/3*x**(-.25)))
                    (x,a),(y,b),(z,c)=pts[j:j+3]
                    assert abs(v-(b-((z-y)*a+(y-x)*c)/(z-x)))<.0000051
                    assert v>embedded['floors'][j]
            for j,v,p,n,warn,w,one,bank in output['banks']:
                k=embedded['k'][j]
                assert w<=width
                if v==0:
                    assert n==0 and warn=='true' and one==bank=='—'
                    continue
                val=math.prod(math.cos(math.pi*2**i*(v-1)/2)**2 for i in range(-k,9))
                assert abs(val-p)<1.e-10 and n==k+9
                assert (warn=='true')==(v>embedded['upper'][j])
                if v==3:assert one=='100.0000%' and bank=='0.0000%'
                if v==2**(k+1)+1:assert bank=='100.0000%'
            assert not errors,errors
            print("Browser",width,"px. 201 chord and 48 register cases passed.",flush=True)
            page.close()
        browser.close()
print("R232 replay complete.")
