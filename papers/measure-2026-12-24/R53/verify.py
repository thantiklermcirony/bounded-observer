"""Verify R53 files, calculations and optionally Lean and the offline display."""
import json,shutil,tempfile
import numpy as np
import argparse,hashlib,os,re,subprocess,sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--lean',action='store_true')
parser.add_argument('--display',action='store_true')
opt=parser.parse_args()
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',
         MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1')
def allfiles():
    for p in root.rglob('*'):
        if p.is_file() and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts:
            yield p.relative_to(root).as_posix()
listed={}
for line in (root/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1)
    assert name not in listed
    listed[name]=digest
assert set(listed)==set(allfiles()),'Unexpected or missing files'
for name,digest in listed.items():
    file=root/name
    assert hashlib.sha256(file.read_bytes()).hexdigest()==digest,name
    if file.suffix not in ('.md','.html'):continue
    pattern=r'\]\(([^ )]+)\)' if file.suffix=='.md' else r'href="([^"]+)"'
    for u in re.findall(pattern,file.read_text(encoding='utf-8')):
        if u.startswith(('https:','http:','#')):continue
        target=(file.parent/u.split('#')[0]).resolve()
        assert target.is_relative_to(root) and target.is_file(),(name,u)
print('All',len(listed),'manifest entries and local links passed.',flush=True)
def run(path,cmd):
    print('Checking',path,flush=True)
    p=root/path
    result=subprocess.run(cmd+[p.name],check=True,cwd=p.parent,env=env,stdout=subprocess.PIPE,encoding='utf-8')
    print(result.stdout.strip(),flush=True)
    return result.stdout
scripts=sorted(s for s in listed if s.endswith('.py') and s!='verify.py')
assert len(scripts)==8
for name in scripts:
    out=run(name,[sys.executable,'-B'])
    file=root/name
    ref=file.with_name('results.txt' if file.name=='check.py' else 'meter.txt')
    if out.strip()!=ref.read_text(encoding='utf-8-sig').strip():
        print('Note: numeric display differs from saved transcript for',name)
# Regenerate display data in isolation. Only the exported numeric data are compared.
def read_curve(file):
    s=file.read_text(encoding='utf-8').strip()
    assert s.startswith("const fieldData = ") and s.endswith(";")
    return json.loads(s[len('const fieldData = '):-1])
with tempfile.TemporaryDirectory() as folder:
    temp=Path(folder)
    shutil.copyfile(root/'Field/check.py',temp/'check.py')
    subprocess.run([sys.executable,'-B','check.py','--export'],check=True,cwd=temp,env=env,stdout=subprocess.PIPE)
    saved=read_curve(root/'Field/samples.js')
    replay=read_curve(temp/'samples.js')
    assert set(replay)==set(saved)
    for k in saved:
        assert np.allclose(saved[k],replay[k],atol=3e-10,rtol=1e-9),k
    print('Field display data regenerated and checked.',flush=True)
if opt.lean:
    scopes={'Gate.lean':8,'Field/Response.lean':12,'Rigidity/Rigidity.lean':13}
    assert set(scopes)=={s for s in listed if s.endswith('.lean')}
    for name,count in scopes.items():
        p=root/name
        src=p.read_text(encoding='utf-8')
        assert not re.search(r'\b(sorry|admit|axiom|unsafe)\b',src)
        assert len(re.findall(r'^theorem ',src,re.M))==count
        out=run(name,['lean','-j4','-DwarningAsError=true'])
        log=p.with_name('Lean-log.txt').read_text(encoding='utf-8-sig')
        assert out.strip() in log
        assert out.count('depends on axioms:')==count
        axioms={u.strip() for s in re.findall(r'axioms: \[([^\]]+)\]',out) for u in s.split(',')}
        assert axioms=={'propext','Classical.choice','Quot.sound'}
if opt.display:
    run('test.js',['node'])
    run('Field/test.js',['node'])
print('All requested checks passed.')
