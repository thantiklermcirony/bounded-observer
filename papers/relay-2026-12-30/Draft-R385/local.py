"""Independent finite checks for R385. All calculations are synthetic."""
import math
import numpy as np

S = 512
a = S*(S+1)
kappa = .1*math.sqrt(2)*(2*math.pi)**1.5*(12*a)**.25
tau = 2.62/(4*math.sqrt(10*a))
r = 64**(-.25)
delta = 1/20000
print("Uniform scalar bounds")
print(f"kappa={kappa:.9f} tau={tau:.10f} rho/L <= {r:.9f}")
assert kappa < 94 and tau > 1/2500
assert 94*16*math.sqrt(tau*r) < 18
assert 4*94*S*math.exp(-30) < 2e-8
assert 2e-8+18*math.sqrt(5e-8)+48128*5e-8 < .009
assert .009/(2*S*94) > 9e-8
spread = .001*math.sqrt(231*r)
energy = .001*math.sqrt(13*a/150000)*r**.75
assert spread < .00904 and energy < .00219
assert 2*math.pi/delta*2+S*(S+1) < 1e6
assert 8*math.pi/delta**2 + S*50/64*1e10 < 1e13
assert S*50*1e-10 + 4e-9 < 3e-6
fast = .0218-spread-energy-3e-6
slow = .001/math.sqrt(8)+3e-6
assert fast-slow > .010
print(f"spread <= {spread:.9f}  energy <= {energy:.9f}  contrast >= {fast-slow:.9f}")
assert math.exp(-5) < .007 and 50000*.00036**2 < .007

def budgets(L,rho,m):
    N=L**3
    D=(N*rho)**.25
    R=max(D,N*rho/m)
    M=min(m,math.ceil(D**3))
    B=N*rho/M
    k=math.ceil(M**(1/3)-1e-10)
    if k**3<M: k+=1
    assert 1 <= m <= N and m+1e-8>=L*L*rho and M <= m
    assert M <= k**3 and (k-1)**3<M and k<=L and k-1 < D+1e-9
    assert R <= L+1e-8 and B <= R*(1+1e-12) and R*M<=2*D**4*(1+1e-12)
    t=B/50000
    b=50/N
    assert t>2e-10 and b<=kappa/N
    assert math.isclose(b*M*t,.001*rho)
    assert 6*(k-1)*delta+t<.000321*R<.0004*R<tau*L
    assert t*b*math.sqrt(231*L*M)<=spread+1e-10
    assert math.sqrt(13*a/3)*b*M**.75*N**(-.25)*t**1.5<=energy+1e-10
    assert t*b*math.sqrt(M/2)<.000354
    return D,R,M,k

n=0
for L in [*range(4,1026,2),2048,16384]:
    for rho in np.geomspace(1,L*r,33):
        for m in (math.ceil(L**2*rho),math.ceil((L**3*rho)**.75),L**3):
            budgets(L,rho,m)
            n+=1
print(n,"feasible budget examples")
print("L=256 | rho  sensors  actual  cube side  R  time to latest read")
for rho in (1, (2*256**.5)**.25, 256*r):
    for m in (math.ceil(256**2*rho),256**3):
        D,R,M,k=budgets(256,rho,m)
        print(f"{rho:9.5f} {m:9d} {M:9d} {k:3d} {R:10.6f} {R/2500:.9f}")

def layers(M):
    k=1
    while k**3<M:k+=1
    # x fastest. Each axis starts as soon as the previous one ends.
    coords=[(j%k,j//k%k,j//(k*k)) for j in range(M)]
    lookup=dict(zip(coords,range(M)))
    ready={0}
    ans=[]
    for axis in range(3):
        for pos in range(1,k):
            pairs=[]
            for j,c in enumerate(coords):
                if c[axis]!=pos or any(c[axis+1:]):continue
                src=list(c);src[axis]-=1
                i=lookup[tuple(src)]
                assert i in ready and j not in ready
                pairs.append((i,j))
            assert len({x for pair in pairs for x in pair})==2*len(pairs)
            ready.update(j for i,j in pairs)
            ans.append(pairs)
    assert ready==set(range(M)) and sum(map(len,ans))==M-1
    return ans

for size in range(1,514):layers(size)
print("Disjoint, nearest-neighbour broadcast and reverse trees: sizes 1 to 513")

def parity(size):
    schedule=layers(size)
    ids=np.arange(2**size)
    vec=np.zeros((len(ids),2),complex)
    vec[:2,0]=1/math.sqrt(2)
    def cnot(layer):
        for i,j in layer:
            perm=ids ^ (((ids >> i)&1)<<j)
            vec[:]=vec[perm]
    for layer in schedule:cnot(layer)
    assert np.linalg.norm(vec[1:-1])==0
    # A one-qubit toy medium. The two words experience different rotations.
    def medium(sign):
        H=np.array([[.23,1j*sign*.42],[-1j*sign*.42,-.23]])
        eig,V=np.linalg.eigh(H)
        return V@(np.exp(-1j*eig)*(V.conj().T[:,0]))
    p,q=medium(1),medium(-1)
    vec[0]=p/math.sqrt(2)
    vec[-1]=q/math.sqrt(2)
    for layer in reversed(schedule):cnot(layer)
    assert np.linalg.norm(vec[2:])==0
    return abs(np.linalg.norm(vec[0]-vec[1])**2/2-np.linalg.norm(p-q)**2/4)
print(f"Toy parity identity, sizes 1 to 11, largest absolute error {max(map(parity,range(1,12))):.1e}")

# Independent quantum test of the clock. Clock period 1, exact triangular
# pulse centered at 1/2, width 1/2. A target spin rotates from 0 to 1.
def clock(n):
    k=np.arange(1,n+1)
    psi=math.sqrt(2/(n+1))*np.sin(math.pi*k/(n+1))
    assert math.isclose(psi[:-1]@psi[1:],math.cos(math.pi/(n+1)))
    F=np.sinc((k[:,None]-k[None,:])/4)**2*(-1.)**(k[:,None]-k[None,:])
    # X eigenstates split the full 2n by 2n evolution into n by n blocks.
    def branch(sign):
        eig,V=np.linalg.eigh(np.diag(2*math.pi*k)+sign*math.pi/2*F)
        return V@(np.exp(-1j*.875*eig)*(V.conj().T@psi))
    p,q=branch(1),branch(-1)
    target=np.exp(-1j*.875*2*math.pi*k)*psi
    error=math.hypot(np.linalg.norm(p+1j*target),np.linalg.norm(q-1j*target))/math.sqrt(2)
    assert error<(.875*16*math.pi/2*math.pi/4)/(n+1)
    return 1-np.linalg.norm(p-q)**2/4,error
print("Finite clock, exact small Hamiltonian | levels, flip failure, vector error")
for dim in [8,16,32,64,128,256]:
    failure,err=clock(dim)
    print(f"{dim:4d} {failure:.6g} {err:.6g}")
assert err<.005
print("Synthetic tests only. No full large-spin simulation.")
