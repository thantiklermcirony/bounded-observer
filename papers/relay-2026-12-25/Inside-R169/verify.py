"""R169 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Scatter', 'Scatter', 6)
lean_report('Shell', 'Shell', 4)
lean_report('Tangent', 'Tangent', 5)
lean_report('Joint', 'Joint', 3)
lean_report('Hand', 'Hand', 4)
print(len(expected.splitlines()),"files matched. 22 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('spread', 'cost', 'joint', 'hand', 'hybrid', 'clocks', 'envelope', 'glass', 'sky'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled169-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Scatter','Shell','Tangent','Joint','Hand'):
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
              const result=[], el=k=>document.getElementById(k);
              for(const [id,start,end,lo,hi] of [['tilt',-40,40,'geo','flat'],['wave',0,100,'low','high']]){
                for(let i=start;i<=end;i++){
                  el(id).value=i/10;el(id).dispatchEvent(new Event('input'));
                  result.push([id,i,+el(lo).dataset.value,+el(hi).dataset.value,document.documentElement.scrollWidth]);
                }
              }
              return result;
            }''')
            assert len(rows)==182
            for mode,i,a,b,width in rows:
                assert width<=w
                if mode=='tilt':
                    p=[1,i/10,3]
                    G=[[4,2,0],[2,4,2],[0,2,4]]
                    assert abs(a-sum(p[k]*p[l]*G[k][l] for k in range(3) for l in range(3)))<1e-10
                    assert abs(b-4*sum(x*x for x in p))<1e-10
                else:
                    assert abs(a-(50-i)/25)<1e-10 and abs(b-(50+i)/25)<1e-10
            page.click('[data-h="-2"]')
            assert (value("geo"),value("flat"))==("24","56")
            page.click('[data-h="0"]')
            assert value('decision')=='The predictions agree'
            page.press('#tilt','ArrowRight')
            assert abs(float(page.input_value('#tilt'))-.1)<1e-8
            page.click('#plot')
            assert abs(float(page.input_value('#tilt')))<1
            page.fill('#wave','5')
            assert value("low")=="0"
            page.press('#wave','ArrowRight')
            assert value('result')=='A negative cost appears'
            ok()
            page.close()
        browser.close()
        print('81 directions, 101 wave settings, keyboard, chart pointer and presets at each of four widths. PASS.')
print('PASS')
