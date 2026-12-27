"""Two-sided search for a sign failure. Exact ranks, sharp examples and stress tests."""
import numpy as np
import sympy as s
from fractions import Fraction as Q

def threshold(L,d):
    assert L>d>=1
    return np.sqrt((L-d)/(d*(L-1)))

# A pure stationary state, d/2 excited states. Phases in turns.
for d in (4,6,8,10,12,16,20,24,32,40):
    half=d//2
    phase=[Q(j,d+1)+(1 if j==1 else -1 if j==2 else 0) for j in range(1,half+1)]
    assert phase[0]>Q(1,4) and phase[1]<-Q(1,4)
    # All d nontrivial characters occur once, making their sum -1 for k not 0 mod d+1.
    assert sorted(a%1 for a in phase+[-x for x in phase])==[Q(j,d+1) for j in range(1,d+1)]
    F=s.eye(d+1)*(d+1)-s.ones(d+1)
    assert F*F==(d+1)*F and F.trace()==d*(d+1)  # scaled idempotent has exact rank d
    A=np.zeros((half+1,half+1))
    A[0,1:]=1
    A[1:,0]=1
    for k in range(-d,d+1):
        if k:
            assert (Q(1,4)+k*phase[0])*(Q(1,4)+k*phase[1])<0
        angles=np.array([float(Q(1,4)+k*p) for p in phase])
        U=np.diag(np.r_[1.,np.exp(2j*np.pi*angles)])
        h=(A@(U-U.conj().T)@A)[0,0]
        assert abs(h-(d if k==0 else -1)*1j)<1e-11
    assert abs(threshold(d+1,d)-1/d)<1.e-14
    print("sharp d=%d, Hilbert dimension %d, %d offsets, all magnitudes 1/%d of reference"%(d,half+1,2*d,d))

rng=np.random.default_rng(245)
count=0
for d in range(2,18):
    for _ in range(30):
        a=rng.standard_normal(d)+1j*rng.standard_normal(d)
        phase=rng.uniform(-np.pi,np.pi,d)
        if count%2==0:phase[-1]=phase[0]
        for L in (d+1,2*d+1,4*d+1):
            n=np.arange(1-L,L)
            vals=np.exp(1j*np.outer(n,phase))@a
            i=np.arange(L)
            T=vals[L-1+i[:,None]-i[None,:]]
            assert abs(np.trace(T))**2 <= d*np.sum(abs(T)**2)+1e-8
            assert max(abs(vals[n!=0]))+1e-10>=threshold(L,d)*abs(vals[L-1])
            count+=1
print(count,"complex tests, including repeated phases. Both lower bounds passed.")
# Robust exclusion for fractional calibrated errors.
b,c,err=Q(1),Q(3,100),Q(1,100)
minimum=(b-err)/(c+err)
assert 24<minimum<25
print("Observed 1, offsets at most 0.03, errors at most 0.01. Required d >=",minimum)
print("After 48 offsets this excludes d <= 24. A pure stationary model requires dimension >= 14.")
