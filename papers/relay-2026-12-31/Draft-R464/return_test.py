"""Closed finite model. Validate detection by direct launches and by Parseval."""
from math import ceil, log, log1p, pi
from itertools import product
import numpy as np
from finite import S, factors, examples, symbol, acoustic
from erasure import centered

r=.5
L=4
weights=[(1-r)*r**j for j in range(L-1)]+[r**(L-1)]
def close(x,y):
    assert np.max(abs(x-y))<3.e-10

def choices(d):
    for u in np.eye(d):
        yield u,2/((d+2)*d)
    for signs in product((-1.,1.),repeat=d):
        yield np.array(signs)/np.sqrt(d),d/((d+2)*2**d)

def norm2(x):
    return np.sum(abs(x)**2)/len(x)

def mark(F):
    return sum(w*(np.linalg.norm(F@u)**2-abs(u@F@u)**2)
               for u,w in choices(len(F)))

def signals(A,k):
    d=len(A[0])
    m=symbol(A,k)
    lam,H=np.linalg.eigh(m)
    assert lam.min()>=-1.e-12 and lam.max()<pi**2
    w=np.sqrt(np.maximum(lam,0))
    z=0.
    for j,b in enumerate(weights,1):
        y=np.cos(j*w)
        F=(H*y)@H.T
        a=mark(F)
        close(a,d/(d+2)*np.var(y))
        z+=a*b
    return z

def real_space(A,n=4):
    # Construct the full incidence operator on 64 vertices, without momenta.
    d=len(A[0])
    basis=np.eye(d)
    indices=np.arange(n**3).reshape(n,n,n)
    I=np.eye(n**3)
    C=np.vstack([np.kron(I-I[np.roll(indices,tuple(-s),axis=(0,1,2)).ravel()],b)
                 for s,b in zip(S,factors(A))])
    val,Q=np.linalg.eigh(C.T@C)
    cols=[]
    for a in range(4):
        x=np.zeros(n**3)
        x[0]=1.
        if a<3:
            x[indices.swapaxes(0,a)[:,0,0]]=1/np.sqrt(n)
        cols.append(x)
    probs=np.zeros(4)
    for j,b in enumerate(weights,1):
        F=(Q*np.cos(j*np.sqrt(np.maximum(0.,val))))@Q.T
        for u,mass in choices(d):
            proj=basis-np.outer(u,u)
            for a,x in enumerate(cols):
                state=(F@np.kron(x,u)).reshape(-1,d)
                probs[a]+=b*mass*np.linalg.norm(state@proj)**2
    return probs

def grid(A,n=4):
    d=len(A[0])
    prob=np.zeros(4)
    for k in product(2*pi*np.arange(n)/n,repeat=3):
        mass=np.append((np.array(k)==0)/n**2,1/n**3)
        prob+=mass*signals(A,k)
    line,point=prob[:3].mean(),prob[3]
    Z=0.
    for a in range(3):
        for v in product([0,1],repeat=2):
            if any(v):
                match=(np.delete(S,a,axis=1)==v).all(axis=1)
                assert match.sum()==2
                Z+=norm2(centered(A[match].sum(axis=0)))
    omega=np.sqrt(4*np.linalg.eigvalsh(A)[:,-1].sum())
    assert omega<pi
    eta=(1-r)*d/(d+2)*(np.sin(omega)/(2*omega))**2
    assert line>=2*eta*Z/3-1.e-10
    assert point>=2*eta*sum(norm2(centered(a)) for a in A)-1.e-10
    for p in product([0,1,-1],repeat=3):
        x=np.array(p)
        assert norm2(centered(acoustic(A,x))) <= (x@x)**2*3*line/eta+1.e-10
    return prob

def shots(p):
    if p<1.e-12: return "zero"
    n=ceil(log(.05)/log1p(-p))
    assert (1-p)**n<=.05<(1-p)**(n-1)
    return str(n)

def run():
    print("r=0.5 cap=4, side=4, random omitted label, unmodified profiles")
    print("model       P_line      P_point     launches for >=95% chance of a mark (line, point)")
    for name,A in examples().items():
        y=grid(A)
        close(y,real_space(A))
        l,p=y[:3].mean(),y[3]
        assert (l>1.e-10)==(name=="split")
        assert (p>1.e-10)==(name!="scalar")
        print(f"{name:10s} {abs(l):.8f}  {abs(p):.8f}    {shots(l)}, {shots(p)}")
    rng=np.random.default_rng(727)
    count=0
    for d in range(2,6):
        for i in range(5):
            z=rng.normal(size=(7,d,d))
            A=z@z.transpose(0,2,1)+np.eye(d)
            A*=.6/np.linalg.eigvalsh(A)[:,-1].sum()
            y=grid(A)
            if i==0:
                close(y,real_space(A))
            count+=1
    print("additional noncommuting random models",count,"incl. four direct spatial checks")
    print("one-sided 95%% limit after 10000 misses %.9f"%(1-.05**.0001))
    close(np.cos(2*pi/6),np.cos(10*pi/6))
    print("alias at count two verified")

if __name__=="__main__":
    run()
