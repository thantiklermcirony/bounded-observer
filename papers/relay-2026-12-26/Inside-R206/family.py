"""R206. Discrete scattering and dimension-independent cost tests. Synthetic."""
import numpy as np
from itertools import product,combinations
from math import pi,atan,tan,asinh,sinh,sin,sqrt,tanh
rng=np.random.default_rng(206)
def near(x,y,tol=3e-10):
    assert np.max(np.abs(np.asarray(x)-y))<tol
def rand(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)
def B(r,v):
    return (sinh(r)-1j*v)/(sinh(r)+1j*v)
def S(r,l,j,a,b):
    return (-1 if l==j else B(r,a))*B(r,b)**2
def phase(u,l,a,b):
    v=1
    for i,j in combinations(range(len(l)),2):
        v*=S(abs(u[j]-u[i]),l[i],l[j],a,b)
    return v
def star(a,k):
    return asinh(a*tan(pi/(4*k)))
def error(a,R,k):
    return (1-sin(min(pi/2,2*k*atan(sinh(R)/a))))/2

# Full product over all physical pairs, then decode each logical reader.
def trial(a,b,R,k,N,bit,width):
    r=min(star(a,k),R)
    M=k*N
    assert width<r/3
    u=[r-width*rng.uniform(.1,.9)]
    u.extend(width*(np.arange(M)+rng.uniform(.1,.9,M))/M)
    states=list(product((0,1),repeat=N))
    wave=np.array([phase(u,[bit]+[i for i in state for _ in range(k)],a,b)
                   for state in states])/sqrt(2**N)
    F=np.array([[1,-1j],[1,1j]])/sqrt(2)
    decode=F
    for _ in range(N-1):decode=np.kron(decode,F)
    out=np.abs(decode@wave)**2
    near(out.sum(),1)
    marg=out@(np.array(states)!=bit)
    bound=M*(M+1)*(2/a+4/b)*width
    near(marg,error(a,R,k),bound+1e-11)
    joint=out[np.any(np.array(states)!=bit,axis=1)].sum()
    if R>=star(a,k):assert joint<=bound**2+1e-25
    return joint
cases=0
for a,k,N,bit in product((.06,.4,1.),(1,2,4),(1,3,5),(0,1)):
    for scale in (.3,.8,1.,1.2):
        for width in (0.,1e-5,1e-8):
            trial(a,.87,scale*star(a,k),k,N,bit,width)
            cases+=1
print(cases,"multi-reader scattering and joint-error tests passed.")
for k in (1,2,3,4):
    print("a=1, k=%d, critical rapidity %.9f, speed %.9f"%(k,star(1,k),tanh(star(1,k))))

# Random coherent label data entangled with momentum and a memory.
for _ in range(144):
    n=int(rng.integers(2,6))
    a=rng.uniform(.08,1.)
    modes=list(product((0,1),repeat=n))
    u=rng.normal(size=(8,n))
    state=rand((len(u),len(modes),2))
    state/=np.linalg.norm(state)
    def blocks(b):
        f=np.array([[phase(s,l,a,b) for l in modes] for s in u])
        X=(state*f[:,:,None]).reshape(len(u),-1)
        return X[:,:,None]*X[:,None,:].conj()
    near(blocks(.17),blocks(1.))
print("144 joint label and spectator density tables agree for distinct common phases.")
for a,b in product(np.linspace(.05,1.,25),repeat=2):
    r=asinh(1.)
    d=S(r,0,0,a,b)
    for param,z in [(a,S(r,0,1,a,b)/d),(b,d/S(0,0,0,a,b))]:
        px=abs(1+z)**2/4
        py=abs(1-1j*z)**2/4
        near(z,(2*px-1)+1j*(2*py-1))
    near(sqrt((1-sqrt(px))/(1+sqrt(px))),b)
    p=abs(1+S(r,0,1,a,b)/d)**2/4
    near(sqrt(p/(1-p)),a)
print("625 two-parameter inversions recovered a and b.")

# General controls in a direct sum of two vacuum memories and d excited modes.
# Vacuum memories span the part with adjustable overlap. Excitations all use
# the first memory. The unused second excited copy can be left unchanged.
def frame(P):
    Q,R=np.linalg.qr(P,mode="complete")
    for j in (0,1):Q[:,j]*=R[j,j]/abs(R[j,j])
    return Q
def controlled(d,fraction):
    h=np.exp(rng.uniform(-1.7,1.7,d))
    V=np.linalg.qr(rand((d,d)))[0]
    T=np.eye(d)-V
    W=T/np.sqrt(h[:,None]*h[None,:])
    L,s,Rh=np.linalg.svd(W)
    x=L[:,0]/np.sqrt(h)
    y=Rh[0].conj()/np.sqrt(h)
    x/=np.linalg.norm(x)
    y/=np.linalg.norm(y)
    a,b=[np.sum(h*abs(u)**2) for u in (x,y)]
    M=np.vdot(x,T@y)
    k=s[0]
    near(abs(M)/sqrt(a*b),k)
    assert np.linalg.norm(V*h[None,:]-h[:,None]*V)>1e-8
    # Seed, after the first query in the common inverse frame.
    E=fraction/k
    initial=min(1e-6,E/(2*b))
    f=np.r_[sqrt(1-initial),0,sqrt(initial)*y]
    P=np.column_stack([f,f])
    P[2:,1]=V@P[2:,1]
    r0=abs(np.vdot(*P.T))
    left=E-b*initial
    costs=np.full(2,b*initial)
    steps=0
    while left>1.e-13:
        z=np.vdot(*P.T)
        r=abs(z)
        if r<1.e-11:break
        c=min(left,r/k,min(a,b)*(1-r)/2)
        assert c>0
        p,q=c/a,c/b
        J=(z/r)*(abs(M)/M)
        m=(z-J*sqrt(p*q)*np.vdot(x,y))/sqrt((1-p)*(1-q))
        assert abs(m)<1+1e-12
        X=np.r_[sqrt(1-p),0,sqrt(p)*x]
        Y=np.r_[sqrt(1-q)*m,sqrt((1-q)*max(0,1-abs(m)**2)),J*sqrt(q)*y]
        Q=np.column_stack([X,Y])
        near(Q.conj().T@Q,P.conj().T@P)
        U=frame(Q)@frame(P).conj().T
        near(U.conj().T@U,np.eye(d+2))
        P=U@P
        near(P,Q)
        charged=h@(abs(P[2:,:])**2)
        near(charged,c)
        costs+=charged
        P[2:,1]=V@P[2:,1]
        near(np.vdot(*P.T),z*(1-k*c/r))
        left-=c
        steps+=1
        assert steps<2000
    near(abs(np.vdot(*P.T)),max(0,r0-k*(E-b*initial)),2e-9)
    assert max(costs)<=E+1e-9
    return abs(a-b)>1e-7,steps
runs=[controlled(d,t) for d,t,_ in product((2,3,6,10),(.01,.45,.95,1.,1.1),range(12))]
assert not any(x[0] for x in runs[:60])
assert all(x[0] for x in runs[60:])
print(len(runs),"nondiagonal examples passed. Equal test-vector costs in all 60 two-mode trials.")
print("All 180 trials with three or more excited modes had unequal test-vector costs.")
print("Common unitaries, both incident budgets and all intermediate overlaps checked.")
