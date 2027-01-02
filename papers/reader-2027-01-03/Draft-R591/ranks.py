"""Recheck the two prior tensor rank arguments on the same interpreter."""
from pathlib import Path
from hashlib import sha256
import subprocess,sys,os
prior=Path(__file__).resolve().parent.parent/'Draft-R590'
digests={'source.py': 'c5f97f75e44c4225442e8e6824358784559cb11a083f2de966e510e56cb32e3e', 'source.txt': '0f7bf47d55174402ae024bb0f8eff48c7d01de209e8b63ef4fc681e2ffac9608', 'reach.py': '79046f04a80795f4d87588ae76c31bc9f0bd8a4e4ecb8f5e83c8af46cd075abd', 'reach.txt': '4820916659ff1333e12ca59188f9200d12230548ed2d50787a8c22951cf09d69'}
def main():
    for f,h in digests.items():
        assert sha256((prior/f).read_bytes()).hexdigest()==h, f
    for s in ['source','reach']:
        r=subprocess.run([sys.executable,'-B',s+'.py'],cwd=prior,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'),text=True,capture_output=True,encoding='utf8')
        assert not r.returncode and not r.stderr, r.stderr
        assert r.stdout==(prior/(s+'.txt')).read_text(encoding='utf8')
        print(s,'source and transcript digests verified and full calculation matched')
if __name__=='__main__':main()
