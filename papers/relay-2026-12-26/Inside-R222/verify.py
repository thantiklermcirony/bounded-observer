"""R222 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Balance':19}
for name,count in reports.items():lean_report(name,name+'222',count)
assert sum(reports.values())==19
print(len(expected.splitlines()),"files matched. 19 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('motion','clock','recoil','patch','loops','pair','echo','ceiling','ticks'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled222-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')



if opt.browser:
    from playwright.sync_api import sync_playwright
    import math
    data=read('recoil.txt')
    values={}
    for line in data.splitlines():
        if line.startswith('extra'):
            a=line.split()
            values[int(a[1]),round(-math.log10(float(a[3])))]=list(map(float,(a[5],a[7],a[9],a[13])))
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':950})
            errors=[]
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def set_slider(id,value):
                page.locator('#'+id).evaluate("(node,v)=>{node.value=v;node.dispatchEvent(new Event('input'))}",value)
            for j,name in enumerate(('simple','extra')):
                page.locator('#'+name).click()
                assert page.locator('#'+name).get_attribute('aria-pressed')=='true'
                for d in (2,4,6):
                    set_slider('delta',d)
                    for k,mode in enumerate(('none','one','half','signed')):
                        page.locator('#recoil').select_option(mode)
                        c=float(page.locator('#joint').inner_text())
                        assert abs(c-values[j,d][k])<6e-6,(name,d,k,c,values[j,d])
                        assert page.locator('#rings text').count()==4
                        assert page.evaluate('document.documentElement.scrollWidth')<=width
            for n in (2,8,16,64):
                set_slider('N',n)
                p=math.sin(math.pi/(4*n))**4/(2*n)
                assert abs(float(page.locator('#passive').inner_text())/p-1)<.00005
                m=math.ceil(math.log(.05)/math.log1p(-p))
                assert page.locator('#needed').inner_text()==f'{m:,}'
                assert page.evaluate('document.documentElement.scrollWidth')<=width
            for a in page.locator('a').all():
                assert (root/a.get_attribute('href')).is_file()
            assert not errors,errors
            page.close()
            print('Browser', width, 'two laws, three offsets, four recoil options, four echo sizes passed.',flush=True)
        browser.close()
print('R222 replay complete.')
