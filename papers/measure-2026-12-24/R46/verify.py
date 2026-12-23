"""Verify the snapshot, then execute independent checks. Optional --full and --lean."""
from pathlib import Path
import argparse,subprocess,sys,hashlib,os,re
here=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Run without -O')
parser=argparse.ArgumentParser()
parser.add_argument('--lean',action='store_true')
parser.add_argument('--full',action='store_true')
args=parser.parse_args()
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
def run(file,*arguments,lean=False):
    path=here/file
    print('Checking',file,*arguments,flush=True)
    engine=['lean','-j4','-DwarningAsError=true'] if lean else [sys.executable,'-B']
    done=subprocess.run(engine+[path.name,*arguments],cwd=path.parent,env=env,check=True,stdout=subprocess.PIPE,encoding='utf-8')
    output=done.stdout
    if lean:
        assert 'sorryAx' not in output
        assert output.count('axioms')==(8 if file.startswith('Recovery') else 11)
    print(output.strip(),flush=True)
    return output
def snapshot():
    manifest=here/'SHA256SUMS.txt'
    if not manifest.is_file():raise SystemExit('No manifest')
    for line in manifest.read_text(encoding='utf-8').splitlines():
        digest,name=line.split('  ',1)
        assert hashlib.sha256((here/name).read_bytes()).hexdigest()==digest,name
    for path in here.rglob('*.md'):
        for rel in re.findall(r'\]\(([^ )]+)\)',path.read_text(encoding='utf-8')):
            if rel.startswith(('https:','http:','#')):continue
            assert (path.parent/rel.split('#')[0]).is_file(),(path,rel)
    print('Snapshot and Markdown links passed.',flush=True)
def numeric(file,reference,*arguments):
    out=run(file,*arguments)
    ref=(here/reference).read_text(encoding='utf-8-sig')
    def numbers(s):return [float(v) for v in re.findall(r'[-+]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?',s)]
    a=numbers(out)
    b=numbers(ref)
    assert len(a)==len(b)>0
    assert max(abs(x-y) for x,y in zip(a,b))<1e-6
if __name__=='__main__':
    snapshot()
    for f in ('Recovery/check','UnderRoot/certify','UnderRoot/body','Gravity/check',
              'Calibration/exact','Calibration/physical','Coherence/three','Clock/check',
              'Relational/check','Body/forecast','Body/check'):
        run(f+'.py')
    if args.lean:
        run('Recovery/Free.lean',lean=True)
        run('Learner.lean',lean=True)
    if args.full:
        numeric('Body/finite.py','Body/finite.txt')
        numeric('Body/sham.py','Body/sham.txt')
        numeric('Body/finite.py','Body/larger.txt','1023','450','.048')
        numeric('Body/sham.py','Body/sham-large.txt','1023','450','.048')
    print('All requested checks passed.')
