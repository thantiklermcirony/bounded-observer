"""Run in a clean extracted Inside-Exchange directory. No downloads or installation."""
import argparse,hashlib,os,re,subprocess,sys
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
            assert link.startswith('https://') or link.split('#')[0] in files,link
    src=Path('Exchange.lean').read_text(encoding='utf8')
    assert not re.search(r'\b(?:sorry|axiom|admit|native_decide)\b',src)
    thms=['Exchange.'+s for s in re.findall(r'^theorem (\w+)',src,re.M)]
    assert thms==re.findall(r'^#print axioms (.+)$',src,re.M)
    audit=Path('Exchange-log.txt').read_text(encoding='ascii').splitlines()
    assert len(thms)==len(audit)==15
    for t,line in zip(thms,audit):
        assert line in [f"'{t}' depends on axioms: [propext, Classical.choice, Quot.sound]",f"'{t}' does not depend on any axioms"]
    print(len(files),'files, local links and 15 saved compiler reports checked.',flush=True)
    if a.portable:return
    env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='2',OMP_NUM_THREADS='2')
    for job in ('counts','helper','meter','static','timer'):
        answer=subprocess.check_output([sys.executable,'-B',job+'.py'],env=env,text=True)
        assert answer.splitlines()==Path(job+'.txt').read_text(encoding='utf8').splitlines(),job
        print(job,'matched.',flush=True)
    if a.lean:
        answer=subprocess.check_output(['lean','-j3','-DwarningAsError=true','Exchange.lean'],env=env,text=True)
        assert answer.splitlines()==audit
        print('All 15 statements recompiled with matching reports.')
    else:print('Use --lean for a new kernel replay.')

if __name__=='__main__':main()
