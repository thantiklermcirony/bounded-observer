"""Recompile the entire local continuation against a common Lean installation."""
import sys,subprocess,re,hashlib,zipfile,collections,os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
os.chdir(Path(__file__).resolve().parent)
root=Path('..')
def sources():
    if (Path('SHA256SUMS.txt')).exists():
        return sorted([k.split('  ')[1] for k in Path('SHA256SUMS.txt').read_text().splitlines() if k.endswith('.lean')])
    with zipfile.ZipFile('../Bounded-Observer-Locality.zip') as z:
        return sorted(['Selection-Clock/Selection.lean']+[k for k in z.namelist() if k.endswith('.lean')])
def check(k):
    p=root/k
    src=p.read_text(encoding='utf8')
    n=len(re.findall(r'(?m)^theorem\s+',src))
    trailer=''
    if k=='Matter/Matter.lean':
        trailer='\n'+''.join('#print axioms Matter.'+s+'\n' for s in re.findall(r'(?m)^theorem\s+(\w+)',src))
    r=subprocess.run(['lean','-j2','-DwarningAsError=true','--stdin' if trailer else str(p)],input=(src+trailer).encode('utf8') if trailer else None,capture_output=True,timeout=360)
    r.stdout=r.stdout.decode('utf8')
    r.stderr=r.stderr.decode('utf8')
    if r.returncode or r.stderr:raise RuntimeError(k+'\n'+r.stdout[:1200]+r.stderr[:700])
    log=r.stdout.splitlines()
    ns=re.findall(r"(?m)^'([^']+)' (?:depends on axioms|does not depend on any axioms)",r.stdout)
    assert not re.search(r'\b(sorry|admit|axiom)\b',src),(k,'source')
    for line in log:
        if 'depends on axioms:' in line:
            assert set(line.rsplit('[',1)[1].rstrip(']').split(', '))<={'propext','Classical.choice','Quot.sound'},(k,line)
    assert len(ns)==n and len(set(ns))==n,(k,n,len(ns))
    if k=='Matter/Matter.lean':assert set(ns).isdisjoint(prior_names())
    return k,n,ns,hashlib.sha256(p.read_bytes()).hexdigest()
def prior_names():
    result=set()
    for k in sources():
        if k=='Matter/Matter.lean':continue
        result.update(re.findall(r'(?m)^#print axioms\s+(\S+)',(root/k).read_text(encoding='utf8')))
    return result
if __name__=='__main__':
    tasks=sources()
    print(subprocess.check_output(['lean','--version'],text=True).strip())
    names=[]
    total=0
    with ThreadPoolExecutor(max_workers=4) as ex:
        results=[ex.submit(check,k) for k in tasks]
        for f in results:
            try:k,n,a,h=f.result()
            except Exception as error:
                print('FAILED',error,flush=True)
                continue
            print(k,n,len(a),h,flush=True)
            names.extend(a)
            total+=n
    print('files',len(tasks),'theorem lines',total,'printed',len(names),'distinct printed names',len(set(names)))
    if any(f.exception() for f in results):raise RuntimeError('One or more checks failed')
