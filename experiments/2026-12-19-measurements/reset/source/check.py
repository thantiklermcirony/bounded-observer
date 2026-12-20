"""Replay all three studies in a temporary directory. No network or optional packages."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from subprocess import run
from score import records,save,mean
from receive import check
import sys, shutil, math
if not __debug__:raise RuntimeError('Enable Python assertions')
root=Path(__file__).resolve().parent
def manifest():
    for name in ['plan','direct-plan','replication','release']:
        for line in (root/(name+'-stamp')/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines():
            h,f=line.split('  ')
            assert h==sha256((root/name/f).read_bytes()).hexdigest(),f
    for line in (root/'release'/'evidence.sha256').read_text(encoding='utf8').splitlines():
        h,f=line.split('  ')
        assert h==sha256((root/f).read_bytes()).hexdigest(),f
def compare(p):
    x,y=records(p),records(root/p.name)
    assert len(x)==len(y)>0
    for a,b in zip(x,y):
        assert a.keys()==b.keys()
        for key in a:
            if a[key]!=b[key]:
                assert key not in ('mask','baseline','possible','hm')
                assert math.isclose(float(a[key]),float(b[key]),abs_tol=1e-7,rel_tol=1e-10),(p,key,a[key],b[key])
def inputs(d):
    tmp=d/'mock.csv'
    rows=records(root/'delay_bounds.csv')
    assert len(rows)==12
    for k in ('lower','upper'):
        vals=[dict(qubit=r['qubit'],delay=r['delay'],prep=r['prep'],joint_ones=r[k]) for r in rows]
        save(tmp,vals)
        v=check(tmp)
        assert len(v)==2
    def reject(data):
        save(tmp,data)
        try:check(tmp)
        except (ValueError,KeyError):return
        raise ValueError('bad result was accepted')
    reject(vals[:-1]);reject(vals+[vals[-1]])
    for bad in ('','-1','102400','3.14'):
        reject([{**vals[0],'joint_ones':bad}]+vals[1:])
def diagnostics():
    a=records(root/'ibm_audit.csv')
    assert len(a)==82 and sum(int(r['physical_matches'])>0 for r in a)==81
    assert sum(int(r['physical_matches']) for r in a)==2764
    assert sum(int(r['direct_parity_mismatch_r1'])<int(r['direct_parity_mismatch_r3']) for r in a)==81
    for o in ('direct','reversed'):
        vals=[float(v['code_vs_single']) for v in records(root/'ibm_snapshots.csv') if (v['device'],v['features'],v['orientation'],v['train'])==('ibm_pittsburgh','history',o,'0') and v['snapshot']!='d5_r3/job_4']
        assert len(vals)==34
        print('Pittsburgh excluding partial snapshot',o,mean(vals))
    rare=[r for r in records(root/'extra_cells.csv') if r['cut']=='0.5' and r['train']=='0']
    gain=mean(float(r['full']) for r in rare if r['hm']=='01')
    total=sum(float(r['full']) for r in rare)/3
    assert abs(total-32.611657304)<1e-7
    print('Descriptive share of two-input gain on H0M1',gain/total)
    for k in ['01','11']:
        sub=[r for r in rare if r['hm']==k]
        print('HM',k,'second positives',sum(int(r['y']) for r in sub),'records',sum(int(r['n']) for r in sub))
    for r in records(root/'kingston_summary.csv'):
        if r['train']=='0' and r['cut']=='0.5':
            assert abs(float(r['code_vs_single'])+8.9335684385)<1e-7
            assert abs(float(r['full_vs_single'])-total)<1e-7
if __name__=='__main__':
    manifest()
    with TemporaryDirectory() as tmp:
        d=Path(tmp)
        for s in ['cao_counts.csv','ibm_counts.csv','kingston_counts.csv']:shutil.copyfile(root/s,d/s)
        for cmd in [['score.py','cao','ibm'],['kingston.py'],['followup.py']]:
            run([sys.executable,str(root/cmd[0]),*cmd[1:]],cwd=d,check=True,stdout=-1)
        paths=list(d.glob('*.csv'))
        assert len(paths)==16,len(paths)
        for p in paths:compare(p)
        inputs(d)
    diagnostics()
    print('All numerical audits and manifest checks passed. Signature checks are separate.')
