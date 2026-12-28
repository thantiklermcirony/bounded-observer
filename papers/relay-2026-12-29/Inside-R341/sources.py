"""Optional local source-file check. Usage: python -B sources.py path/to/source.zip path/to/fig1.mat"""
from pathlib import Path
import sys,hashlib,zipfile
import numpy as np
from scipy.io import loadmat
if not __debug__:raise RuntimeError('Assertions required')
root=Path(__file__).parent
a,b=map(Path,sys.argv[1:])
assert hashlib.sha256(a.read_bytes()).hexdigest()=='abd872eb52b247074738c87416205e812234cc950a288a44bbc178ccb6d9acc9'
assert hashlib.sha256(b.read_bytes()).hexdigest()=='ebf05fc18f88d65b25c19eedac727b961e1d336937ac8a38397a5c4185ef426a'
n=0
with zipfile.ZipFile(a) as z:
    keys=[k for k in z.namelist() if k.startswith('source/') and 'MQC' in k and k.endswith('.csv')]
    assert len(keys)==7
    for k in keys:
        assert z.read(k)==(root/Path(k).name).read_bytes()
        n+=len(z.read(k).splitlines())-1
D=loadmat(b,squeeze_me=True)
d=np.loadtxt(root/'Bao60.csv',skiprows=1,delimiter=',')
assert np.array_equal(d.T,np.vstack((D['phi'],D['k_phi']))) and len(d)+n==273
print("Verified both pinned source hashes. Seven diamond tables match byte for byte.")
print(f"Diamond {n} rows. Bao {len(d)} rows. Every Bao value round-trips to binary64.")
