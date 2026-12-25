"""R174 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Reassembly', 'Reassembly', 11)
lean_report('Holds', 'Holds', 5)
lean_report('Spectrum', 'Spectrum', 4)
lean_report('Slice', 'Slice', 5)
lean_report('Material', 'Material', 3)
print(len(expected.splitlines()),"files matched. 28 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('assembly', 'slice', 'readings', 'gauge', 'charge', 'spin'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled174-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Reassembly','Holds','Spectrum','Slice','Material'):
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
                assert (root/f).is_file() and (root/f).resolve().is_relative_to(root)
            rows=page.evaluate('''() => {
              const rows=[], el=k=>document.getElementById(k);
              const vals=[...Array.from({length:251},(_,i)=>[i+50,25,6]),
                          ...Array.from({length:401},(_,i)=>[245,i,4]),
                          ...Array.from({length:31},(_,i)=>[64,88,i])];
              for(const i of [50,100,200,300])for(const j of [0,25,100,400])for(const k of [0,30])vals.push([i,j,k]);
              for(let [i,j,k] of vals){
                el('speed').value=i;el('weight').value=j;el('support').value=k;
                el('weight').dispatchEvent(new Event('input'));
                rows.push([i,j,k,...JSON.parse(el('graph').dataset.values),
                   el('truth').textContent,el('seen').textContent,document.documentElement.scrollWidth,
                   ...Array.from(el('marks').querySelectorAll('circle'),e=>+e.getAttribute('cx'))]);
              }
              return rows;
            }''')
            assert len(rows)==715
            for i,j,k,d1,s1,t1,d2,s2,t2,a,b,width,*points in rows:
                assert width<=w and len(points)==4
                c=i/100
                for r,d,s,t,v in [(1,d1,s1,t1,a),(j/100,d2,s2,t2,b)]:
                    U=1+r*c+k
                    assert abs(s*U-8*c*r-4*k)<1e-12 and abs(t*U-1-(8-c)*c*r-4*k)<1e-12
                    assert abs(t-s-d)<1e-13 and abs(d-float(v))<.00050001
                    for x in (s,t):
                        assert abs(points.pop(0)-(40+x*60))<1e-12 and 0<=x<=8
            for button,res in [('count',('-1.000','-1.000')),('match',('0.000','0.000')),('hide',('-1.000','0.000'))]:
                page.click('#'+button)
                assert (value('truth'),value('seen'))==res
            page.press('#weight','ArrowRight')
            assert value('w')=='0.26' and value('seen')=='-0.026'
            page.press('#speed','ArrowLeft')
            assert value('c')=='1.99'
            page.press('#support','ArrowRight')
            assert value('m')=='1'
            ok()
            page.close()
        browser.close()
        print('715 settings, positions and readouts, presets and keyboard at each of four widths. PASS.')
print('PASS')
