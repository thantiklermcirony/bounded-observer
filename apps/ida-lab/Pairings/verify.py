"""IDA Pairings offline replay. No access to earlier working directories is needed."""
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
lean_report('Choice', 'IDAChoice', 5)
print(len(expected.splitlines()),"files matched. 5 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('choice', 'match', 'witness'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Choice',):
        run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')

# The interactive copy must contain the very same counts and extreme tables.
import csv,json
def embedded(name):
    page=read('index.html')
    return json.loads(page.split('<script id="'+name+'" type="application/json">')[1].split('</script>')[0])
aggregates={k:v['counts'] for k,v in json.loads(read('aggregate.json')).items()}
assert embedded('observations')==aggregates
pairs={'lower':[], 'upper':[]}
for name,*row in list(csv.reader(read('pairs.csv').splitlines()))[1:]:
    i,j,u,v,z,k=map(int,row)
    assert k==int(i<u and j>=3 and j>=v) and z>0
    pairs[name].append([i,j,u,v,z])
assert embedded('tables')==pairs
for name,rows in pairs.items():
    assert sum(z for i,j,u,v,z in rows if i<u and j>=3 and j>=v)==(377 if name=='upper' else 0)
    for r in range(5):
        for c in range(5):
            assert sum(z for i,j,u,v,z in rows if (i,j)==(r,c))==14*aggregates['E3-3'][r][c]
            assert sum(z for i,j,u,v,z in rows if (u,v)==(r,c))==13*aggregates['E3-2'][r][c]
print('Both artificial tables and all embedded margins verified.')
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


            for key,n in [('upper',377),('lower',0)]:
                page.locator('#'+key).click()
                assert page.locator('.dotgrid .yes').count()==n
                assert page.locator('.dotgrid i').count()==728
                assert value('rate')==f'{100*n/728:.2f}%'
                ok()
            for key,group in [('absent','E4'),('shown','E3')]:
                page.locator('#'+key).click()
                for cap in range(5):
                    page.locator('#cap').fill(str(cap))
                    for cut in range(1,5):
                        page.locator('#cut').fill(str(cut))
                        avg=[]
                        for label,num in [('sure','3'),('maybe','2')]:
                            rows=aggregates[group+'-'+num]
                            good=sum(sum(row[cut:]) for row in rows[:cap+1])
                            alln=sum(map(sum,rows))
                            assert value(label).split(' ')[0]==f'{good}/{alln}'
                            avg.append(100*good/alln)
                        assert abs(float(value('diff'))-(avg[0]-avg[1]))<=.00501
                        ok()
            page.close()
        browser.close()
        print('Four widths, two pairings and 40 group comparisons passed.')
print('PASS')
