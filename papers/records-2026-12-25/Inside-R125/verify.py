"""R125 offline replay. No access to earlier working directories is needed."""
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
lean_report('Copies/Disk', 'Disk', 33)
lean_report('Copies/Joint', 'Joint', 21)
lean_report('Copies/Vote', 'Vote', 10)
lean_report('Root/Echo', 'Echo', 28)
lean_report('Root/Root', 'Root', 21)
lean_report('Selection/Selection', 'Selection', 19)
lean_report('Transit/Transit', 'Transit', 32)
print(len(expected.splitlines()),"files matched. 164 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Copies/edge', 'Copies/exact', 'Copies/frontier', 'Copies/hidden', 'Copies/joint', 'Copies/matrix', 'Root/check', 'Root/correlated', 'Root/echo', 'Root/inverse', 'Root/probe', 'Selection/check', 'Transit/check'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Copies/Disk', 'Copies/Joint', 'Copies/Vote', 'Root/Echo', 'Root/Root', 'Selection/Selection', 'Transit/Transit'):
        run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')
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
            def links(here):
                for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                    dest=(here/f).resolve()
                    assert dest.is_file() and dest.is_relative_to(root)
            links(root)


            def checks(id,values):
                for key,goal in values:
                    page.click('#'+key)
                    assert value(id)==goal,(id,value(id),goal)
                    ok()
            checks('outcome',[('sure','Zero'),('audit','1 in 9,360'),('prod','2.71300%')])
            page.locator('#count').fill('5')
            checks('distance',[('known','0.10302%'),('raw','0.00000%')])
            page.locator('#count').fill('6')
            assert value('distance')=='0.30095%'
            checks('limit',[('p75','13.3975%'),('p90','37.5000%')])
            checks('ceiling',[('g2','78.3227%'),('g3','74.1782%'),('g16','62.1009%')])
            checks('wrong',[('g2','0.0000%'),('g3','6.7861%'),('g16','11.6667%')])
            checks('bits',[('t16','1,363'),('t64','1,555'),('t128','1,610')])
            checks('err',[('d0','3.66 × 10⁻²⁰%'),('d1','0.00020982%'),('d2','0.020981%'),('d3','2.0807%'),('d4','42.617%')])
            links(root)
            page.close()
        browser.close()
        print('Four widths, majority, access, threshold, quantum limits, resources, drift and links passed.')
print('PASS')
