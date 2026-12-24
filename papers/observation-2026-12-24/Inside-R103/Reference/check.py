"""Integer certificates and diagnostic calculations. Python 3.12 + NumPy."""
from math import isqrt, sqrt, cos, pi
import numpy as np

assert __debug__
w = [884,3094,4760,4250,2380,833,168,15]
pairs = [a*b for a,b in zip(w,w[1:])]
assert sum(w)==16384
def below(a,b,unit):
    return isqrt(a*unit**2)//b
F=10**15
L=[below(x,16384,F) for x in pairs]
C=sum(L[1:])+below(4*99*pairs[0],100*16384,F)
assert 834792647*10**6<C<C+7<834792648*10**6
print('1% classical ceiling in (0.834792647, 0.834792648).')
# Exact rest comparison via cos(pi/7) < .91 and cos(pi/8) > .92.
# Largest root for cos(pi/7) solves 8x^3-4x^2-4x+1=0.
assert 8*91**3-4*91**2*100-4*91*100**2+100**3>0
assert (4*92**2-2*100**2)**2 < 2*100**4
assert 91*(sum(L)+7)<100*C and 92*sum(L)>100*(C+7)
print('Rest, 6 and 7 levels: %.9f %.9f.'%tuple(
    sum(sqrt(x) for x in pairs)/16384*cos(pi/(D+1)) for D in (6,7)))
def squarefree(q):
    i=2
    while i*i<=q:
        while q%(i*i)==0:q//=i*i
        i+=1
    return q
q=[3*m*m+65 for m in range(2,10)]
assert list(map(squarefree,q))==[77,23,113,35,173,53,257,77] and q[7]==4*q[0]
unit=10**9
hs=sorted([1+below(x,32768,unit) for x in pairs],reverse=True)
print('Moving, upper half-weights in billionths:',*hs)

def bound(hs,N,step,cut):
    # Grid of upper endpoints for z=1/(1+pivot). Integer denominators.
    m=60000
    t=2*np.arange(N+1,dtype=np.int64)-N
    z=m//2+(m*(2*t*N*N+3*t**3))//(10*N**3)
    assert z[0]==0 and z[-1]==m and (np.diff(z)>0).all()
    assert 2*m*m*max(hs)<2**63 and step*m*m<2**63
    cap=10**7
    prev=np.array([cap,1],dtype=np.int32)
    s=0
    for d,h in enumerate(hs):
        s+=2*h
        # Deficit grid. An upper-rounded budget can only lower a cost bound.
        b0=s//step+1
        grid=np.arange(1,b0+1,dtype=np.int32)
        keep=(grid*step<=88000000) | ((grid*step<=200000000)&(grid%10==0)) | (grid%50==0)
        keep[-1]=True
        grid=grid[keep] if d+1<len(hs) else np.array([(s-cut+step-1)//step],dtype=np.int32)
        assert grid.min()>0 and s+step<2**31
        T=np.zeros((N+1,len(grid)),dtype=np.int32)
        for k in range(1,N+1):
            if k==1:
                T[k]=1
                continue
            x=z[:k]
            y=z[k-1]
            num=h*(x*y+(m-x)*(m-y)-2*(m-x)*y)
            den=step*(m-x)*y
            offset=-((-num)//den)
            assert abs(offset).max()+b0 < 2**31
            idx=grid[None,:]+offset[:,None].astype(np.int32)
            np.clip(idx,0,len(prev)-1,out=idx)
            T[k]=np.minimum(cap,(T[:k]+prev[idx]).min(axis=0))
        if d+1==len(hs):return int(T[-1,0])
        prev=np.r_[np.int32(cap),T[-1]][np.searchsorted(np.r_[0,grid],np.arange(0,b0+1))]

def trial():
    # Positive trial amplitudes for an induced ellipsoid, no eigensolver.
    a=np.array(0,dtype=np.int64)
    for x in [100,43,36,52,116]:
        b=isqrt(1645//x)+1
        v=np.arange(-b,b+1)
        a=a[...,None]+x*v**2
    u=np.argwhere(a<1645).T
    def f(r):
        return np.where(r<1645,(1825-r)*(8225-3*r),0)
    v=f(a[tuple(u)])
    assert len(v)==18925 and len(v)*(1825*8225)**2<2**63
    norm=int(v@v)
    numer=0
    for d in range(5):
        j=u.copy()
        j[d]+=1
        numer+=L[d]*int(v@f(a[tuple(j)]))
    assert numer>(C+7)*norm
    print('Moving ellipsoid, %d energies. Score above %.9f.'%(len(v),(numer*10**9//(F*norm))/10**9))
trial()
D=bound(hs,400,50000,834792647)
assert D==10061,D
print('Required distinct moving reference energies: at least',D)
