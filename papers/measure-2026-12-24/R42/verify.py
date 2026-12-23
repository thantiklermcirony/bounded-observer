"""Run in a clean extracted Inside-SharedLaw directory. No downloads or installation."""
import tempfile,argparse,hashlib,os,re,subprocess,sys
from pathlib import Path

def main():
    if not __debug__:raise RuntimeError("Please enable assertions")
    p=argparse.ArgumentParser()
    mode=p.add_mutually_exclusive_group()
    mode.add_argument('--lean',action='store_true')
    mode.add_argument('--portable',action='store_true')
    a=p.parse_args()
    root=Path(__file__).resolve().parent
    os.chdir(root)
    files={x.name for x in root.iterdir() if x.is_file() and x.name!='SHA256SUMS.txt'}
    rows=(root/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
    assert len(rows)==len(files)
    assert set(rows)=={hashlib.sha256(Path(f).read_bytes()).hexdigest()+'  '+f for f in files}
    for name in ('README.md','Checks.md','index.html'):
        for link in re.findall(r'(?:\]\(|href=")([^")]+)',Path(name).read_text(encoding='utf8')):
            assert link.startswith('https://') or link.split('#')[0] in (files | {'SHA256SUMS.txt'}),link
    reports={}
    counts={'Reuse':8,'Stops':5,'Window':7,'Adaptive':5}
    assert set(counts)=={x.stem for x in root.glob('*.lean')}
    for name,count in counts.items():
        src=Path(name+'.lean').read_text(encoding='utf8')
        assert not re.search(r'\b(?:sorry|axiom|admit|native_decide)\b',src)
        thms=[name+'.'+s for s in re.findall(r'^theorem (\w+)',src,re.M)]
        assert thms==re.findall(r'^#print axioms (.+)$',src,re.M)
        audit=Path(name+'-log.txt').read_text(encoding='ascii').splitlines()
        assert len(thms)==len(audit)==count
        for t,line in zip(thms,audit):
            assert line in [f"'{t}' depends on axioms: [propext, Classical.choice, Quot.sound]",
                            f"'{t}' depends on axioms: [propext]",
                            f"'{t}' does not depend on any axioms"]
        reports[name]=audit
    assert Path('Shared-law.pdf').read_bytes().startswith(b'%PDF-')
    print(len(files),'files, guide links and',sum(counts.values()),'saved compiler reports checked.',flush=True)
    paper=Path('Paper.tex').read_text(encoding='utf8')
    assert len(re.findall(r'^\\hd\{',paper,re.M))==18
    if a.portable:return
    env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='2',OMP_NUM_THREADS='2')
    for job in ('motion','control','window','adaptive'):
        answer=subprocess.check_output([sys.executable,'-B',job+'.py'],env=env,text=True)
        assert answer.splitlines()==Path(job+'.txt').read_text(encoding='utf8').splitlines(),job
        print(job,'matched.',flush=True)
    if a.lean:
        with tempfile.TemporaryDirectory() as tmp:
            env['LEAN_PATH']=tmp+os.pathsep+env.get('LEAN_PATH','')
            for name,audit in reports.items():
                r=subprocess.run(['lean','-j4','-DwarningAsError=true','-o',
                    str(Path(tmp)/(name+'.olean')),name+'.lean'],env=env,capture_output=True)
                if r.stderr or r.returncode:raise RuntimeError((r.stdout+r.stderr).decode('utf8',errors='replace'))
                assert r.stdout.decode('utf8').splitlines()==audit
                print(name,len(audit),'recompiled.',flush=True)
    else:print('Use --lean for a new kernel replay.')

if __name__=='__main__':main()
