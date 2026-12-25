"""R172 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Flight', 'Flight', 6)
lean_report('Moment', 'Moment', 5)
lean_report('Law', 'Law', 5)
lean_report('RecordLaw', 'RecordLaw', 5)
lean_report('Arrival', 'Arrival', 3)
print(len(expected.splitlines()),"files matched. 24 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('chain', 'loop', 'tolerance', 'separate', 'packet', 'resolution'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled172-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Flight','Moment','Law','RecordLaw','Arrival'):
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
              for(let d=1;d<=24;d++){
                el('steps').value=d;el('steps').dispatchEvent(new Event('input'));
                for(let t of (d==6 ? Array.from({length:201},(_,i)=>i) : [0,1,13,49,50,75,90,99,100,127,150,192,200])){
                  el('time').value=t;el('time').dispatchEvent(new Event('input'));
                  const bars=Array.from(document.querySelectorAll('rect[data-p]'),b=>+b.dataset.p);
                  rows.push([d,t,+el('chance').dataset.p,bars,document.documentElement.scrollWidth]);
                }
              }
              return rows;
            }''')
            assert len(rows)==500
            import math
            for d,t,p,bars,width in rows:
                assert width<=w and len(bars)==d+1
                a=math.pi*t/200
                assert abs(p-math.sin(a)**(2*d))<1e-13
                assert abs(sum(bars)-1)<1e-13
                for i,q in enumerate(bars):
                    assert abs(q-math.comb(d,i)*math.sin(a)**(2*i)*math.cos(a)**(2*(d-i)))<1e-13
            for t in (100,0,50,200,90):
                page.click(f'button[data-t="{t}"]')
                assert value('t')==f'{t/100:.2f} T'
            page.press('#time','ArrowRight')
            assert value('t')=='0.91 T'
            page.press('#steps','ArrowLeft')
            assert value('n')=='23'
            ok()
            page.close()
        browser.close()
        print('500 settings, all layers, presets and keyboard at each of four widths. PASS.')
print('PASS')
