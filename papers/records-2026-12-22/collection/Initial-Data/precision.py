"""Conditioning diagnostics for Eight.md. Floating point, no rank conclusions."""
import numpy as np
from itertools import combinations
from scipy.linalg import svd,svdvals
from eight import ns,lines

def inspect(scale):
    normals=[[p[0]]+[x*scale for x in p[1:]] for p in ns[:8]]
    rows=np.array([r for n in normals for r in lines(n)],dtype=float)
    rows/=np.linalg.norm(rows,axis=1)[:,None]
    _,s,V=svd(rows,full_matrices=True)
    W=V[164:].reshape(36,10,20)
    A=np.zeros((1900,720))
    for l,(i,j) in enumerate(combinations(range(20),2)):
        A[l*10:l*10+10,i*36:(i+1)*36]=W[:,:,j].T
        A[l*10:l*10+10,j*36:(j+1)*36]=-W[:,:,i].T
    t=svdvals(A)[-1]
    assert s[163]>1e-9 and s[164]<1e-12 and t>1e-10
    return s[163],t,(1+np.sqrt(2)/t)/s[163]
print("speed fraction, first gap, symmetry gap, norm multiplier (estimates)")
for scale in (1.,0.5,0.25,0.125):
    print("%.3f %.5g %.5g %.5g"%(scale,*inspect(scale)))
