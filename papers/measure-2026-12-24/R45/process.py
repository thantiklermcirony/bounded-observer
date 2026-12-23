"""R45. Reconstruct the visible process from one static field and preparation.
Python 3.12 + NumPy. Direct simulation versus reconstruction. No shot noise.
"""
import numpy as np
from math import pi
from functools import reduce
from numpy.polynomial import Chebyshev, Polynomial
rng=np.random.default_rng(42345)
X=np.array([[0.,1],[1,0]])
Z=np.diag([1.,-1.])
I=np.eye(2)
B=np.array([[1,1],[1,-1]])/np.sqrt(2)
plus=B[:,0]
a=.25
def kron(*args):
    return reduce(np.kron,args)
def direct(P,Q,rho,N=16):
    h=np.eye(len(P))
    H=kron(Z,I,P)+kron(I,Z,Q)+a*kron(X,I,h)
    e,U=np.linalg.eigh(H)
    V=U.conj().T@np.kron(kron(plus,plus)[:,None],h)
    rows=[]
    for j in range(N+1):
        W=U@(np.exp(2j*pi*j/4*e)[:,None]*V)
        y=(W@rho@W.conj().T).reshape(2,2,len(P),2,2,len(P))
        vis=np.trace(y,axis1=2,axis2=5)
        first=2*B@vis[:,0,:,0]@B
        second=2*np.trace(vis,axis1=0,axis2=2)[0,1]
        rows.append([first[1,1].real,first[1,0].imag,second.imag])
    return np.array(rows)
def recover(rows,verbose=False):
    # Extract moments of the positive tilted measure. Stop on rank loss.
    m=[]
    for k,F in enumerate(rows[1:,0],1):
        p=Chebyshev.basis(k).convert(kind=Polynomial)
        poly,rem=divmod(Polynomial([1])-p,Polynomial([1,-1]))
        m.append((F-np.dot(poly.coef[:-1],m))/poly.coef[-1])
        if k%2:
            d=(k-1)//2
            H=np.array([[m[i+j] for j in range(d+1)] for i in range(d+1)])
            vals=np.linalg.eigvalsh(H)
            if vals[0]<2e-11: break
    else:
        raise ValueError('need more observations')
    r={}
    if d:
        c=np.linalg.solve(H[:-1,:-1],-H[:-1,-1])
        nodes=Polynomial([*c,1]).roots()
        assert np.isreal(nodes).all()
        omega=np.linalg.solve(np.vander(nodes,d,increasing=True).T,m[:d])
        for z,f in zip(nodes,omega):
            lam=np.arccos(z)/pi
            y=(lam*lam-.25-a*a)/(2*a)
            # Tolerance only for well-separated test instances.
            if abs(y)>=.5 or .25-y*y<1e-6 or f<=0:
                raise ValueError('unresolved endpoint or invalid weight')
            key=round(float(y*y),7)
            if key not in r:r[key]=np.zeros(4)
            mass=2*lam**2*f/((1-z)*(.25-y*y))
            r[key][0]+=mass
            r[key][1]+=mass*y
    tau=np.arange(max(1,4*d)+1)*pi/2
    kernels=[]
    for q in r:
        l,h=np.sqrt(.25+a*a+2*a*np.array([-np.sqrt(q),np.sqrt(q)]))
        L,R=np.sin(l*tau)/l,np.sin(h*tau)/h
        kernels.extend([.5*(np.cos(l*tau)*R+L*np.cos(h*tau)),-L*R])
    if kernels:
        ans=np.linalg.lstsq(np.array(kernels).T,rows[:len(tau),1],rcond=None)[0]
        for j,q in enumerate(r):r[q][2:]=ans[2*j:2*j+2]
    interior=render(r)
    z=0 if not r else direct(*interior,1)[1,2]
    r[.25]=np.array([1-sum(t[0] for t in r.values()),(rows[1,2]-z)/2,0.,0.])
    if abs(sum(v[0] for v in r.values())-1)>1e-9:
        raise ValueError('lost spectral mass')
    test=render(r)
    if np.linalg.eigvalsh(test[2]).min() < -1e-7:
        raise ValueError('reconstructed state violates positivity')
    replay=direct(*test,len(rows)-1)
    if not (np.allclose(rows[:,:2],replay[:,:2],atol=1e-10,rtol=0)
            and abs(rows[1,2]-replay[1,2])<1e-10):
        raise ValueError('insufficient spectral resolution for replay')
    if verbose:
        print('First Hankel rank loss d =',d,'last sample index',len(tau)-1)
        for q in sorted(r): print('q',q,'mass, <Q>, <P>, <-iPQ>',np.round(r[q],8))
    return r
def join(blocks):
    n=sum(len(x) for x in blocks)
    out=np.zeros((n,n),complex)
    b=0
    for x in blocks:
        out[b:b+len(x),b:b+len(x)]=x
        b+=len(x)
    return out
def render(r):
    if not r:return None
    A=[];D=[];R=[]
    for q,(m,y,x,b) in r.items():
        p=.25-q
        A.append(np.sqrt(p)*X)
        D.append(np.sqrt(q)*Z)
        state=m*I
        if p: state=state+X*x/np.sqrt(p)
        if q: state=state+Z*y/np.sqrt(q)
        if p*q: state=state-1j*X@Z*b/np.sqrt(p*q)
        R.append(state/2)
    return join(A),join(D),join(R)
def physical(angles):
    def rand(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    A=join([np.sqrt(.25-q)*X for q in angles])
    D=join([np.sqrt(q)*Z for q in angles])
    n=len(A)
    U=np.linalg.qr(rand(n))[0]
    R=rand(n)
    rho=R@R.conj().T
    return U@A@U.conj().T,U@D@U.conj().T,rho/np.trace(rho)
def moments(P,Q,rho):
    q,U=np.linalg.eigh(Q@Q)
    W={}
    for key in np.unique(q.round(7)):
        V=U[:,q.round(7)==key]
        W[key]=np.array([np.trace(V.conj().T@rho@A@V).real
                        for A in (np.eye(len(P)),Q,P,-1j*P@Q)])
    if .25 not in W:W[.25]=np.zeros(4)
    return W
def word(data,seq):
    P,Q,rho=data
    w=rho
    for s in seq:w=(2*(P+s*Q))@w
    return np.trace(w)
def history(data,controls):
    P,Q,rho=data
    state=kron(np.outer(plus,plus),np.outer(plus,plus),rho)
    for W,t,op in controls:
        H=kron(Z,I,P)+kron(I,Z,Q)+np.kron(W,np.eye(len(P)))
        e,U=np.linalg.eigh(H)
        T=np.kron(op,np.eye(len(P)))@(U*np.exp(2j*pi*t*e))@U.conj().T
        state=T@state@T.conj().T
    return np.trace(state.reshape(4,len(P),4,len(P)),axis1=1,axis2=3)
def check():
    worst=0.
    for i in range(60):
        angles=[[0,.04,.16,.25],[.25],[0],[.04,.04,.25],[.09,.2025],[.16,0,.25]][i%6]
        old=physical(angles)
        obs=direct(*old,20)
        rr=recover(obs,i==0)
        ref=moments(*old)
        assert set(rr)==set(ref),(rr,ref)
        new=render(rr)
        delta=max(np.max(abs(rr[q]-ref[q])) for q in ref)
        delta=max(delta,np.max(abs(direct(*new,20)-obs)))
        for _ in range(10):
            seq=rng.choice([-1,1],size=rng.integers(1,18))
            delta=max(delta,abs(word(old,seq)-word(new,seq)))
        controls=[]
        for _ in range(4):
            W=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            op=kron(I,np.diag([1.,rng.random()]))
            controls.append(((W+W.conj().T)/5,rng.random(),op))
        delta=max(delta,np.max(abs(history(old,controls)-history(new,controls))))
        assert delta<2e-6,(i,delta)
        worst=max(worst,delta)
    print('60 hidden models, 600 word expectations and 60 four-step controlled histories passed')
    print('maximum discrepancy %.3g'%worst)
    q=.24999999
    near=direct(np.sqrt(.25-q)*X,np.sqrt(q)*Z,np.diag([1.,0.]),4)
    try:
        recover(near)
    except ValueError as e:
        print('near-endpoint counterexample safely rejected:',e)
    else:
        raise AssertionError('unresolved endpoint silently merged')
if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable assertions')
    check()
