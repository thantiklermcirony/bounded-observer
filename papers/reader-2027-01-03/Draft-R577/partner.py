"""R577. Spectral partners and onsite terms in the calibrated eight-mark family.
Run python -B partner.py with NumPy. The record identity is suppressed.
"""
from itertools import product
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
rng = np.random.default_rng(680577)
I = np.eye(2,dtype=complex)
X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]],complex)
Z = np.diag([1.,-1.])
O = 0*I
axes = [X,Y,Z]
J = np.eye(4)
P = np.vstack([I,I])/np.sqrt(2)
B = np.vstack([I,-I])/np.sqrt(2)
rays = list(product([-1,1],repeat=3))
pi = np.pi
def dag(a):
    return a.conj().T
def unit(a):
    return np.trace(a)/len(a)
def size(a):
    return np.mean(np.sum(abs(a)**2,axis=0))
def near(a,b,tol=4e-11):
    assert np.max(abs(a-b)) < tol, (a,b)
def rot(a,t):
    return np.cos(t)*I+1j*np.sin(t)*a
def coin(d):
    return P@dag(P) + B@d@dag(B)
def block(a,b):
    return np.block([[a,O],[O,b]])
def edge(r):
    i,j,k = r
    h = (I+i*X)@(I+j*Y)@(I+k*Z)/8
    return np.block([[O,h],[dag(h),O]])
def ary(d):
    c = coin(d)
    return np.array([edge(r)@c for r in rays])
def symbol(k,e):
    return np.einsum("n,nij->ij",np.exp(1j*np.array(rays)@k),e)
def speeds(k,d):
    e = ary(d)
    v = symbol(k,e)
    m = np.exp(1j*np.array(rays)@k)
    l = np.einsum("nk,n,nij->kij",rays,m,e)@dag(v)
    for a in l:
        near(a@a,J)
        near(a,dag(a))
    # Null vectors are read numerically, with no assumed basis for the contact.
    _,s,r = np.linalg.svd(v-J)
    f = dag(r)[:,s<1e-9]
    if f.shape[1]!=2:
        return f.shape[1],None,None
    t = dag(f)@l@f
    for a in t:
        near(unit(a),0.)
    g = np.array([[unit(u@w).real for u in t] for w in t])
    sign = unit(t[0]@t[1]@t[2]).imag
    return f.shape[1],g,sign

def cones():
    # Solve the reduced plus equations at all candidate special points.
    tally = [0,0,0,0]
    for x,z in product(np.arange(4)*pi/2,repeat=2):
        u = symbol(np.array([x,pi/2,z]),ary(I))
        root = block(rot(X,x),rot(Z,z)@Y)
        L = dag(P)@(J-dag(u))@root
        left = np.stack([L[:,:2].ravel(),L[:,2:].ravel()],axis=1)
        mat = np.array([[np.cos(x),1j*np.cos(x)],[1j*np.cos(z),np.cos(z)],
                        [1j*(np.sin(x)-np.sin(z)),np.sin(x)+np.sin(z)]])
        near(dag(left)@left,dag(mat)@mat)
        null = np.linalg.svd(left)[1][-1]<1e-9
        typ = int(abs(np.sin(x))>.5)+int(abs(np.sin(z))>.5)
        assert null == (typ>0)
        if not null:
            tally[0]+=1
            continue
        d = I if typ==1 else -I
        n,g,b = speeds([x,pi/2,z],d)
        assert n==2
        near(g,np.eye(3))
        near(b,-1.)
        tally[typ]+=1
    print("Special plus equations at y=pi/2. No solution %d, D=I %d, D=-I %d."%tuple(tally[:3]))
    for t in np.linspace(-pi,pi,65):
        d = rot(X,-2*t)
        n,g,b = speeds([t,pi/2,pi/2],d)
        assert n==2
        u = np.cos(t)**2+np.sin(t)**4
        near(g,np.diag([1.,u,u]))
        near(b,-u)
    print("65 displaced opposite cones match both the metric and signed determinant.")
    def ring(d):
        vs = [symbol([x,0,0],ary(d)) for x in [0,2*pi/3,-2*pi/3]]
        return np.concatenate([np.linalg.eigvals(v) for v in vs])
    # Nine untwisted isospectral completions. Class multiplicities by site response.
    tally = np.zeros(3,dtype=int)
    for m,n in product(range(3),repeat=2):
        d = np.exp(2j*pi*m/3)*rot(X,-2*pi*n/3)
        near(np.poly(ring(d)),np.poly(ring(I)))
        p = (1-unit(d).real)/2
        near(p,[0,.75,.375][(m!=0)+(n!=0)])
        tally[(m!=0)+(n!=0)]+=1
        assert (abs(np.linalg.det(d)-1)<1e-10)==(m==0)
    print("Isospectral count by 0, 3/4 and 3/8 return",tally.tolist())
    # Compare complete lists including repeated eigenvalues via polynomial.
    d = rot(X,-2*pi/3)
    near(np.poly(ring(d)),np.poly(ring(I)))
    p = (1-unit(d).real)/2
    n,g,b = speeds([pi/3,pi/2,pi/2],d)
    near(g[1,1],13/16)
    near(p,.75)
    print("Isospectral pair. Hidden return %.6f, transverse speed %.9f, orientation %.6f."%(p,g[1,1]**.5,b))
    for _ in range(144):
        d = random_d()
        v = symbol([pi/2,pi/2,0.],ary(d))
        near(dag(B)@v@v@B,d)
        # Full site tests and ring tests use different detectors.
        e = ary(d)
        h = sum(e[-1-i]@e[i] for i in range(8))
        A = ((np.trace(d)-1)*I-d)/4
        near(h,P@A@dag(P)-B@A@d@dag(B))
        p = (1-unit(d).real)/2
        near(size(h@P),p/4)
        ret = sum(np.linalg.matrix_power(symbol([x,pi/2,0],e),2)
                  for x in [0,2*pi/3,-2*pi/3])/3
        near(size(ret@P),p)
    print("144 random hidden unitaries match both detectors and the fixed partner test.")

def random_d():
    a = rng.normal(size=4)
    a = a/np.linalg.norm(a)
    return np.exp(1j*rng.uniform(-pi,pi))*(a[0]*I+1j*sum(c*s for c,s in zip(a[1:],axes)))
def local(L,d,kind="free",full=False):
    sites = [v for v in product(range(L),repeat=3) if v[0]%2==v[1]%2==v[2]%2]
    c = coin(d)
    f = np.exp(1j*rng.uniform(-pi,pi,(L,L)))
    if kind=="plus":
        f[:]=1
    elif kind=="real":
        for x,z in product(range(L),repeat=2):
            f[x,z] = 1j**(x+z)
    elif kind=="minus":
        for x,z in product(range(L),repeat=2):
            f[x,z] = (-1j)**z
    ns,ms,ab,ds,ek,eh = {},{},0j,0.,0.,0.
    u = unit(d)
    r = abs(u)
    t = abs(u.real)
    for v in sites:
        x,y,z = v
        s = (-1)**((x+y)//2)
        a = s*Y@sum(f[(x+i)%L,z]*(I+i*X)/2 for i in (-1,1))
        b = s*X@sum(f[x,(z+i)%L].conjugate()*(I+i*Z)/2 for i in (-1,1))
        n = block(a,b)
        m = n@c
        ns[v],ms[v] = n,m
        near(m@dag(m),J)
        h,k = (a+b)/2,(a-b)/2
        ab+=unit(dag(a)@b)
        ds+=size(m-dag(m))
        hk = size(k@d-dag(k))
        hh = .5*(size(h-dag(h))+size(h@d-dag(h@d)))
        near(size(m-dag(m)),hk+hh)
        assert hk>=2*(1-r)*size(k)-1e-11
        assert hh>=2*(r*r-r*t)*size(h)-1e-11
        ek+=hk
        eh+=hh
    nsite = len(sites)
    near(ab/nsite,0.)
    mu = ds/nsite
    assert ek/nsite>=1-r-1e-11 and eh/nsite>=r*r-r*t-1e-11
    assert mu>=1-r+r*r-r*t-1e-11
    assert mu>=1-t-(1-t)**2/4-1e-11
    if (kind=="plus" or kind=="minus") and t>1-1e-13:
        near(mu,0.)
    e = ary(d)
    if full:
        vmat = np.zeros((4*nsite,4*nsite),complex)
        mmat = vmat.copy()
    for i,v in enumerate(sites):
        if full:
            mmat[4*i:4*i+4,4*i:4*i+4] = ms[v]
        for idx,q in enumerate(rays):
            w = tuple((a+b)%L for a,b in zip(v,q))
            near(dag(e[-1-idx])@ms[v],dag(ms[w])@e[idx])
            if full:
                j = sites.index(w)
                vmat[4*j:4*j+4,4*i:4*i+4]+=e[idx]
    if full:
        a,b=.8,.6
        wmat = a*vmat+1j*b*mmat
        near(dag(wmat)@wmat,np.eye(4*nsite))
        baseline = (1+unit(vmat@vmat).real)/2
        measured = (1+unit(wmat@wmat).real)/2
        near(measured-a*a*baseline,b*b*mu/4)
        near(baseline, .5-np.linalg.det(d-I).real/16)
        if kind!="free":
            for k in range(1,8):
                q = a*(vmat+dag(vmat))/2
                pred = np.cos(k*np.arccos(np.linalg.eigvalsh(q)))
                wk = np.linalg.matrix_power(wmat,k)
                near(np.sort(pred),np.linalg.eigvalsh((wk+dag(wk))/2))
            print("Saturation D=%s. V baseline %.6f, W reading %.6f, defect %.6f."%(kind,baseline,measured,mu))
    return mu
if __name__=="__main__":
    cones()
    for t in np.linspace(-pi,pi,37):
        d = rot(X,t)
        kind = "real" if np.cos(t)>=0 else "minus"
        near(local(4,d,kind),1-abs(np.cos(t)))
    print("37 X-rotations attain the optimal rest-test discrepancy.")
    local(4,I,"plus",True)
    local(4,-I,"minus",True)
    for L,nrep in [(4,48),(8,8)]:
        for i in range(nrep):
            d = random_d() if i%2 else np.exp(1j*rng.uniform(-pi,pi))*I
            local(L,d,full=(L==4))
        print("Period %d. %d arbitrary phase fields checked on every directed edge."%(L,nrep))
    print("48 complete finite matrices also tested the two-tick interference identity.")
