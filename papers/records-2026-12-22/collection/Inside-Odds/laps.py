"""A mixed clock, the lap register and a mismatched reference. No laboratory data."""
import numpy as np

def price(k,t):
    return np.log(np.sinh(np.pi/t)/np.sinh(np.pi/(k*t)))

def check(h,r,t):
    k=h*r
    y=np.pi*(2*np.arange(k)+1-k)/(k*t)
    ladder=np.exp(-y)
    ladder/=ladder.sum()
    aux=np.array([.5,.3,.2])
    p=np.kron(aux,ladder)
    # Pure phase hand tensored with a genuinely mixed state; n=3k.
    X=np.kron(np.eye(3),np.ones((k,1))/np.sqrt(k))
    def states(s):
        frame=np.exp(1j*s*t*np.log(p))[:,None]*X
        return frame,(frame*aux)@frame.T.conj()
    orbit=[states(s) for s in range(k+1)]
    allcols=np.hstack([x for x,_ in orbit[:-1]])
    assert np.allclose(allcols.conj().T @ allcols, np.eye(3*k),rtol=0,atol=3e-12)
    assert np.max(abs(orbit[0][1]-orbit[k][1])) < 3e-12
    D=aux@np.log(aux)-np.diag(orbit[0][1]).real@np.log(p)
    mean=sum(s for _,s in orbit[:-1])/k
    assert np.max(abs(mean-np.diag(np.repeat(aux/k,k)))) < 3e-12
    gap=np.diag(mean).real@np.log(np.diag(mean).real/p)
    assert abs(gap-D+np.log(k)) < 4e-12
    assert abs(D-price(k,t)) < 4e-12
    assert abs(price(h,t)+price(r,h*t)-D)<4e-12
    if r>1:
        assert D>price(h,t)+np.log(r)
        assert abs(np.trace(orbit[h][1]@orbit[0][1])) < 3e-12
    # Unexpected control: winding the lowest level simply cycles the ladder.
    shifted=y.copy()
    shifted[0]+=2*np.pi/t
    ref=np.exp(-shifted)
    ref/=ref.sum()
    assert np.allclose(np.exp(-1j*t*y),np.exp(-1j*t*shifted))
    wound=-np.log(ref).mean()
    assert abs(wound-D)<3e-12
    # Wind the highest instead, leaving an actual hole in the ladder.
    shifted=y.copy()
    shifted[-1]+=2*np.pi/t
    ref=np.exp(-shifted)
    ref/=ref.sum()
    assert np.allclose(np.exp(-1j*t*y),np.exp(-1j*t*shifted))
    wound=-np.log(ref).mean()
    assert wound>D+1e-6
    print(f'{h:2d} {r:2d} {t:5.2f} {3*k:4d} {price(h,t):10.6f} {price(r,h*t):10.6f} {D:10.6f} {gap:10.6f} {wound:10.6f}')

print(" h  R     t  dim       dial       laps      total     excess    rewound")
for case in [(2,1,1.),(3,2,1.),(4,1,1.),(4,2,1.),(4,3,1.),(6,2,1.),(12,1,1.),(12,1,.5),(12,1,4.),(18,2,1.),(32,2,1.)]:
    check(*case)
print('Winding the lowest level keeps the price. Winding the highest raises it.')
print("All supports disjoint. Every mixed state returned after h*R ticks.")
# Drop the link between reference and generator. The state can move
# through the same orbit even when the comparison state is uniform.
k=4
t=1.
cost=np.log(k)
assert cost < price(k,t)
print(f"Uniform reference, different generator: {cost:.6f} < {price(k,t):.6f}")
print("Same uniform reference as generator: zero phase differences and no clock.")
# The pure optimal shift becomes stationary if energy coherence is erased.
hand=np.ones((k,k))/k
erased=np.diag(np.diag(hand))
U=np.diag(np.exp(2j*np.pi*np.arange(k)/k))
assert np.allclose(erased,U@erased@U.conj().T) and not np.allclose(hand,U@hand@U.conj().T)
# Bias the level occupations without changing the generator.
# Verify that the cheaper preparation fails the exact discrimination test.
y=np.pi*(2*np.arange(k)+1-k)/(k*t)
p=np.exp(-y)
p/=p.sum()
w=.95/k+.05*p
D=-w@np.log(p)
overlap=abs(np.exp(-1j*y*t)@w)
assert D<price(k,t) and overlap>0
print(f"Imperfect preparation: D={D:.6f}, adjacent amplitude overlap={overlap:.6f}")

# Global time at minimum price, stored entirely in correlations.
from itertools import product
def omit(state,k,N,i):
    return np.trace(state.reshape([k]*(2*N)),axis1=i,axis2=i+N).reshape(k**(N-1),-1)

def hidden(k,N,t):
    r=k**(N-1)
    e=np.pi*(2*np.arange(k)+1-k)/(k*t)
    p=np.exp(-e)
    p/=p.sum()
    ref=np.kron(p,np.ones(r)/r)
    frame=np.empty((k,r),complex)
    for i,x in enumerate(product(range(k),repeat=N-1)):
        frame[:,i]=np.exp(-1j*t*e*(sum(x)%k))/np.sqrt(k)
    def states(m):
        unitary=np.exp(1j*m*t*np.log(ref))
        for hand in [np.ones_like(frame)/np.sqrt(k),frame]:
            v=unitary[:,None]*(hand[:,None,:]*np.eye(r)).reshape(k*r,r)
            yield v@v.conj().T/r
    def residual(rho):
        return max(np.max(abs(omit(rho,k,N,i)-np.eye(r)/r)) for i in range(N))
    base=list(states(0))
    for rho in base:
        assert abs(-np.log(r)-np.diag(rho).real@np.log(ref)-price(k,t))<1e-10
    for m in list(range(k))+[.3,k]:
        visible,invisible=states(m)
        assert residual(invisible)<1e-12
        if m==.3:
            continue
        for j,state in enumerate([visible,invisible]):
            if m%k:
                assert np.max(abs(state@base[j]))<1e-12
            else:
                assert np.allclose(state,base[j])
    # Probabilities of the original phase-zero projector on the first part.
    m1=list(states(1))
    probe=np.kron(np.ones((k,k))/k,np.eye(r))
    pr=lambda rho:np.trace(rho@probe).real
    assert np.allclose([pr(base[0]),pr(m1[0]),pr(base[1]),pr(m1[1])],[1,0,1/k,1/k])
    print(f"{k:2d} {N:2d} {r*k:4d} {price(k,t):9.6f}       {pr(base[0])-pr(m1[0]):.2f}            {abs(pr(base[1])-pr(m1[1])):.2f}")
print(" K  N  dim   common D    local change   hidden change")
for K,N in [(2,2),(2,5),(3,3),(4,3),(5,3),(6,3)]:
    hidden(K,N,1.)
print("All omissions gave uniform states, also between ticks. Both clocks attained the bound.")
