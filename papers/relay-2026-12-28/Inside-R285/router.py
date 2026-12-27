"""One-pass coherent transport on two charge intervals.
Symbols use two occupation bits. Both diagonal zero steps are distinct.
Q_y means a classical measurement of the routed letter, never the input.
"""
from math import sin,cos,pi,log,ceil,sqrt
from functools import lru_cache
from itertools import product
import numpy as np

steps=(-1,0,0,1)

def check(a,b):
    assert np.max(abs(np.asarray(a)-np.asarray(b)))<5e-12, (a,b)

def lam(d):
    return cos(pi/(2*(d+2)))**2

def h(lo,hi,x):
    return sin(pi*(x-lo+1)/(hi-lo+2)) if lo<=x<=hi else 0.

@lru_cache(None)
def row(lo,hi,x):
    assert lo<=x<=hi
    a=np.array([h(lo,hi,x+i) for i in steps])/(4*lam(hi-lo)*h(lo,hi,x))
    check(a.sum(),1)
    return a

@lru_cache(None)
def route(d,w,y,delta,R=None):
    # X is the received running excess. Y is the emitted running excess.
    R=2*d if R is None else R
    x=y+delta
    assert 0<=delta<=w and -R<=x<=R and -R-w<=y<=R
    a=row(-R,R,x)
    b=row(-R-w,R,y)
    u=np.r_[0,a.cumsum()]
    v=np.r_[0,b.cumsum()]
    C=np.maximum(0,np.minimum(u[1:,None],v[None,1:])-np.maximum(u[:-1,None],v[None,:-1]))
    for i,s in enumerate(steps):
        for j,z in enumerate(steps):
            if not 0<=delta+s-z<=w:
                assert C[i,j]<2e-13
                C[i,j]=0.
    check(C.sum(axis=0),b)
    check(C.sum(axis=1),a)
    Q=np.divide(C,a[:,None],out=np.zeros_like(C),where=a[:,None]>0)
    check(Q.sum(axis=1),(a>0).astype(float))
    return Q

def ratio(d,w,n,R=None):
    R=2*d if R is None else R
    c=h(-R,R,0)/(h(-R,R,d)*h(-R-w,R,0))
    return c*(lam(2*R)/lam(2*R+w))**n

def length(d,w,eps=1/128):
    assert 1<=w<=d
    return ceil(log(2/eps)/log(lam(4*d+w)/lam(4*d)))

def update(d,w,y,v,j):
    """Each column is a memory delta and an input symbol. Select output j,
    project in each new memory charge, then erase the redundant letters.
    v is the conditional unnormalized ideal transport vector in delta.
    Caller handles charge exits separately.
    """
    R=2*d
    G=np.zeros((w+1,(w+1)*4))
    for delta in range(w+1):
        if -R<=y+delta<=R:
            Q=route(d,w,y,delta)
            for i,s in enumerate(steps):
                if Q[i,j]>0:G[delta+s-steps[j],4*delta+i]=sqrt(Q[i,j])
    u=np.tile(v[:,None],(1,4)).ravel()
    t=G*u
    wgt=np.linalg.norm(t,axis=1)
    B=np.divide(t,wgt[:,None],out=np.zeros_like(t),where=wgt[:,None]>0)
    C=G*B
    check(C@u,wgt)
    return G,C,wgt

def exercise(d,w,n):
    # Direct recursion over every prefix and emitted transcript with nonzero mass.
    count=0
    largest=0.
    def visit(y,v,paths,t):
        nonlocal count,largest
        active=np.zeros(4*(w+1))
        for g in range(w+1):
            if -2*d<=y+g<=2*d:
                active[4*g:4*g+4]=[abs(y+g+s)<=2*d for s in steps]
        sumQ=np.zeros_like(active)
        for j,z in enumerate(steps):
            g,c,tv=update(d,w,y,v,j)
            norm=(g*g).sum(axis=0)
            sumQ+=norm
            assert np.min(np.linalg.eigvalsh(np.diag(norm)-c.T@c))>-4e-12
            ii,kk=np.nonzero(c)
            assert all(r+z==k//4+steps[k%4] for r,k in zip(ii,kk))
            if not np.any(tv):continue
            # Any fixed input word has exactly one running charge.
            new=[]
            for x,weight,amp in paths:
                for i,s in enumerate(steps):
                    a=x-y
                    b=a+s-z
                    if 0<=b<=w:
                        p=g[b,4*a+i]**2
                        if p>0:
                            new.append((x+s,weight*p,amp*c[b,4*a+i]))
            # For every input the compressed row coefficient must be
            # Q(path)/sqrt(sum Q), not sqrt(Q(path)).
            mass=np.zeros(w+1)
            ideal=np.zeros(w+1)
            for x,p,amp in new:
                b=x-y-z
                mass[b]+=p
                ideal[b]+=amp
                assert abs(amp*tv[b]-p)<5e-12
            check(mass,tv**2)
            check(ideal,tv)
            if t+1==n:
                count+=1
                final=sum(p for x,p,amp in new if abs(x)<=d)
                assert final<=ratio(d,w,n)+2e-11
                largest=max(largest,final)
            else:visit(y+z,tv,new,t+1)
        check(sumQ,active)
    visit(0,np.eye(w+1)[0],[(0,1.,1.)],0)
    return count,largest

def random_replay(d,w):
    rng=np.random.default_rng(2850+100*d+w)
    n=length(d,w)
    assert ratio(d,w,n)<=1/128
    # Forward propagation of Q(y | x) and an independently normalized reverse
    # law, avoiding enumeration of input paths for a fixed long transcript.
    v=np.eye(w+1)[0].copy()
    reverse=v.copy()
    y=0
    for _ in range(n):
        j=rng.choice(4,p=row(-2*d-w,2*d,y))
        z=steps[j]
        v=update(d,w,y,v,j)[2]
        nxt=np.zeros(w+1)
        for a,prob in enumerate(reverse):
            if prob==0:continue
            for i,s in enumerate(steps):
                b=a+s-z
                if 0<=b<=w:
                    x=y+a
                    nxt[b]+=prob*route(d,w,y,a)[i,j]*row(-2*d,2*d,x)[i]/row(-2*d-w,2*d,y)[j]
        y+=z
        reverse=nxt
        check(sum(reverse),1)
    test=0.
    for i,val in enumerate(v**2):
        if abs(y+i)<=d:
            test+=val
            check(val*h(-2*d,2*d,y+i)/h(-2*d,2*d,0),
                  (lam(4*d)/lam(4*d+w))**n*h(-2*d-w,2*d,y)/h(-2*d-w,2*d,0)*reverse[i])
    assert test<=1/128+1e-11

if __name__=='__main__':
    cells=0
    for d in range(1,16):
        for w in range(1,d+1):
            for x in range(-2*d,2*d+1):
                for a in range(w+1):
                    route(d,w,x-a,a)
                    cells+=1
            n=length(d,w)
            assert ratio(d,w,n)<=1/128
    print(cells,'reachable and boundary coupling tables verified, D=1..15.')
    for d,w,n in [(1,1,5),(2,1,4),(2,2,5),(3,2,4),(4,3,4)]:
        num,largest=exercise(d,w,n)
        print('D w n',d,w,n,'nonempty routed words',num,'largest ideal mass',round(largest,8))
    for d,w in [(1,1),(2,1),(2,2),(4,2),(5,5)]:random_replay(d,w)
    print('Five long transcripts checked against reverse propagation.')
