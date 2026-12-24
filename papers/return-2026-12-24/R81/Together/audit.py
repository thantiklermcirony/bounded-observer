"""Audit the head with a hidden, randomly chosen sign on each of the three source pairs."""
import sys
from pathlib import Path
from math import comb
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from flint import arb as R,ctx
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Baseline'))
from machine import words,gates,keys
if not __debug__:
    raise RuntimeError('Enable assertions')
ctx.prec=210
xs=list(product(range(2),repeat=3))
N=1417
M=192
K=14

def columns(s,t):
    # Strip an overall phase on each input column. Output fields are spent k,l and returned.
    c,h,z=R(3).sqrt()/2,R(1)/2,R(1)/R(2).sqrt()
    def coeff(i,j,k,c,h):
        return ((1-k) if i==0 else k) if i==j else (c if i==k else h)
    rays={}
    for x in xs:
        i,j,a=x
        ray={}
        for k,l in product(range(2),repeat=2):
            b=i+j-k
            if b not in [0,1] or a+b-l not in [0,1]:continue
            P=coeff(i,j,k,c,h)*coeff(a,b,l,z,z)
            v=(1+(-1)**k*s*R(6).sqrt()/6)*(1+(-1)**l*t*R(6).sqrt()/4)
            ray[k,l,a+b-l]=P*v.sqrt()/4
        rays[x]=ray
    return rays

def spectrum(s,t,which,axis,tag):
    rays=columns(s,t)
    def overlap(x,y):
        return sum((v*rays[y].get(k,0) for k,v in rays[x].items()),R(0))
    vals=[]
    for x in xs:
        a=overlap(x,x)
        if axis==0:
            # -Z on the complementary idler has sign (-1)^x.
            vals.append(a/48 if (-1)**x[which]==tag else R(0))
        elif x[which]==x[1]:
            vals.append(a/96)
        elif x[which]==0:
            y=list(x)
            y[which],y[1]=y[1],y[which]
            y=tuple(y)
            b=overlap(y,y)
            w=overlap(x,y)
            r=((a-b)**2+4*w*w).sqrt()
            vals.extend([(a+b+r)/192,(a+b-r)/192])
    assert len(vals)==8 and all(v>0 or v==0 for v in vals)
    vals.sort(key=float,reverse=True)
    # Strictly ordered or tied within an interval. A rounded order cannot certify the total.
    # Bound every order statistic by sorting enclosing rational endpoints separately.
    lo=[int((v*10**25).lower().floor().unique_fmpz()) for v in vals]
    hi=[int((v*10**25).upper().ceil().unique_fmpz()) for v in vals]
    return [[Q(a,10**25) for a in sorted(seq,reverse=True)] for seq in (lo,hi)]

def direct():
    G=list(gates())
    C=[i for i,x in enumerate(words) if all(x[k]!=x[k+3] for k in range(3))]
    V=np.zeros((3840,8),complex)
    V[np.array(C)*M]=np.eye(8)
    for U in G[3:]:V=U@V
    A=V.reshape(20,M,8).transpose(1,0,2)
    return np.linalg.svd(A,compute_uv=False)**2/8

def check():
    eig=direct()
    L,U=[],[]
    for a,b,j,t in product(keys,keys,range(6),[1,-1]):
        l,u=spectrum(a[0],b[0],0 if j<3 else 2,j%3,t)
        L.append(l);U.append(u)
    np.testing.assert_allclose(eig,np.array(L,float),rtol=2e-12,atol=2e-14)
    ranks=Counter(sum(v>0 for v in row) for row in L)
    assert ranks=={4:64,8:128}
    assert sum(map(sum,L))<=1<=sum(map(sum,U))
    assert max(max(b-a for a,b in zip(l,u)) for l,u in zip(L,U))<=Q(2,10**25)
    print('All 192 interval spectra matched direct gate singular values. Ranks 4 (64) and 8 (128).')
    def values(rows):
        S=sum(x[0] for x in rows)
        cap=sum(sum(x[:3])+x[3]*Q(11,16) for x in rows)
        return S,cap
    Slo,clo=values(L)
    Shi,chi=values(U)
    assert Q('.862240505192')<clo<=chi<Q('.862240505193')
    assert Q('.343626751052')<Slo<=Shi<Q('.343626751053')
    print('One hidden input success strictly between .862240505192 and .862240505193.')
    print('Sum of leading eigenvalues strictly between .343626751052 and .343626751053.')
    R14=Q(comb(N,15),N*M**K)
    assert Slo**K>Q(32004,10**11) and R14*Shi**K<Q(32315,10**11)
    print('14 hidden inputs. Sequential lower %.12g. Block upper %.12g.'%(float(Slo**K),float(R14*Shi**K)))
    for k in (1,14):
        n=16
        while comb(n,k+1)<n*(M*8)**k:n+=1
        print('Certain online recovery with hidden inputs. %d rounds require at least %d cells.'%(k,n))
        assert n==(3073 if k==1 else 11276)
        assert all(comb(n,i+1)>=n*(M*8)**i for i in range(1,k+1))
    print('Shell ratios and integer thresholds passed.')

if __name__=='__main__':
    check()
