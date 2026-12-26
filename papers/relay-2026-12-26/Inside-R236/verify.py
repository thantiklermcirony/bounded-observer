"""R236 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':20}
for name,count in reports.items():lean_report(name,name+'236',count)
assert sum(reports.values())==20
print(len(expected.splitlines()),"files matched. 20 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('exchange','return_test','reduction','constants','propagate'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled236-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


for link in re.findall(r'href="([^"]+)"',read("index.html")):
    assert (root/link).is_file() and (root/link).resolve().is_relative_to(root)
for p in root.glob("*.md"):
    cols=None
    for line in read(p).splitlines():
        if line.startswith('|'):
            if cols is None:cols=line.count('|')
            assert cols==line.count('|'),(p,line)
        else:cols=None
print("Local links match.",flush=True)
import json
data=json.loads(read("index.html").split('id="data">')[1].split('</script>')[0])
assert data==[[int(l.split()[0]),*map(float,l.split()[1:])] for l in read('propagate.txt').splitlines()[1:5]]
assert [row[0] for row in data]==[16,32,64,128]
print("Simulation data match.",flush=True)
if opt.browser:
    from math import pi,cos,sqrt
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':870})
            errors=[]
            page.on('pageerror',lambda exc:errors.append(str(exc)))
            page.goto((root/'index.html').as_uri())
            output=page.evaluate("""()=>{
              const q=id=>document.getElementById(id),txt=id=>q(id).textContent;
              const number=id=>+txt(id).replace(/[^0-9.]/g,'');
              const width=()=>document.documentElement.scrollWidth;
              let states=[],rows=[],presets=[],limits=[];
              for(const id of ['shape','mix','matter','lost']){
                q(id).click();presets.push([number('prob'),number('r'),number('v')])
              }
              for(const r of [0,1,13,25,50,75,90,99,100])for(const v of [0,25,60,100])
                for(const t of [100,110,125,150,175,190,199,200]){
                    q('time').value=t;q('share').value=r;q('visibility').value=v;
                    q('time').dispatchEvent(new Event('input'));
                    states.push([r,v,t,number('prob'),parseFloat(q('bar').style.width),width()])
                }
              for(const b of q('cases').children){
                 b.click();rows.push([+b.dataset.n,number('worst'),
                    Array.from(q('series').querySelectorAll('b')).map(e=>parseFloat(e.textContent)),width()])
              }
              for(let j=12;j<=24;j++){
                q('bits').value=j;q('bits').dispatchEvent(new Event('input'));
                limits.push([j,number('n'),number('resources'),number('port'),number('rest'),width()])
              }
              return {states,rows,presets,limits}
            }""")
            assert output['presets']==[[0,0,100],[50,50,100],[100,100,100],[50,100,0]]
            assert len(output['states'])==288 and len(output['rows'])==4 and len(output['limits'])==13
            for r,v,t,y,z,px in output['states']:
                expected=50-v/2*cos(2*pi*r/100*(1-100/t))
                assert px<=width and abs(expected-y)<.00501 and abs(expected-z)<.0001
            for (n,worst,values,px),row in zip(output['rows'],data):
                assert px<=width and n==row[0] and abs(worst-100*row[4])<.00501
                assert len(values)==3 and all(abs(a-100*b)<.00501 for a,b in zip(values,row[1:4]))
            for j,n,action,port,rest,px in output['limits']:
                assert px<=width and n==2**j and action==n**2
                assert 0<=port-100*2809/(4*n)<.00101 and 0<=rest-100*53/(2*sqrt(n))<.00101
            assert not errors,errors
            print("Browser",width,"px. 288 phase cases, 4 simulations, 13 bounds and 4 presets passed.",flush=True)
            page.close()
        browser.close()
print("R236 replay complete.")
