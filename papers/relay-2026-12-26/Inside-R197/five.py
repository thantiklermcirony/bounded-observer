"""Two fixed families of protected lines. All integrations here use finite grids."""
import itertools
import numpy as np
from math import sqrt
from fractions import Fraction as Q

# Recover F by exact interpolation from the sign product formula.
def F(P,y,z,a=2,b=1,M=1,m=1):
    s,d=y+z,y-z
    S=4*M*M+2*a*a*(P*P+(P-s)**2)
    T=4*m*m+b*b*(s*s+d*d)
    H,L=a**4*(2*P-s)**2,b**4*d*d
    return s*s*(H-L)**2+(T-S)*(T*H-S*L)

def rank(rows):
    B=[list(map(Q,r)) for r in rows]
    i=0
    for j in range(len(B[0])):
        t=next((l for l in range(i,len(B)) if B[l][j]),None)
        if t is None:continue
        B[i],B[t]=B[t],B[i]
        for l in range(i+1,len(B)):
            c=B[l][j]/B[i][j]
            B[l]=[u-c*v for u,v in zip(B[l],B[i])]
        i+=1
    return i

for par in ((2,1,1,1),(3,1,2,1),(5,4,1,3),(7,2,5,3)):
    for size in range(1,6):
        rows=[[F(P,h,h,*par) for h in range(7)] for P in range(30,30+size)]
        assert rank(rows)==size
print("20 exact rank tests. Five distinct shell polynomials require five dimensions.")

def profiles(n):
    h,wt=np.polynomial.legendre.leggauss(n)
    y,z=np.meshgrid(h*5,h*5)
    y,z=y.ravel(),z.ravel()
    g0=(5*np.sqrt(np.outer(wt,wt)).ravel())*np.exp(-.5*(y*y+z*z))
    t=np.arange(-2,3)
    f=np.linalg.solve(np.vander(t,5,increasing=True),np.array([F(p,y,z) for p in t]))
    return y,z,g0,f.T*((y+z)**2*g0)[:,None]

def data(P,step,env,lam=1.e-6):
    y,z,g0,U0=env
    E=np.hypot(1,2*P)
    R=np.hypot(1,2*(P-y-z))
    B,C=np.hypot(1,y),np.hypot(1,z)
    K=R+B+C
    starts=np.arange(0,5,step)
    x=P**starts
    scale=np.linalg.norm(x)
    x=x/scale
    U=U0[:,starts].copy()
    if step==2:U[:,:2]+=P*U0[:,[1,3]]
    # Use the seven remaining factors, including at exact degeneracy.
    factors=[]
    diff=4*(y+z)*(2*P-y-z)/(E+R)
    for i,j,l in itertools.product((-1,1),repeat=3):
        if (i,j,l)!=(-1,-1,-1): factors.append((diff if i==-1 else E+R)+j*B+l*C)
    y0=g0*np.prod(factors,axis=0)/scale
    assert np.linalg.norm(U@x-(E-K)*y0)<1e-8*max(1,np.linalg.norm(U@x))
    t=U.T@y0
    L=np.outer(t,x)+np.outer(x,t)-(t@x)*np.outer(x,x)
    H=E*np.eye(len(x))-lam**2*L
    psi=np.r_[x,lam*y0]
    psi/=np.linalg.norm(psi)
    return E,K,lam*U,H,psi

for step in (1,2):
    errors=[]
    lower=[]
    overlaps=[]
    for n in (7,12,19):
        env=profiles(n)
        for P in (-25.,-3.,-1.723,0.,1.,1.723064542174,1.8,2.1,4.,20.,250.):
            E,K,V,H,psi=data(P,step,env)
            A=np.block([[H,V.T],[V,np.diag(K)]])
            errors.append(np.linalg.norm(A@psi-E*psi)/E)
            lower.append(np.linalg.eigvalsh(A)[0]/E)
            overlaps.append(.5*abs(psi[0]+psi[len(H)-1])**2)
            assert np.linalg.matrix_rank(V)==len(H)
    assert max(errors)<1.e-11 and min(lower)>.25 and min(overlaps)>.1
    print("%d profiles. 33 finite blocks. Relative residual below 1e-11. Minimum energy / line %.5f. Least fixed-port weight %.5f."%(len(H),min(lower),min(overlaps)))
    env=profiles(41)
    for P in np.geomspace(.1,500,28):
        delta=.0001*max(1,P)
        Ep,Kp,Vp,Hp,_=data(P+delta,step,env)
        Em,Km,Vm,Hm,_=data(P-delta,step,env)
        assert np.linalg.norm(Vp-Vm,2)/(2*delta)<2
        assert np.linalg.norm(Hp-Hm,2)/(2*delta)<3
print("56 derivative samples passed. Bounds on the full line are analytical.")

# The initial stronger setting made the three-profile version nonpositive.
worst=0
for n in (7,12,19):
    env=profiles(n)
    for P in (-25.,-3.,-1.723,0.,1.,1.723064542174,1.8,2.1,4.,20.,250.):
        E,K,V,H,psi=data(P,2,env,lam=3.e-6)
        A=np.block([[H,V.T],[V,np.diag(K)]])
        w=np.linalg.eigvalsh(A)[0]/E
        if w<worst: worst=w; point=(n,P)
assert worst<-.4
print("Failure retained. Coupling 3e-6 instead of 1e-6, n=%d P=%.2f, energy / line %.5f."%(*point,worst))

# Integer checks on the explicit Gaussian continuum estimates in Profiles.md.
import math
assert 4*260**2+96*(12*256+84*4)<600000
assert 2**15*4*(1+math.factorial(8))<73000**2
assert 5*2400000*73000<10**12
assert 6**3*12**4*73000<4*10**11
assert Q(1,2)-Q(1,10)-3*Q(1,10)*Q(4,100)>Q(38,100)
assert Q(1,10)/(1+Q(4,100)**2)>Q(99,1000)
print("Gaussian estimates. At 1e-13 the continuum energy floor exceeds 0.38 times the line.")
