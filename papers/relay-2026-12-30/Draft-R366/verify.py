"""R366 local replay. Requires Python 3.11+, plus NumPy for --numeric."""
import argparse, hashlib, os, re, subprocess, sys
from pathlib import Path

root=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
p=argparse.ArgumentParser()
p.add_argument('--numeric',action='store_true')
opt=p.parse_args()
rows=(root/'SHA256SUMS.txt').read_text('utf8').splitlines()
files=[f for f in root.iterdir() if f.name not in ['SHA256SUMS.txt','__pycache__']]
assert sorted(rows)==sorted(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name for f in files)
print(len(rows),'file digests matched.')
for f in root.glob('*.md'):
    for link in re.findall(r"\]\(([^)]+)\)",f.read_text('utf8')):
        if not link.startswith(('https://','#')):
            assert (root/link.split('#')[0]).is_file(),link
for link in re.findall('href="([^"]+)"',(root/'index.html').read_text('utf8')):
    assert (root/link).is_file()
print('Local reading links matched.')
for name in ['decision']+(['hidden','static','horizon','curves'] if opt.numeric else []):
    r=subprocess.run([sys.executable,'-B',name+'.py'],cwd=root,capture_output=True,
                     encoding='utf8',env={**os.environ,'PYTHONUTF8':'1','OPENBLAS_NUM_THREADS':'1',
                                          'OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1'})
    if r.returncode or r.stderr or r.stdout.strip()!=(root/(name+'.txt')).read_text('utf8').strip():
        raise RuntimeError(name+' replay mismatch '+r.stdout[-800:]+r.stderr[-600:])
    print(name+'.txt','reproduced')
print('R366 checks complete. Numeric:',opt.numeric)
