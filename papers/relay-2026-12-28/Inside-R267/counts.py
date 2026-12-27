"""Local position statistics and measurement-only reconstruction."""
from math import cos,sin,pi
import numpy as np
from math import sqrt
def walk(c,p,ang):
    s=sqrt(1-c*c)
    C=np.array([[c,s],[s,-c]])
    H=np.array([[0,np.exp(1j*ang)],[np.exp(-1j*ang),0]])
    q=sqrt(1-p)
    return {1:q*np.diag([1.,0.])@C,0:1j*sqrt(p)*H@C,-1:q*np.diag([0.,1.])@C}

def batch(U,V,L,T,width):
    pairs=[(i,j,np.kron(A,B)) for i,A in U.items() for j,B in V.items()]
    state={(-L,L):np.eye(4)}
    result={}
    for t in range(1,T+1):
        nxt={}
        for (x,y),M in state.items():
            for i,j,D in pairs:
                k=(x+i,y+j)
                nxt[k]=nxt.get(k,0)+D@M
        for x,y in list(nxt):
            if 0<=y-x<width:
                result[t,x,y]=np.linalg.norm(nxt.pop((x,y)))**2/4
        state=nxt
    return result

def free(U,T):
    a={0:np.eye(2)}
    out=[]
    for _ in range(T):
        b={}
        for j,X in a.items():
            for i,V in U.items():
                b[i+j]=b.get(i+j,0)+V@X
        a=b
        out.append({k:np.linalg.norm(x)**2/2 for k,x in b.items()})
        assert abs(sum(out[-1].values())-1)<1e-12
    return out

def measurements(U):
    y,z=free(U,2)
    return y[0],z[-2]+z[2],z[-1]+z[1]

def infer(data,eps=2.e-11):
    # Synthetic calculations only. eps is a rounding allowance, not a fit.
    p,f,o=data
    q=1-p
    if not (np.all(np.isfinite(data)) and 0<=p<1 and f>=0 and o>=0):
        raise ValueError("Nonfinite or invalid probability")
    if f>q*q*(1+eps) or (p==0 and o!=0):
        raise ValueError("Impossible two-step count")
    c=min(1.,sqrt(f)/q)
    s2=1-c*c
    x=o/(2*p*q)-1 if p else s2
    if abs(x)>s2+eps:
        raise ValueError("Odd-site count inconsistent with the step")
    x=max(-s2,min(s2,x))
    y=sqrt(max(0.,s2*s2-x*x))
    d2=o/(4*q)-p*c*c/2
    return c,p,x,y,max(0.,d2)

def rebuild(data,sign=1):
    c,p,x,y,_=infer(data)
    return walk(c,p,0.5*np.arctan2(sign*y,x))

def sense(s,t):
    c,p,x,y,_=infer(s)
    b,r,u,v,_=infer(t)
    m=p*(1-p)*r*(1-r)/4
    return m*(3+2*(x+u+x*u)),2*m*y*v

def tilt(U,rng):
    A=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    g,m=rng.normal(size=2)
    return {j:np.exp(1j*(g+j*m))*A@x@A.conj().T for j,x in U.items()}

def one(U,V):
    return batch(U,V,1,2,1)[2,0,0]

def maxerr(X,Y):
    assert set(X)==set(Y)
    return max(abs(X[k]-Y[k]) for k in X)

def history(U,V,L,T):
    # Select one branch from a sequence of real position masks.
    w={(-L,L):np.eye(4)}
    for t in range(1,T+1):
        a={}
        for (x,y),M in w.items():
            for i,A in U.items():
                for j,B in V.items():
                    k=(x+i,y+j)
                    if (k[0]+3*k[1]-t)%7==0:
                        continue
                    a[k]=a.get(k,0)+np.kron(A,B)@M
        w=a
    return {k:np.linalg.norm(M)**2/4 for k,M in w.items()}

def tests():
    rng=np.random.default_rng(267)
    print("Individual counts p, f, o. Same figures for either orientation.")
    U=walk(.6,.3,pi/4)
    V=walk(.8,.15,pi/6)
    W=walk(.8,.15,-pi/6)
    for M in U,V,W:
        print(" ".join("%.10f"%x for x in measurements(M)))
    for s,t in zip(free(V,40),free(W,40)):
        assert maxerr(s,t)<1e-12
    print("Joint arrival at the middle on tick two")
    print("orientation aligned %.12f, reversed %.12f"%(one(U,V),one(U,W)))
    assert abs(one(U,V)-one(U,W))>.005
    trials=0
    for _ in range(40):
        params=[(*rng.uniform(.06,.91,2),rng.uniform(-pi,pi)) for _ in range(4)]
        group=[tilt(walk(*par),rng) for par in params]
        data=list(map(measurements,group))
        for (c,p,h),d in zip(params,data):
            exp=[c,p,(1-c*c)*cos(2*h),(1-c*c)*abs(sin(2*h)),p*(1-c*c)*cos(h)**2]
            np.testing.assert_allclose(infer(d),exp,atol=2e-10,rtol=0)
        signs=[1]
        for j in range(1,len(group)):
            z=one(group[j-1],group[j])
            m,t=sense(data[j-1],data[j])
            assert abs(abs(z-m)-t)<1e-12 and t>1.e-11
            signs.append(signs[-1]*(1 if z<m else -1))
        rec=[rebuild(d,h) for d,h in zip(data,signs)]
        for i in range(4):
            for j in range(i+1,4):
                for w in (1,2):
                    s=batch(group[i],group[j],2,5,w)
                    t=batch(rec[i],rec[j],2,5,w)
                    assert maxerr(s,t)<1e-10
                    trials+=1
        assert maxerr(history(*group[::2],1,4),history(*rec[::2],1,4))<1.e-10
    print("40 random four-species reconstructions from 3 joint tests each.")
    print(trials,"pair schedules, 40 extra mask histories. All resolved probabilities agree.")
    for c,p,h in [(1.,.23,.52),(0.,.54,.16),(.8,0.,.9),(.8,.2,0.),(.6,.3,pi/2)]:
        U=walk(c,p,h)
        s=measurements(U)
        V=rebuild(s)
        for a,b in zip(free(U,8),free(V,8)):
            assert maxerr(a,b)<1e-12
    for bad in [(0.,.36,.001),(.2,.7,0.),(.2,.36,0.),(.3,.19,.8),(1.,0.,0.)]:
        try:
            infer(bad)
        except ValueError:
            continue
        raise AssertionError("Inadmissible data accepted")
    print("Boundary controls and five rejected triples passed.")

if __name__=="__main__":
    tests()
