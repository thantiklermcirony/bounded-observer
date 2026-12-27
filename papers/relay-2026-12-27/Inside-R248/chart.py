"""Tabulate transmission optima for offline charts. Compare every displayed point."""
import os,sys
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[key]='1'
import numpy as np
from scipy.linalg import toeplitz,eigvalsh
from math import comb
from pathlib import Path
import json
def largest(M):
    m=len(M)-1
    return eigvalsh(M,subset_by_index=[m,m],check_finite=False)[0]
def matrix(n,w):
    return toeplitz([comb(2*n,n-j)/4**n if j<=n else 0. for j in range(w)])
def table():
    out=[]
    for t in [16,64,256]:
        row=[]
        a,b=matrix(t,256),matrix(t//2,256)
        for j in range(1,257):
            f=largest(a[:j,:j]);p=largest(b[:j,:j])**2
            assert 0<p<=f+1e-10 and f<=1+1e-10
            row.append([round(float(f),10),round(float(p),10)])
        assert all(q[1]>p[1] and q[0]>p[0] for p,q in zip(row,row[1:]))
        out.append(row)
    m=matrix(128,242)
    m=m@m
    dist=np.subtract.outer(np.arange(242),np.arange(242))
    a=[round(float(largest(m*np.cos(j*.00001*dist))),11) for j in range(201)]
    assert all(x>y for x,y in zip(a,a[1:]))
    return [out,a]
if __name__=="__main__":
    data=table()
    path=Path(__file__).with_name('index.html')
    if '--emit' in sys.argv:print(json.dumps(data,separators=(',',':')))
    else:
        stored=json.loads(path.read_text(encoding="utf8").split("const data=")[1].splitlines()[0])
        for a,b in zip(data,stored):
            assert np.max(abs(np.array(a)-np.array(b)))<1.1e-10
        print("768 whole-front values, 768 paired values and 201 calibration values agree.")
