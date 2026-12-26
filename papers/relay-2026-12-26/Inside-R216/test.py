"""R216 analytical forecasts and synthetic timing tests. Requires NumPy.
Runs arithmetic on the formulas, without solving the continuum PDE.
"""
from itertools import combinations
from math import sqrt, pi
import numpy as np

def factors(p,g):
    return sqrt(1-2*g*p*p),sqrt(1-2*g*(1-p)**2)

def fraction(ratio,g,exponent):
    lo,hi=0.,1.
    for _ in range(62):
        p=(lo+hi)/2
        u,v=factors(p,g)
        if p*(v/u)**exponent < ratio*(1-p):lo=p
        else:hi=p
    return (lo+hi)/2

def invert(z,g,r):
    p=fraction(r*z,g,2)
    u,v=factors(p,g)
    return (z*u/v)**2

def forecast(tau,tr,g,r,n):
    a=tau[0],tau[1]*r
    p=fraction(a[1]/a[0],g,1)
    f=factors(p,g)
    mass=[x/y for x,y in zip(a,f)]
    assert abs(mass[1]/sum(mass)-p)<1e-12
    rate=[x*y for x,y in zip(tau,f)]
    ratio=rate[1]/rate[0]
    cost=sum(x*y for x,y in zip(a,f))
    K=pi**2*sum(x*y for x,y in zip(mass,tr))/2
    length=(8*K*n/(3*g))**.2
    err=K/length**2 + g*length**3/(4*n)
    e=[sqrt(2*err/x) for x in a]
    m=1-2*g
    lower=[t*max(sqrt(m),s-d) for t,s,d in zip(tau,f,e)]
    upper=[t*min(1.,s+d) for t,s,d in zip(tau,f,e)]
    assert abs(invert(ratio,g,r)-(tau[1]/tau[0])**2)<1e-11
    return ratio,lower[1]/upper[0],upper[1]/lower[0],err,sum(a)-cost

def lab(G,alpha,b,B,clock,offset):
    # Generate data by solving the positive transit root separately
    # for each directed edge. Recover the forms from readings only.
    nodes=np.vstack([np.zeros(3),np.eye(3)])
    edges=list(combinations(range(4),2))
    T=np.zeros((2,6,2))
    for i in range(2):
        M=np.linalg.inv(G[i])
        w=b-alpha[i]
        for l,(j,k) in enumerate(edges):
            for h,(s,t) in enumerate(((j,k),(k,j))):
                r=B@(nodes[t]-nodes[s])
                roots=np.roots([w@M@w-1,2*r@M@w,r@M@r])
                assert min(roots)<0<max(roots)
                T[i,l,h]=clock*max(roots)+offset[t]-offset[s]
    R=np.zeros((2,3,3))
    for i,dist in enumerate(T.mean(axis=2)**2):
        R[i]=np.diag(dist[:3])
        for l,(j,k) in enumerate(edges[3:],3):
            R[i,j-1,k-1]=R[i,k-1,j-1]=(dist[j-1]+dist[k-1]-dist[l])/2
        assert np.linalg.eigvalsh(R[i])[0]>0
    skew=(T[:,:,0]-T[:,:,1])/2
    # Difference eliminates offsets. The first three edges set the basis.
    D=(skew[0]-skew[1])[:3]
    for l,(j,k) in enumerate(edges):
        assert abs(D@(nodes[k]-nodes[j])-skew[0,l]+skew[1,l])<1e-11
    return R,D,np.linalg.det(R[0])/np.linalg.det(R[1]),skew[0,:3]-offset[1:]+offset[0]

def radar(R,D,V):
    return ((1+D@V)**2-V@R[1]@V)/(1-V@R[0]@V)

def centre(G,alpha,b):
    u,v=[1-(b-z)@np.linalg.solve(H,b-z) for z,H in zip(alpha,G)]
    assert min(u,v)>0
    return v/u

def checks():
    print("Independent phases, gamma=1/4, equal charges 10^10")
    print("b   C        allowed squared rates      rate ratio     sufficient range      eps vs binding gain")
    for b in (0.,.3,.5,.7,sqrt(4/7),.8,.95):
        s=b*b
        c=(1-s/4)/(1-s)
        z,l,h,e,gap=forecast([sqrt(1-s),sqrt(1-s/4)],[3-s,12-s],.25,1,10**10)
        assert e<gap and l<=z<=h and .5*c<z*z<2*c
        if b==.8:assert l>1
        print(f"{b:.5f} {c:.6f}   ({c/2:.6f},{2*c:.6f})   {z:.7f}   [{l:.7f},{h:.7f}]   {e:.6f} < {gap:.6f}")
    count=0
    for t in (.01,.1,.5,.9,1.,1.1,1.8,2.,10.,100.):
        for r in (.1,.5,1.,5.,10.):
            for g in (.001,.1,.25,.38,.499):
                z=forecast([1/max(1,t),min(1,t)],[3.,3.],g,r,10**18)[0]
                assert 1-2*g < (z/t)**2 < 1/(1-2*g)
                if r==1 and t!=1:assert (t-1)*(z-t)>0
                count+=1
    print(count,"limiting rate and inverse checks")
    G=np.array([np.eye(3),4*np.eye(3)])
    B=np.array([[1.,-.1,.1],[.2,1.,.1],[.1,.3,1.]])
    offsets=np.array([-3.,5.,-4.,3.])
    for b in (0.,.5,sqrt(4/7),.8):
        R,D,J,_=lab(G,np.zeros((2,3)),np.array([b,0,0]),B,.67,offsets)
        rho=(4-b*b)/(1-b*b)
        eig=np.sort(np.linalg.eigvals(np.linalg.solve(R[1],R[0])).real)
        assert np.allclose(eig,[rho,rho,rho*rho/4],rtol=1e-10)
        assert abs(J-rho**4/4)<1e-8
        print("speed %.6f rho %.6f J %.6f"%(b,rho,J))

    rng=np.random.default_rng(216)
    for _ in range(160):
        H=rng.normal(size=(2,3,3))*.5
        G=H@H.transpose((0,2,1))+np.eye(3)
        alpha=rng.uniform(-.16,.16,(2,3))
        b,c=rng.uniform(-.30,.30,(2,3))
        B,C=np.eye(3)+rng.uniform(-.22,.22,(2,3,3))
        a,d=rng.uniform(.5,1.5,2)
        R,D,J,p=lab(G,alpha,b,B,a,offsets)
        _,_,J2,_=lab(G,alpha,c,C,d,-5*offsets)
        w=np.linalg.solve(B,c-b)
        V=w/(a-p@w)
        truth=centre(G,alpha,c)/centre(G,alpha,b)
        assert abs((J2/J)**.25-truth)<1e-10
        assert abs(radar(R,D,V)-truth)<1e-10
        # Normalized phase lag gradients computed from the two momenta.
        lags=[]
        for g,al in zip(G,alpha):
            A=g-np.outer(b-al,b-al)
            lags.append(-a*B.T@np.linalg.solve(A,b-al))
        assert np.linalg.norm(lags[1]-lags[0]-D)<1e-10
    print("160 pairs of tilted systems with different clocks, offsets and baselines passed.")
    # Omitting the last cross direction hides a perturbation.
    eye=np.eye(3)
    probes=[s*e for e in eye for s in (.1,-.1)]+[.1*(x+y) for x,y in combinations(eye,2)]
    second=eye.copy()
    second[1,2]=second[2,1]=.3
    ratios=[radar([eye,second],np.zeros(3),v) for v in probes]
    assert np.allclose(ratios[:-1],1) and ratios[-1]<.995
    print("Eight settings agree. Ninth C ratio %.9f"%ratios[-1])

if __name__=='__main__':checks()
