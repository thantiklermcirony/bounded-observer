"""Optional reproducible generator of the certificate. Uses NumPy and SciPy.
Write to stdout. Roundoff affects the witness but never decides acceptance.
"""
import json
import numpy as np
from itertools import product
from scipy.linalg import solve_continuous_lyapunov

D = np.kron(np.eye(4), [[0,1,1,0],[1,0,0,1],
                         [1,0,0,-1],[0,1,-1,0]])
D += np.diag([p for a,b in product([-3,3],[-1,2]) for p in [0,-a,-b,-a-b]])
z = np.array([1,-1,-1,1])/2
P = np.kron(np.outer(z,z),np.eye(4))
out={}
for name,delta in [('mean',0),('tail',-.2),('slow',.006)]:
    K=1j*D-2*P-delta/2*np.eye(16)
    X=solve_continuous_lyapunov(K.conj().T,-np.eye(16))
    X=(X+X.conj().T)/2
    out[name]=[np.rint(B*10**10).astype(np.int64).tolist() for B in (X.real,X.imag)]
print(json.dumps(out,sort_keys=True,indent=None))
