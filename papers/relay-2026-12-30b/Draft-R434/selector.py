"""One-excitation implementation and the independent rate table of Menu."""
from math import ceil, log, log1p
from functools import reduce
import numpy as np
from scipy.linalg import expm
from menu import rounded_menu, BITS

I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
axes=[X,Y,Z]
def mul(*ops):
    return reduce(np.kron,ops)
def op(H,A,t):
    U=expm(-1j*t*H)
    return U.conj().T@A@U

def instrument(D,rates):
    size=6*len(rates)
    ident=np.eye(len(D))
    J=np.kron(np.eye(2*size),D)
    launch=np.zeros_like(J)
    E=mul(np.eye(size),(I-X)/2,ident)
    k=0
    for g in rates:
        for a in axes:
            P=mul(a,I)
            for s in (-1,1):
                sl=slice(8*k,8*k+8)
                J[sl,sl]+=g*mul(Z,P-s*ident)
                launch[sl,sl]=mul((I+X)/2,(ident+s*P)/len(D))/size
                k+=1
    assert abs(np.trace(launch)-1)<1e-13
    assert np.linalg.eigvalsh(launch).min()>-1e-14
    assert np.allclose(E@E,E)
    return J,launch,E

def spectral(D,rates,t):
    vals=[]
    for g in rates:
        for a in axes:
            P=mul(a,I)
            plus,V=np.linalg.eigh(D+g*P)
            minus,U=np.linalg.eigh(D-g*P)
            x=(plus[:,None]-minus[None,:])/(2*g)
            z=2*g*t
            diff=np.exp(1j*z*x)-np.cos(z)-1j*x*np.sin(z)
            vals.append(np.sum(abs(V.conj().T@U)**2*abs(diff)**2)/(4*len(D)))
    return np.mean(vals)

rates=np.array(rounded_menu())/2**BITS
tlist=[1.,1.01,3.2,11.,1053.,451203/16,65535.]
K=.51*Z+.43*X
for amp in [0.,.005,.23,7.]:
    D=mul(I,17*Y)+amp*mul(Z,Y)+amp**2*mul(Y,X)
    J,rho,E=instrument(D,rates[:2])
    for t in [1.,3.2,11.]:
        p=np.trace(rho@op(J,E,t))
        assert abs(p-spectral(D,rates[:2],t))<1e-10
    pmin=min(spectral(D,rates,t) for t in tlist)
    for T in [-.125,.25,.7]:
        err=max(np.linalg.norm(op(mul(K,I)+D,mul(a,I),T)-mul(op(K,a,T),I),'fro')/2
                for a in axes)
        for m in (1,3):
            z=4*abs(T)/m
            c2=(2+z)**2+z*z
            rhs=24*(m+np.ptp(np.linalg.eigvalsh(K))*abs(T))**2*c2*pmin
            assert err**2/16<=rhs+1e-12
    print(f"extra strength {amp:5.3f}, minimum red on seven selected waits {pmin:.8f}")
print("12 one-excitation density runs agreed with the independent spectral evaluation.")
print("The uniform lower bound over all waits is checked separately by menu.py.")
N=ceil(log(.05)/log1p(-1/384000))
assert N==1150360
print("Ideal trials for one spin, zero proposal, prediction horizon 1/4:",N)
print("Conditional risk upper bound at this count",round((1-1/384000)**N,10))
print("Constructed matrices only. No laboratory trial counts.")

# Check the interactive example against the independently diagonalized operator.
from pathlib import Path
import re
html=Path(__file__).with_name("index.html").read_text("utf8")
numbers=re.search(r"const rates=\[([0-9,]+)\]",html)[1]
assert [int(x) for x in numbers.split(',')]==list(rounded_menu())
A=mul(np.sqrt(5)/2*Z,I)
for r0 in [np.array([1.]),rates]:
    for t in [1.,2*np.pi,2*np.pi+1,11.5]:
        v=2*r0*t
        r=np.sqrt(1+1.25/r0**2)
        prob=np.mean(1-np.cos(v)*(1-1/r**2+np.cos(v*r)/r**2)-np.sin(v)*np.sin(v*r)/r)/3
        assert abs(prob-spectral(A,r0,t))<1e-10
    print("At 2 pi with",len(r0),"rates, independent red probability",round(spectral(A,r0,2*np.pi),8))
