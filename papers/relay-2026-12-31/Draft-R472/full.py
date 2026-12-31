"""R472. Full noncommuting transport, scalar spectral moments and failed controls."""
from itertools import product, combinations
import numpy as np
from walk import I2,I4,X,Y,Z,CHI,GAMMA,DIRAC,P,V,R,PHASE
from loops import random_unitary,pair_cost

def adj(u):
    return u.conj().T

def assert_close(x,y):
    np.testing.assert_allclose(x,y,rtol=0,atol=2.e-10)

def shifts(ts,gs=GAMMA):
    eye=np.eye(len(gs[0]))
    return [np.kron((eye+g)/2,t)+np.kron((eye-g)/2,adj(t)) for t,g in zip(ts,gs,strict=True)]

def kernel(ts,base):
    d=len(ts[0])
    return np.kron(CHI,np.eye(d))@(base*np.eye(4*d)-sum(shifts(ts)))

def hs2(a):
    return np.linalg.norm(a)**2/len(a)

def costs(ts):
    return sum(pair_cost(t,w) for t,w in combinations(ts,2))

def walk(ts):
    d=len(ts[0])
    eye=np.eye(d)
    chi=np.kron(CHI,eye)
    size=len(chi)
    s=np.zeros((5*size,5*size),complex)
    s[:size,:size]=chi
    for j,D in enumerate(shifts(ts),1):
        s[j*size:(j+1)*size,j*size:(j+1)*size]=-chi@D
    big=np.eye(len(s))
    u=PHASE*np.kron(R,eye)@(big+1j*s)/np.sqrt(2)
    assert_close(adj(u)@u,big)
    assert_close(s@s,big)
    return u

def test(ts):
    d=len(ts[0])
    total=costs(ts)
    costs4=sum(pair_cost(t,ts[3]) for t in ts[:3])
    moments=[]
    for r in product(np.exp(2j*np.pi*np.arange(3)/3),repeat=4):
        v=[z*t for z,t in zip(r,ts)]
        u=walk(v)/PHASE
        h=kernel(v,4)/8
        h2=h@h
        vals=np.linalg.eigvalsh(h)
        measured=(u+adj(u))-np.eye(len(u))
        assert_close(np.linalg.eigvalsh(measured),
                     np.sort(np.r_[np.repeat(vals,2),np.ones(6*d),-np.ones(6*d)]))
        m2=measured@measured
        assert_close(hs2(m2),3/5+2/5*hs2(h2))
        u2=u@u
        moments.append(np.trace(u2@u2)/len(u))
    assert_close(np.mean(moments), (np.mean(moments)).real)
    # Tr T4((1+h)/2) averaged within the signal has even part
    # -1/2+h^2+h^4/2. The two flat phases contribute 3/5.
    base=3/5+2/5*(-1/2+20/64+534/8192)
    from_tick=5*4096*(np.mean(moments).real-base)
    assert_close(from_tick,total)
    mass=kernel(ts,3)
    vals=np.linalg.eigvalsh(mass)
    gap=np.min(abs(vals))
    index=abs(np.sign(vals).sum())/2
    assert index*gap**4<=4.5*d*total+1e-12
    assert index*gap**2<=2*np.sqrt(6)*d*np.sqrt(costs4)+1e-12
    print("unitary register",d,"loop cost %.9f recovered via fourth tick %.9f"%(total,from_tick))

def rest(rng):
    for d in (1,2,3,5):
        ts=[random_unitary(rng,d) for _ in range(3)]
        h0=kernel(ts+[np.eye(d)],4)
        b=3*np.eye(d)-sum((x+adj(x))/2 for x in ts)
        for m in (0,.16,-.82,np.pi):
            h=kernel(ts+[np.exp(1j*m)*np.eye(d)],4)
            assert_close(h@h,h0@h0+2*(1-np.cos(m))*np.kron(I4,np.eye(d)+b))
            assert np.min(abs(np.linalg.eigvalsh(h)))>=abs(2*np.sin(m/2))-1.e-10
    print("16 mass identities passed including noncommuting spatial links")
    # Opposite orientations mixed by spatial transport, equal folded masses.
    t=.6
    r=np.diag(np.exp(1j*np.array([t,-t])))
    ts=[X,I2,I2,r]
    assert_close(r+adj(r),2*np.cos(t)*I2)
    assert_close(costs(ts),2*np.sin(t)**2)
    h=kernel(ts,4)
    h0=kernel(ts[:3]+[I2],4)
    wrong=h0@h0+2*(1-np.cos(t))*np.kron(I4,2*I2-X)
    assert np.linalg.norm(h@h-wrong)>.1
    print("fixed folded mass, sign swap, fourth cost %.9f, clean identity fails"%costs(ts))

def counter():
    # Unknown devices with incorrect probe angles or grading assumption.
    c=np.kron(Z,I2)
    m=[np.kron(I2,a) for a in [X,Y]]
    t=[c/2+1j*np.sqrt(3)*v/2 for v in m]
    j=c@np.kron(I2,Z)
    def signed(gs,chi,links,J):
        for x in links: assert_close(x@adj(x),np.eye(len(x)))
        tag=np.kron(chi,J)
        n=len(gs)
        a=(sum(shifts(links,gs))-(n-1)*np.eye(len(tag)))/(2*n-1)
        f=adj(a)@a
        # In both examples A is normal.
        assert_close(a@adj(a),f)
        return [np.trace(tag@g).real/len(tag) for g in [f,f@f]]
    assert_close(signed([X,Y],Z,t,j),[0,2/27])
    fake=[1j*X,1j*Y,1j*(X+Z)/np.sqrt(2)]
    assert_close(signed([X,Y,Z],Z,fake,X),[0,-4/625])
    print("false positives: two controls without quarter turns 2/27, three without grading -4/625")

if __name__=="__main__":
    rng=np.random.default_rng(5472)
    for d in range(1,5):
        test([random_unitary(rng,d) for _ in range(4)])
    rest(rng)
    counter()
