"""Recompute the analyses and verify saved compilation reports, all offline."""
from pathlib import Path
import hashlib,re,subprocess,sys,os
os.environ.setdefault("OPENBLAS_NUM_THREADS","2")
root=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def audit():
    log=(root/'Proof-audit.txt').read_text(encoding='utf8')
    for stem,n in [('Clock',13),('Locality',18)]:
        f=root/(stem+'.lean')
        assert f.name+'   SHA256 '+sha(f) in log
        names=re.findall(r'^theorem\s+(\w+)',f.read_text(encoding='utf8'),re.M)
        assert len(set(names))==len(names)==n
        space,=re.findall(r'^namespace\s+(\w+)',f.read_text(encoding='utf8'),re.M)
        for name in names:
            line,=[r for r in log.splitlines() if r.startswith("'"+space+'.'+name+"' ")]
            m=re.search(r'axioms: \[([^\]]+)\]',line)
            assert (m and set(m[1].split(', '))<={'propext','Classical.choice','Quot.sound'}) or 'does not depend on any axioms' in line
    print('Two source digests and 31 theorem receipts agree. No recompilation.',flush=True)
def main():
    if not __debug__:raise SystemExit('Run with assertions enabled.')
    seen=set()
    for line in (root/'MANIFEST.sha256').read_text(encoding='utf8').splitlines():
        digest,name=line.split('  ')
        assert name==Path(name).name and name not in seen
        assert sha(root/name)==digest,name
        seen.add(name)
    print('Manifest agrees for',len(seen),'files.',flush=True)
    audit()
    for f in 'clock.py locality.py motion.py radii.py square.py threshold.py'.split():
        assert f in seen
        x=subprocess.run([sys.executable,'-B',f],cwd=root,check=True,stdout=subprocess.PIPE)
        print('Recomputed',f,flush=True)
        if '--verbose' in sys.argv:sys.stdout.buffer.write(x.stdout)
    print('All offline checks passed.')
if __name__=='__main__':main()
