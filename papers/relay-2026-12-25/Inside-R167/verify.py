"""R167 offline replay. Lean mode requires the pinned One Law environment."""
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
lean_report('Balance', 'Balance', 6)
lean_report('Ledger', 'Ledger', 9)
lean_report('Rate', 'Rate', 6)
lean_report('Rotor', 'Rotor', 7)
lean_report('Internal', 'Internal', 7)
lean_report('Twin', 'Twin', 6)
lean_report('Edge', 'Edge', 5)
print(len(expected.splitlines()),"files matched. 46 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('rebuild', 'compare', 'twin', 'inverse', 'access', 'gravity', 'rotor', 'records', 'edge', 'route'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled167-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Balance','Ledger','Rate','Rotor','Internal','Twin','Edge'):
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

            rows=page.evaluate('''() => {
              const result=[], el=k=>document.getElementById(k)
              for (const c of [0,.05,.25,.5,.75,.95,1])
                for (const v of [0,.2,.5,2/3,1])
                  for (const a of [0,.1,.8,1]){
                    el('c').value=c;el('v').value=v;el('a').value=a;
                    el('a').dispatchEvent(new Event('input'));
                    const keys=['lawA','lawB','reference','gap','minGap','d','weight0','weightC','weight1'];
                    result.push([c,v,a,...keys.map(k=>Number(el(k).dataset.value))]);
                  }
              return result;
            }''')
            for c,v,a,*scores in rows:
                x=(1-a)/2+a*c
                d=(1-v)*c*(1-c)
                y=(1-a)/2+a*d
                actual=[x,y,x,x-y,a*c*c,d,v*(1-c),1-v,v*c]
                assert all(abs(p-q)<1e-10 for p,q in zip(actual,scores))
            assert len(rows)==140
            page.click('#reset')
            def num(k):return float(page.locator('#'+k).get_attribute('data-value'))
            assert abs(num('lawA')-.5)<1e-10 and abs(num('lawB')-1/6)<1e-10
            page.press('#c','ArrowRight')
            assert abs(float(page.input_value('#c'))-.51)<1e-10
            page.click('summary')
            ok()
            page.close()
        browser.close()
        print('140 combinations, keyboard, reset and expansion at each of four widths. PASS.')
print('PASS')
