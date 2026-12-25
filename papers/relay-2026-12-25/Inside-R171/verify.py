"""R171 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('RestTest', 'RestTest', 6)
lean_report('Gate', 'Gate', 4)
lean_report('Moves', 'Moves', 4)
lean_report('Wave', 'Wave', 4)
lean_report('Quanta', 'Quanta', 6)
lean_report('Modes', 'Modes', 2)
print(len(expected.splitlines()),"files matched. 26 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('transfer', 'fock', 'standing', 'cavity', 'spectral', 'whole', 'rank', 'stress'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled171-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('RestTest','Gate','Moves','Wave','Quanta','Modes'):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
if opt.browser:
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

            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                if f.startswith('https:'): assert f=='https://arxiv.org/pdf/1211.2228#page=2'
                else: assert (root/f).is_file() and (root/f).resolve().is_relative_to(root)
            rows=page.evaluate('''() => {
              const rows=[], el=k=>document.getElementById(k);
              for(const [id,n,a,b] of [['budget',100,'energy','bound'],['lost',2000,'ppm','change']]){
                for(let i=0;i<=n;i++){
                  el(id).value=i;el(id).dispatchEvent(new Event('input'));
                  rows.push([id,i,+el(a).dataset.value,+el(b).dataset.value,document.documentElement.scrollWidth]);
                }
              }
              return rows;
            }''')
            assert len(rows)==2102
            import math
            for mode,i,a,b,width in rows:
                assert width<=w
                if mode=='budget':
                    assert abs(a-52*i/27)<1e-10
                    f=math.cos(math.asin(math.sqrt(16/27))-math.asin(math.sqrt(a/325)))**2
                    assert abs(b-f)<1e-10
                else:
                    assert abs(a-i/100)<1e-10
                    ref=(2*9274700-11*325/27)*(1-i/1e8)-(2*9274700-325)
                    assert abs(b-ref)<1e-7
            page.click('#full')
            assert value('bound')=='100.000%'
            page.click('#empty')
            assert value('energy')=='0.00 kHz'
            page.click('#perfect')
            assert value('ppm')=='0.00'
            page.click('#balance')
            assert value('change').startswith('+')
            page.press('#lost','ArrowRight')
            assert value('change').startswith('-')
            ok()
            page.close()
        browser.close()
        print('101 budgets, 2001 loss settings, presets and keyboard at each of four widths. PASS.')
print('PASS')
