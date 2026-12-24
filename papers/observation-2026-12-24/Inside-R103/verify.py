"""R103 offline replay. No access to earlier working directories is needed."""
import argparse,hashlib,os,re,subprocess as sp,sys,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--portable',action='store_true')
args.add_argument('--lean',action='store_true')
args.add_argument('--browser')
args.add_argument('--compiler',help='C99 compiler such as cc or gcc')
opt=args.parse_args()
if not __debug__ or opt.portable and (opt.lean or opt.compiler or opt.browser):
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
    assert read(p).count('$$')%2==0
src=read('Bridge.lean')
assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',src)
log=read('Bridge-log.txt').strip().splitlines()
names=re.findall('(?m)^#print axioms (.*)$',src)
assert len(log)==len(names)==15
for line,n in zip(log,names):
    assert line.startswith("'BO103."+n+"' ")
    if line.endswith('does not depend on any axioms'):continue
    deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
    assert set(deps)<={'propext','Classical.choice','Quot.sound'}
print(len(expected.splitlines()),'files matched. 15 saved dependency reports. Local Markdown links checked.',flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Cone','Lock','Delay','Detector','Carrier','Window','Reference'):
        run([sys.executable,'-B',name+'/check.py'],name+'/results.txt')
if opt.lean:run(['lean','-j4','-DwarningAsError=true','Bridge.lean'],'Bridge-log.txt')
if opt.compiler:
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/('certificate.exe' if os.name=='nt' else 'certificate')
        sp.run([opt.compiler,'-O3','-std=c99',str(root/'Reference/replay.c'),'-o',str(exe)],check=True)
        sp.run([str(exe)],check=True)
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        b=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=b.new_page(viewport={'width':w,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).inner_text()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=w
            ok()
            for x in (100,125,200,300):
                page.locator('#r').fill(str(x))
                for a in (25,95,300):
                    page.locator('#rate').fill(str(a))
                    assert abs(float(value('loop'))-(100/x)**3)<.0000051
                    ok()
            page.click('#t1')
            for how in ['fixed','adjust','local']:
                page.select_option('#mode',how)
                for j,result in enumerate(['00','10','11']):
                    page.select_option('#tail',str(j-1))
                    pred=[.314574065,.5,.670028564][j] if how!='local' else .5
                    assert value('bits')==(result if how=='fixed' else '10')
                    assert abs(float(value('ratio'))-pred)<.0000051
                    ok()
            page.close()
        b.close()
    print('Four widths, 12 loop settings and nine expansion cases passed.')
