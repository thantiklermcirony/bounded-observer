"""R230 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':7}
for name,count in reports.items():lean_report(name,name+'230',count)
assert sum(reports.values())==7
print(len(expected.splitlines()),"files matched. 7 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('patch','action','certificate','shape','twist','example','record'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled230-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

def plot_data(s):
    rows=s.splitlines()
    return {key:[[float(x) for x in row.split()] for row in group] for key,group in
            [('main',rows[2:9]),('odd',rows[-4:])]}
if not opt.portable:
    import json
    embedded=json.loads(read("index.html").split('id="data">')[1].split('</script>')[0])
    assert plot_data(read("example.txt"))==embedded
    print('All chart samples match the saved integrations.',flush=True)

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
              const el=x=>document.getElementById(x),txt=x=>el(x).textContent;
              let vals=[],samples=[];
              for(let i=0;i<7;i++){
                  el('s').value=i;el('s').dispatchEvent(new Event('input'));
                  vals.push([txt('freq'),+txt('clock'),+txt('space'),+txt('ratio'),
                   document.documentElement.scrollWidth,el('chart').querySelectorAll('polyline').length])
              }
              for(const node of el('modes').children) {
                  node.click();
                  samples.push([+node.value,txt('sample'),document.documentElement.scrollWidth,
                   el('markers').querySelectorAll('circle').length]);
              }
              return [vals,samples];
            }""")
            assert len(out[0])==7 and len(out[1])==5
            for got,r in zip(out[0],embedded['main']):
                n,m,v,s,w,k=got
                assert int(n.replace(',',''))==r[0] and abs(m-r[1])<=.0000051
                assert abs(v*r[0]**3/r[4]-1)<.00051 and abs(s-r[2])<.000000051
                assert w<=width and k==2
            for (n,m,w,k),r in zip(out[1][:-1],embedded['odd']):
                assert n==r[0] and abs(float(m)-r[1])<.00000051
                assert w<=width and k==4
            n,m,w,k=out[1][-1]
            assert (n,m,k)==(65536,"Sign reversal",5) and w<=width
            assert not errors,errors
            print("Browser",width,"px. All seven runs and five marker settings passed.")
            page.close()
        browser.close()
print("R230 replay complete.")
