"""Check Two.md at degeneracies and compare measured ranks with a separate commutant calculation."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'Inside-R323'))
from two import np,axes,records,system,recover,truth
assert __debug__
def hidden(F,H):
    d=len(F)
    a=axes(d)[0]
    c=np.hstack([(a@h-h@a).reshape(d*d,-1) for h in (F,H)])
    return d*d-np.linalg.matrix_rank(np.hstack((c.real,c.imag)),tol=1e-10)
rng=np.random.default_rng(3003)
count=0
for d in range(2,7):
    f=np.diag(np.arange(d)//2).astype(float)
    for mode in range(6):
        h=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        h=(h+h.conj().T)/np.sqrt(d)
        if mode==0:h=np.eye(d)
        elif mode==1:h=np.diag(np.arange(d))
        elif mode==2:h=f
        elif mode==3:h[0,:]=0;h[:,0]=0
        elif mode==4:
            e,u=np.linalg.eigh(h)
            h=(u*(np.arange(d)%2))@u.conj().T
        c=hidden(f,h)
        for t in (.4,.9,1.8):
            L,b,_=system(records(f,h,t))
            rank=np.linalg.matrix_rank(L,tol=1e-10)
            assert rank==2*d*d-c
            if c==1:
                fit,_=recover(records(f,h,t))
                assert np.linalg.norm(fit-truth(f,h))<1e-6
            count+=1
print(count,"degenerate or block-structured pairs and times. Recovered the commutant dimension.")
f=np.diag([0.,0.,2.])
h=np.array([[1.,0.,1],[0.,-1.,1],[1.,1.,0.]])
assert hidden(f,h)==1
for j in range(6):
    t=.16/2**j
    L=system(records(f,h,t))[0]
    s=np.linalg.svd(L,compute_uv=False)[-1]
    assert s>0
    if j==5:assert 15.8<old/s<16.2
    old=s
print("Irreducible example with a repeated reference eigenvalue shows the fourth-order decay.")
