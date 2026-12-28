"""Two opposite entanglement assignments with the same wiring statistics.
Usage: python -B rewire.py PATH_TO_R341
The full occupied spaces use ten local strings in each 60-spin bank.
"""
import sys
import os
os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
from itertools import product, permutations
from pathlib import Path
import numpy as np

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit("Supply PATH_TO_R341 with assertions enabled.")

d=0.188280799
terms=[(1,-6204620,1704797),(2,-5928668,2032663),
       (58,-2470368,-4242370),(60,145215322,30792316)]
angles,means,bars=np.loadtxt(Path(sys.argv[1])/"Bao60.csv",delimiter=",",skiprows=1).T
assert len(angles)==122 and np.min(bars)>0
labels=[1,3,2,14,4,(1<<60)-2,0,(1<<60)-1,31,63]
h=len(labels)
assert len(set(labels))==h and min(labels)>=0 and max(labels)<2**60
q=np.array([n.bit_count() for n in labels])
whole=(q[:,None]+q[None,:]).ravel()
gaps=q[:,None]-q[None,:]
I=np.eye(h*h)
S=sum(abs(complex(a,b))*1e-9 for j,a,b in terms)
assert 0<S<d and d+3*S<1


def near(a,b):
    assert np.max(abs(a-b))<2e-12


def outer(x):
    return np.outer(x,np.conjugate(x))


def bell(direction):
    return outer([0,1,direction,0])/2


def separate(direction):
    out=np.zeros((4,4),complex)
    for z in (1,1j,-1,-1j):
        out+=outer(np.kron([1,z*direction],[1,z]))/16
    near(np.diag(out),.25)
    near(out[2,1],direction*.25)
    return out


def partial(X):
    return X.reshape((h,)*4).transpose(0,3,2,1).reshape(I.shape)


def matrix_model(first,hybrid=False):
    extra=0.
    rho=np.zeros_like(I,dtype=complex)
    yes=np.zeros_like(rho)
    for i,(j,a,b) in enumerate(terms):
        lo,hi=2*i,2*i+1
        assert q[hi]-q[lo]==j
        ids=[u*h+v for u in (lo,hi) for v in (lo,hi)]
        strength=abs(complex(a,b))*1e-9
        phase=complex(a,b)/abs(complex(a,b))
        indices=np.ix_(ids,ids)
        if hybrid and j!=60:
            extra+=strength
            rho[indices]+=8*strength*separate(1)
            yes[indices]+=separate(phase)
            continue
        rho[indices]+=4*strength*(separate(1) if first else bell(1))
        yes[indices]+=(bell(phase) if first else separate(phase))
    plus=8*(h+1)
    minus=9*(h+1)
    rho[plus,plus]=d-S-extra
    rho[minus,minus]=1-d-3*S-3*extra
    yes[plus,plus]=1
    near(np.trace(rho),1)
    for x in (rho,yes,I-yes):
        near(x.conj().T,x)
        near((whole[:,None]-whole[None,:])*x,0)
        assert np.linalg.eigvalsh(x)[0]>-1.e-13
    assert np.linalg.eigvalsh(partial(rho if first else yes))[0]>-1.e-13
    assert np.linalg.eigvalsh(partial(yes if first else rho))[0]<-.1
    if not first:assert np.linalg.eigvalsh(partial(I-yes))[0]>-1.e-13
    vacuum=labels.index(0)*(h+1)
    near(rho[vacuum,vacuum],abs(complex(*terms[-1][1:]))*1e-9 if first else 0)
    # Actual single-launch probabilities at all the published angles.
    p=np.exp(1j*np.outer(np.repeat(q,h),angles))
    ys=(p.conj()*((yes*rho.T)@p)).sum(axis=0)
    target=d+sum(1.e-9*(a*np.cos(j*angles)+b*np.sin(j*angles)) for j,a,b in terms)
    near(ys,target)
    err=max(abs(ys-means)/bars)
    assert err<2.911628
    return rho,yes,err


def tensor(X,swap):
    T=X.reshape((h,)*4)
    return T.transpose(1,0,3,2) if swap else T


def link(R,E):
    # Leave both signal legs open, trace the reference through the effect.
    return np.einsum("irks,ustr->iktu",R,E,optimize=True).reshape(I.shape)


def check_coefficients(left,right):
    # Every entry, both binary results, either choice of untouched bank,
    # and each nonzero Fourier slice of the phase on the connecting bank.
    allowed={0}|{s*j for j,a,b in terms for s in (1,-1)}
    for swap in (False,True):
        for positive in (True,False):
            kernels=[]
            for rho,yes,err in (left,right):
                R=tensor(rho,swap)
                E=tensor(yes if positive else I-yes,swap)
                mask=gaps[None,:,None,:]
                near(R*(~np.isin(mask,list(allowed))),0)
                kernels.append(np.asarray([link(R*(mask==j),E) for j in sorted(allowed)]))
            near(*kernels)
    print("Both orientations, both outcomes, all nine active Fourier slices agree entrywise.")


def laws(model,n):
    # relabel so the reference numbered i goes to reader i, and send
    # signal i to reader perm[i]. Each surviving link joins two signals.
    rho,yes,_=model
    Y=tensor(yes,False)
    Id=tensor(I,False)
    blocks=[]
    for i in range(n):
        ref=0.17*(2*i+1)
        sig=-.36*(i+1)**2
        z=np.exp(1j*(sig*np.repeat(q,h)+ref*np.tile(q,h)))
        R=tensor(rho*outer(z),False)
        blocks.append([link(R,Id-Y),link(R,Y)])
    result=[]
    for perm in permutations(range(n)):
        groups=[]
        for i in range(n):
            if any(i in g for g in groups):continue
            g=[i]
            while perm[g[-1]]!=i:g.append(perm[g[-1]])
            groups.append(g)
        values=[]
        for out in product(range(2),repeat=n):
            prob=1.
            for cycle in groups:
                # Matrix rows are source signal legs. Reader i joins the
                # source leg perm^{-1}(i), so multiply in reversed order.
                T=I
                for i in reversed(cycle):T=T@blocks[i][out[i]]
                prob*=np.trace(T)
            values.append(prob)
        values=np.asarray(values)
        near(values.imag,0)
        near(sum(values),1)
        assert min(values.real)>-1.e-12
        result.extend(values.real)
    return np.array(result)


if __name__=='__main__':
    a,b=matrix_model(True),matrix_model(False)
    print(f"Both models agree on 122 printed means within {max(a[2],b[2]):.7f} bars.")
    check_coefficients(a,b)
    size=0
    for n in range(1,5):
        p,r=laws(a,n),laws(b,n)
        near(p,r)
        size+=len(p)
    print(size,"probabilities checked across one through four copies, all relative permutations and outcomes.")
    print("Vacuum before readout distinguishes the pair at probability about 0.14844 versus zero.")
    
