"""Direct matrix checks for the reversal audit and an active two-level probe."""
import itertools
import numpy as np
from scipy.linalg import expm

I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
Y = -1j * Z @ X
up, down = (I + Z) / 2, (I - Z) / 2
I4, I8, I16 = (np.eye(n) for n in (4, 8, 16))
rng = np.random.default_rng(76109)

def close(u, v):
    assert np.max(np.abs(u - v)) < 3e-11

def signed(z, p, g):
    return ((1-1j*g)*z@p + (1+1j*g)*p@z)/2

def mat(n):
    return rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))

gains = [-2., -1., -.25, 0., .5, 1., 1.5, 2.]
ntest = 0
for n in [2,3,7]:
    for k in range(1,n):
        z = np.diag([1.]*k+[-1.]*(n-k))
        a = mat(n)
        p = a.conj().T @ a
        even = signed(z,p,0.)
        for g in gains:
            d = signed(z,p,g)
            close(d.conj().T, d)
            close(signed(-z,p,g), -d)
            close(d.conj(), signed(z,p.conj(),-g))
            echo = signed(z,d,-g)
            close(echo, even@z + g*g*(p-even@z))
            assert (np.max(abs(echo-p)) < 1e-10) == (abs(g) == 1.)
            assert (np.max(abs(d.conj()-signed(z,p.conj(),g))) < 1e-10) == (g == 0.)
            ntest += 1
print(ntest, "matrix cases. Label reversal, conjugation and reciprocal gain passed.")

# The bare example and a conserved reference. Order S,R,M,C.
P = I + X/2
close(signed(Z,P,1.), Z+Y/2)
assert np.linalg.eigvalsh(P)[0] > 0
z, x, yy = np.kron(Z,I), np.kron(X,I), np.kron(Y,Y)
token = np.kron(I,Y)
clock = 2*(I-X)
ref_energy = np.kron(I, clock)
ref_sign = np.kron(Y, I)
close(ref_sign @ ref_energy, ref_energy @ ref_sign)
close(ref_sign.conj(), -ref_sign)
close(ref_sign @ ref_sign, I4)
close(np.linalg.eigvalsh(ref_energy), np.array([0.,0.,4.,4.]))
close(expm(-1j*np.pi/4 * clock) @ up @ expm(1j*np.pi/4 * clock), down)

preps = [(I4+yy)/4, (I4-yy)/4, (I4+z)/4, (I4-z)/4, I4/4]
for rho in preps:
    close(rho.conj(),rho)
    assert np.linalg.eigvalsh(rho)[0] > -1e-12
    close(np.trace(rho),1.)
    close(np.trace(rho @ token), 0.)
    close(np.trace(rho.reshape(2,2,2,2), axis1=0, axis2=2), I/2)
for rho in preps[:2]:
    close(np.trace(rho.reshape(2,2,2,2), axis1=1, axis2=3), I/2)
close((preps[0]+preps[1])/2, preps[-1])
# A reversible real gate set suffices for the preparations.
basis = np.eye(4)
bell = [(basis[a]+s*basis[3-a])/np.sqrt(2) for a in [0,1] for s in [1,-1]]
for i, rho in enumerate(preps[:2]):
    rays = [v for v in bell if (-1)**i * np.vdot(v,yy @ v).real > .9]
    assert len(rays)==2
    close(sum(np.outer(v,v) for v in rays)/2, rho)

def motor(g):
    d = z + g * yy/2
    close(d @ d, (1+g*g/4)*I4)
    close(x @ d, -d @ x)
    h8 = np.kron(3*I4+x,I) + np.kron(I4+d,X)
    h16 = np.kron(h8,I) + np.kron(I8,clock)
    close(h16.conj(), h16)
    a16 = np.kron(token,I4)
    close(h16@a16, a16@h16)
    assert np.linalg.eigvalsh(h16)[0] > 0
    close(np.linalg.eigvalsh(h16)[0], 2-np.sqrt(2+g*g/4))
    return h16,d

def measured(h,t,prep=preps):
    u = expm(-1j*t*h)
    pointer = np.kron(I4,np.kron(down,I))
    tau = np.kron(I8,down)
    ps = []
    for rho in prep:
        out = u @ np.kron(rho,np.kron(up, up)) @ u.conj().T
        ps.append(np.trace(pointer@out).real)
        close(np.trace(tau@out), np.sin(2*t)**2)
        close(np.trace(pointer@tau@out), ps[-1]*np.sin(2*t)**2)
    return np.array(ps)

def ratio(ps):
    assert abs(ps[2]-ps[3]) > 1e-7
    return 2*(ps[0]-ps[1])/(ps[2]-ps[3])

print("Clock at pi/4. Columns g, p(+), p(-), up, down, inferred g.")
n=0
for g in gains:
    h,d = motor(g)
    r2 = 1+g*g/4
    w = np.sqrt(1+r2)
    for t in [0.,.05,.23,.6,np.pi/4,.97,1.8,-.75,5.]:
        c,s=np.cos(w*t),np.sin(w*t)/w
        counts = measured(h,t)
        forward = (1-(1-2*r2*s*s)*np.cos(2*t))/2
        contrast = c*s*np.sin(2*t)
        close(counts, forward + contrast*np.array([g/2,-g/2,1.,-1.,0.]))
        close(counts, measured(h,-t))
        if t:
            close(ratio(counts),g)
        else:
            close(counts, np.zeros(5))
        if t==np.pi/4:
            print("%+5.2f  %.8f  %.8f  %.8f  %.8f  %+.2f" %
                  (g,*counts[:4],round(ratio(counts), 9) if g != 0 else abs(round(ratio(counts), 9))))
            if g==1.:
                close(counts[:4],.5+np.sqrt(2)/12*np.array([1.,-1.,2.,-2.]))
                for signs in itertools.product([-1.,1.],repeat=4):
                    perturbed = counts[:4] + .01*np.array(signs)
                    assert abs(ratio(perturbed)-g) <= .08/abs(perturbed[2]-perturbed[3])
                    assert ratio(perturbed) > .8
        n += 1
    # A mixed interrogation time with common selection on the timing qubit.
    averaged = sum(q*measured(h,t)*np.sin(2*t)**2
                   for q,t in [(.2,.2),(.3,.54),(.5,.8)])
    close(ratio(.11+.73*averaged),g)
    # Effective equality under changing gain in one channel only.
    close(3*I16 + np.kron(x,I4) + np.kron(I4+z+(g*.5)*yy/2,np.kron(X,I))
          + np.kron(I8,clock), motor(.5*g)[0])
    # Removing the correlations leaves identical data in the two test rows.
    decorrelated = measured(h,np.pi/4,[I4/4,I4/4])
    close(decorrelated[0],decorrelated[1])
print(n, "direct 16-state evolutions and their reverses passed.")
print("Mixed times, common readout errors, 16 error corners and a false gain passed.")

# R75 central sites must rise from start to finish.
m = 18
def changes(x):
    return (max(x%2,m-abs(x))-max(x%2,abs(x)-m))//2
sites = [i for i in range(-m,m+1) if changes(i)]
assert sites==list(range(-16,17)) and sum(map(changes,sites))==153
edges = sorted({e for i in sites for e in (i-1,i)})
assert edges==list(range(-17,17))
# Count sign sectors by running totals for ending in + and ending in -.
ways = [1,1]
for i in sites:
    nxt = [0,0]
    for a,b in itertools.product([0,1],repeat=2):
        if a==b:
            nxt[b] += ways[a]
        else:
            for l in [0,0.1,.7+1j]:
                r = 1-l
                close((-1)**a*l-(-1)**b*r,(-1)**a)
    ways = nxt
print(len(sites),"required rises (distinct sites).",sum(ways),"aligned sectors of",2**len(edges))
assert sum(ways)==2

copy=(np.kron(I,Z)+yy)/np.sqrt(2)
prep_h=np.pi*(I4-copy)/2
close(copy.T,copy)
close(copy.conj(),copy)
close(copy@copy,I4)
assert np.linalg.eigvalsh(prep_h)[0]>-1e-13
close(expm(-1j*prep_h),copy)
for sign in [-1.,1.]:
    ket = np.array([1.,sign*1j])/np.sqrt(2.)
    close(Y@ket, sign*ket)
    close(copy@np.kron(ket,[1.,0.]),np.kron(ket,ket))
# Verify a complete six-site coherent fan-out as well as reach on the full line.
def schedule(N):
    j=N//2
    left,right=j-1,j
    yield [(left,right)]
    for _ in range(j-1):
        yield [(left,left-1),(right,right+1)]
        left-=1
        right+=1
def apply(state,i,j,n):
    order=[i,j]+[k for k in range(n) if k!=i and k!=j]
    t=state.reshape([2]*n).transpose(order).reshape((4,-1))
    return (copy@t).reshape([2]*n).transpose(np.argsort(order)).reshape(-1)
for n in [6,34]:
    steps=list(schedule(n))
    reached={n//2-1}
    assert 2*(len(steps)-1)<n-1
    if n==6:
        state=np.eye(2**n)[0]
    for layer in steps:
        assert len({i for pair in layer for i in pair})==2*len(layer)
        for i,j in layer:
            assert abs(i-j)==1 and i in reached and j not in reached
            reached.add(j)
            if n==6:
                state=apply(state,i,j,n)
    assert reached==set(range(n))
    if n==6:
        rays=[]
        for sign in [-1.,1.]:
            ray=np.ones(1)
            for _ in range(n):
                ray=np.kron(ray,np.array([1.,sign*1j])/np.sqrt(2.))
            rays.append(ray)
        close(state,sum(rays)/np.sqrt(2.))
print("Real conditional gate, six-site coherent state and 34-site schedule passed. Layers:",len(steps))

# Exact support/attainment certificate for every nontrivial depth.
for d in range(18):
    width=max(1,2*d)
    selected=list(range(0,34,width))
    k=(34+width-1)//width
    assert len(selected)==k
    for i,j in itertools.combinations(selected,2):
        assert min(j-i,64-j+i)>=width
        if d:
            balls=[{(v+offset)%64 for offset in range(1-d,d)}
                   for v in (i,j)]
            for u in range(64):
                edge={u,(u+1)%64}
                assert not all(edge & ball for ball in balls)
    reach=set()
    for start in selected:
        length=min(width,34-start)
        if not d:
            reach.add(start)
            continue
        assert length%2==0
        chunk={start+length//2-1}
        layers=list(schedule(length))
        assert len(layers)<=d
        for layer in layers:
            assert len({v for pair in layer for v in pair})==2*len(layer)
            for a,b in layer:
                assert abs(a-b)==1 and start+a in chunk and start+b not in chunk
                chunk.add(start+b)
        assert chunk==set(range(start,start+length)) and not chunk & reach
        reach.update(chunk)
    assert reach==set(range(34))
    if d in (0,1,2,4,8,16,17):
        print("Depth %2d, independent sites %2d, optimum aligned weight 1/%d"%(d,k,2**(k-1)))
