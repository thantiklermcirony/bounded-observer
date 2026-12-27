"""R268 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record': 20, 'Record266': 29, 'Record267': 28}
for name,count in reports.items():lean_report(name,(name+'268' if name=='Record' else name),count)
assert sum(reports.values())==77
print(len(expected.splitlines()),"files matched. 77 saved dependency reports including earlier sources. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('shell','fixed','recover','meeting','counts','parity','precision','cost','exchange','charge','noise','stay','beat','contact','twin','implementation','scale','three','meet','archive'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled268-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


for link in re.findall(r'href="([^"]+)"',read("index.html")):
    if link.startswith('#'):
        assert ('id="'+link[1:]+'"') in read("index.html")
        continue
    assert (root/link).is_file() and (root/link).resolve().is_relative_to(root)
for p in root.glob("*.md"):
    cols=None
    for line in read(p).splitlines():
        if line.startswith('|'):
            if cols is None:cols=line.count('|')
            assert cols==line.count('|'),(p,line)
        else:cols=None
print("Local links match.",flush=True)
if opt.browser:
    from playwright.sync_api import sync_playwright
    import numpy as np,json
    def series():
     rows=[]
     for line in read('shell.txt').splitlines():
        words=line.split()
        if line.startswith('B='):rows.append([])
        if words[0].isdigit() and len(words)==7:
            rows[-1].append([int(words[0])]+list(map(float,words[1:])))
        if words[0]=='limit':
            rows[-1].append([0]+list(map(float,words[1:])))
     assert len(rows)==4 and all(len(r)==6 for r in rows)
     return rows
    data=series()
    assert json.loads(read('index.html').split('const table=')[1].splitlines()[0])==data
    from math import cos,sin,pi,acos,atan2,sqrt,asin
    expected=[]
    for j in [0,1,10,30,47,60,73,78]:
        for k in [1,3,12,23,33,48,57]:
            u=j/100
            M=k/100
            B=.97
            a,d=sin(B)*cos(M),cos(B)*sin(M)
            r=sqrt(1-u*u)
            D=sqrt((a*a-u*u)*r*r+d*d*u*u)
            q=[(d+sg*D)/(r*r) for sg in [-1,1]]
            R=sum(asin(w)-u*atan2(w-d,u*sqrt(1-w*w)) for w in q)/(2*M)
            expected.append([j,k,R,r])
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            checks=page.evaluate("""([data,expected]) => {
                const e=id=>document.getElementById(id)
                let total=0
                function ok(condition){if(!condition)throw Error("Assertion "+total);total++}
                function close(id,value,eps=.000051){ok(Math.abs(parseFloat(e(id).textContent)-value)<=eps)}
                function set(id,i){e(id).value=i;e(id).dispatchEvent(new Event('input'))}
                function size(){
                    ok(document.documentElement.scrollWidth<=innerWidth)
                    for(const t of document.querySelectorAll('button,.metrics div,nav,label,h1,h2,section,output')){
                      ok(t.scrollWidth<=t.clientWidth+1)
                    }
                }
                size()
                function percent(id,x){close(id,x*100,.00051)}
                data.forEach((rows,i)=>{
                    e('cases').children[i].click()
                    rows.forEach(([t,raw,v2,c,s,w,r],j)=>{
                        set('tick',j)
                        ok(e('ticks').textContent===(t?t.toLocaleString('en-US')+' ticks':'Long-flight limit'))
                        percent('agree',(1+s)/2)
                        for (const [id,y] of Object.entries({raw,right:c,wrong:w,sqrt:r})){
                            close(id,y,1.e-6)
                            ok(Math.abs(parseFloat(e("bar"+id).style.width)-50*Math.abs(y))<.0001)
                        }
                        size()
                    })
                })
                expected.forEach(([j,k,R,r])=>{
                    set('velocity',j);set('angle',k)
                    close('mass',k/100);close('speed',j/100)
                    close('ideal',r,1.e-6);close('exact',R,1.e-6);percent('error',1-R/r)
                    const label=e('clock').textContent.replaceAll(',','')
                    if(j===0)ok(label==='Never')
                    else {
                        let n=Math.PI/(2*(k/100)*(r-R))
                        if(label.endsWith(' M'))ok(Math.abs(parseFloat(label.slice(2))*1e6/n-1)<.001)
                        else ok(Math.abs(Number(label)-Math.ceil(n))<=1)
                    }
                    ok(e('plot').querySelectorAll('polyline').length===2)
                    ok(!/NaN|Infinity/.test(e('plot').innerHTML))
                    size()
                })
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R268 replay complete.")
