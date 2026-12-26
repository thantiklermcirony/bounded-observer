"""R229 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':6}
for name,count in reports.items():lean_report(name,name+'229',count)
assert sum(reports.values())==6
print(len(expected.splitlines()),"files matched. 6 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('law','action','certificate','twist','curvature','ripple','quantum'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled229-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

if not opt.portable:
    import json
    embedded=json.loads(read("index.html").split('id="data">')[1].split('</script>')[0])
    r=sp.run([sys.executable,'-B','offset.py','--plot'],cwd=root,stdout=sp.PIPE,
             stderr=sp.STDOUT,encoding='utf8')
    if r.returncode:raise RuntimeError(r.stdout)
    parts=r.stdout.strip().splitlines()
    assert '\n'.join(parts[:-1])==read('offset.txt').strip()
    assert json.loads(parts[-1])==embedded
    print('offset.txt and all matrix polynomials matched.',flush=True)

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
              const sel=x=>document.getElementById(x),txt=x=>sel(x).textContent;
              let vals=[];
              function check(x) {
                let v=[];
                for(let j=0;j<100;j++){
                  sel('c'+j).click();
                  v.push(+txt('detail').split(' = ')[1]);
                }
                vals.push([x,txt('rank'),txt('minor'),+txt('pv'),v,document.documentElement.scrollWidth,
                  txt('probe').includes('restored')]);
              }
              for(let i=0;i<=400;i+=20){
                  sel('s').value=i;sel('s').dispatchEvent(new Event('input'));
                  check(i/100)
              }
              for(let m of ['flat','first','second','ref']){
                  sel(m).click();check(m);
              }
              return vals;
            }""")
            for key,rank,minor,pv,vals,w,moved in out:
                loss=key in ('first','second')
                x={'flat':0,'first':.714131116549412,'ref':1,'second':3.44985500276206}.get(key,key)
                assert rank==('9 / 10' if loss else '10 / 10' if x else '4 / 10')
                assert moved==loss and minor==('Passes' if x else 'Fails')
                assert w<=width and abs(pv-48*x)<.000051,(w,width,pv,x)
                for k,shown in enumerate(vals):
                    q=embedded['center'][k//10][k%10]
                    v=sum(c*x**p for p,c in enumerate(q))
                    assert abs(v-shown)<1.e-7*max(1,abs(v)),(k,v,shown)
            assert not errors,errors
            print("Browser",width,"px.",len(out)*100,"entries, all rank and position checks passed.")
            page.close()
        browser.close()
print("R229 replay complete.")
