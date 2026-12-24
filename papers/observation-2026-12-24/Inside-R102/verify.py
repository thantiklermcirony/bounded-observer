"""Verify the standalone R102 draft. All commands run offline."""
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
  for p in sorted(root.rglob('*')) if p.is_file() and p!=root/'SHA256SUMS.txt' and '__pycache__' not in p.parts)
assert expected==actual
for p in root.glob('*.md'):
    for path in re.findall(r'\]\(([^ )]+)\)',read(p)):
        if not path.startswith(('https:', '#')):assert (root/path).is_file(),path
src=read('Clock.lean')
assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',src)
log=read('Clock-log.txt').strip().splitlines()
assert len(log)==src.count('#print axioms')==6
for line in log:
    assert line.endswith('depends on axioms: [propext, Classical.choice, Quot.sound]')
print(len(expected.splitlines()),'files matched. Six saved dependency reports.')
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.')
if not opt.portable:run([sys.executable,'-B','check.py'],'results.txt')
if opt.lean:run(['lean','-j4','-DwarningAsError=true','Clock.lean'],'Clock-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        b=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=b.new_page(viewport={'width':w,'height':940})
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def num(id):return float(page.locator('#'+id).inner_text())
            assert num('c')==.834793 and num('s')==.915646
            for i,m in enumerate([.901427,.914055,.915646]):
                page.select_option('#model',str(i))
                assert num('m')==m
                for k,val in [(0,.814706),(100,.875270),(500,.915646)]:
                    page.locator('#err').fill(str(k))
                    assert num('c')==val
                    assert page.evaluate('document.documentElement.scrollWidth')<=w
                page.click('#reset')
                assert num('c')==.834793
            assert not errs
            page.close()
        b.close()
    print('Four viewport widths and three detector settings passed.')
