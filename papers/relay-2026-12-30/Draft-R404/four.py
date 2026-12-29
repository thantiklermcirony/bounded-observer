"""Four.md. Full state comparisons, stability and a three-visit obstruction."""
import numpy as np
from math import sqrt

rng=np.random.default_rng(40401)
def dag(a):
    return a.conj().T
def projector(u):
    return np.outer(u,u.conj())
def norm(a):
    return np.linalg.norm(a,2)
def chk(a,b):
    np.testing.assert_allclose(a,b,rtol=0.,atol=2e-10)
def unitary(n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(x)[0]
def traceNorm(x):
    return np.sum(abs(np.linalg.eigvalsh(x)))
def ray(x):
    return np.linalg.eigh(x)[1][:,-1]
def op(k,x):
    return sum(v@x@dag(v) for v in k)
def swap(x,y):
    # Tr[(x tensor y) Swap], evaluated by explicit contractions.
    return float(np.einsum('ij,ji',x,y).real)
def table(states):
    return np.array([[swap(x,y) for x in states] for y in states])

r=1/sqrt(3)
s=sqrt(2/3)
U=np.array([[r,-s],[s,r]])
v=np.column_stack([np.linalg.matrix_power(U,j)[:,0] for j in range(4)])
P=[projector(w) for w in v.T]
G=table(P)
chk(G[0],[1,1/3,1/9,25/27])
chk(3*P[0]-P[1]+P[2]-3*P[3],np.zeros((2,2)))

def assess(k,launch,a):
    states=[launch]
    rates=[]
    for _ in range(3):
        y=op(k,states[-1])
        rates.append(np.trace(y).real)
        states.append(y/rates[-1])
    delta=np.max(abs(table(states)-G))
    assert delta<.001
    eps=max(abs(sqrt(t)-sqrt(a)) for t in rates)
    x=ray(states[0])
    y=ray(states[2])
    y=-y*np.exp(-1j*np.angle(np.vdot(x,y)))
    y-=np.vdot(x,y)*x
    W=np.column_stack([x,y/np.linalg.norm(y)])
    ideals=[W@p@dag(W) for p in P]
    d=np.array([1,240,6,9])*delta
    actual=1-np.array([swap(states[i],ideals[i]) for i in range(4)])
    assert np.all(actual<=d+1e-11),(delta,actual,d)
    h=np.sqrt(2*d[:3])+np.sqrt(2*d[1:]*rates)+eps
    bound=(1+sqrt(a))*sqrt(1.5)*(np.hypot(h[0],h[2])+sqrt(1.5)*
          (h[0]+h[2]+2*h[1]/sqrt(3)))
    # Check a maximally entangled probe and random probes on the fitted plane.
    largest=0
    I=np.eye(2)
    prod=[np.kron(m@W,I) for m in k]
    target=np.kron(sqrt(a)*W@U,I)
    for state in [np.eye(2).reshape(-1)/sqrt(2)]+[unitary(4)[:,0] for _ in range(6)]:
        err=traceNorm(op(prod,projector(state))-projector(target@state))
        largest=max(largest,err)
        assert err<bound+1e-10
    return delta,largest,bound

def trial(n,a,leak,mix,loss):
    W=unitary(n)
    main=np.eye(n,dtype=complex)
    main[:2,:2]=U
    if n>=3:
        # A weak coherent rotation out of the plane after each continuation.
        extra=np.eye(n)
        extra[1,1]=extra[2,2]=np.cos(leak)
        extra[1,2]=-np.sin(leak)
        extra[2,1]=np.sin(leak)
        main=extra@main
    # State-dependent survival, an incoherent error, and a mixed launch.
    D=np.eye(n)
    D[0,0]-=loss
    k=[sqrt(a*(1-mix))*W@main@D@dag(W),sqrt(a*mix)*unitary(n)]
    launch=(1-mix)*projector(W[:,0])+mix*np.eye(n)/n
    return assess(k,launch,a)

def triple():
    x=np.linalg.cholesky(np.array([[1.,r,1/3],[r,1.,r],[1/3,r,1.]]))
    b=np.column_stack((x[0],x[1],np.cross(x[0],x[1])))
    c=np.column_stack((x[1],x[2],np.cross(x[1],x[2])))
    turn=c@np.linalg.inv(b)
    chk(dag(turn)@turn,np.eye(3))
    chk(np.linalg.det(x@x.T),4/9)
    for sign in (-1,1):
        c[:,2]=sign*np.cross(x[1],x[2])
        turn=c@np.linalg.inv(b)
        found=table([projector(np.linalg.matrix_power(turn,j)@x[0]) for j in range(4)])
        chk(found[:3,:3],G[:3,:3])
        assert np.max(abs(found-G))>.01
        print(f"Third-level example det={sign:+d}: first 3 visits agree, fourth overlap {found[0,3]:.8f}.")

if __name__=='__main__':
    triple()
    rows=[]
    for n in [2,3,5,9]:
        for a in [.2,.8,1.]:
            delta,err,_=trial(n,a,0.,0.,0.)
            assert max(delta,err)<1e-10
            for mag in (1e-4,1e-3,3e-3,5e-3):
                for _ in range(5):
                    rows.append(trial(n,a,*([mag,mag**2,mag**2]*rng.random(3))))
    assert max(x for x,_,_ in rows)>1e-5
    assert max(x for _,x,_ in rows)>1e-4
    print("12 exact and 240 noisy models in dimensions 2, 3, 5, 9.")
    print("All fitted overlap bounds passed. 1764 reference probe comparisons passed.")
    for delta in [1e-10,1e-8,1e-6]:
        h=np.sqrt(2*delta*np.array([1,240,6,9]))
        a,b,c=h[:3]+h[1:]
        upper=2*sqrt(1.5)*(np.hypot(a,c)+sqrt(1.5)*(a+c+2*b/sqrt(3)))
        print(f"Unit survival, delta={delta:.0e}, unnormalized trace norm bound {upper:.6f}.")
