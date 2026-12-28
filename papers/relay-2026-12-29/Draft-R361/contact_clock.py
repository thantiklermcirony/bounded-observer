"""Two local clocks, a fresh-question audit and a preset replica. NumPy only."""
from itertools import product
from math import sqrt, cos, sin, pi, asin, log
import numpy as np

I = np.eye(2, dtype=complex)
X = I[::-1]
Z = np.diag([1., -1.])
Y = np.array([[0.,-1j],[1j,0.]])
H = (X+Z)/sqrt(2)
G = (np.eye(4)-1j*np.kron(Y,X))/sqrt(2)
joint = G[:,0]
obs = ((Z, X), ((Z+X)/sqrt(2), (Z-X)/sqrt(2)))


def check(x, y, tol=1e-10):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y))) < tol


def norm2(v):
    return np.vdot(v,v).real


def reader(side, carrier, question=I[0], mode=I[0], flip=False):
    # Logical registers F,Q,A,S plus backup F',Q',A'. Unused columns of
    # the read operations are fixed by Hadamard, controlled XOR and the
    # controlled projective write, all unitaries on the indicated registers.
    state = np.zeros((2,2,2,2,2,2,2),complex)
    f, q = H @ mode, H @ question
    play_q = X @ q if flip else q
    for x,a in product(range(2),repeat=2):
        part = (I+(-1)**a*obs[side][x]) @ carrier/2
        state[0,x,a,:,0,x,a] = f[0]*play_q[x]*part
    for x in range(2):
        state[1,x,0,:,1,x,0] = f[1]*(H @ q)[x]*carrier
    check(norm2(state),1)
    return state.reshape(8,16)


def data():
    left = [reader(0,v) for v in I]
    right = [reader(1,v) for v in I]
    w = sum(joint[2*i+j]*np.kron(left[i],right[j])
            for i,j in product(range(2),repeat=2))
    fresh = w @ w.conj().T
    check(np.trace(fresh),1)
    check(fresh,np.diag(np.diag(fresh)))
    preset = np.zeros_like(fresh)
    challenge = np.zeros_like(fresh)
    for i in range(2):
        check(reader(0,I[i],flip=True), left[i])
    win = 0.
    for x,y,a,b in product(range(2),repeat=4):
        prob = (1+(-1)**(x*y+a+b)/sqrt(2))/16
        check(fresh[8*(2*x+a)+2*y+b,8*(2*x+a)+2*y+b],prob/4)
        win += prob*(a^b == x*y)
        for f,g in product(range(2),repeat=2):
            local = []
            for s,q,r,m in ((0,x,a,f),(1,y,b,g)):
                _,u = np.linalg.eigh(obs[s][q])
                v = reader(s,u[:,1-r],I[0] if m else H[:,q],H[:,m])
                local.append(v @ v.conj().T)
            preset += prob/4*np.kron(*local)
            u = np.linalg.eigh(obs[0][x])[1][:,1-a]
            v = reader(0,u,I[0] if f else H[:,x],H[:,f],flip=True)
            challenge += prob/4*np.kron(v @ v.conj().T,local[1])
    check(fresh,preset)
    check(win,(1+1/sqrt(2))/2)
    assert np.count_nonzero(np.diag(fresh)>1e-10) == 25
    print("All 4096 entries of joint public record state agree, 25 populated strings.")
    print(f"Play win {win:.10f}. Perfect local audit clicks in both devices.")
    check(np.diag(challenge).reshape(8,8)[:4,:4],1/64)
    print("Hidden unilateral flip. Fresh unchanged, preset play win 0.5000000000.")


def paths():
    # Three-mode variant. Initial side 0. Orthogonal duplicate records.
    def local(mode, x=None):
        first = H if x is None else (X if x else I)
        state = first[:,0]
        if mode == 0:
            return {(q,j):abs(state[q]*H[j,q])**2 for q,j in product(range(2),repeat=2)}
        last = H @ (Z if mode == 2 else I) @ state
        return {(-1,j):abs(last[j])**2 for j in range(2)}

    weights = (3/8, 5/16, 5/16)
    def cells(preset):
        out = {}
        for f,g in product(range(3),repeat=2):
            for x,y in product(range(2), repeat=2):
                l = local(f,x if preset and f == 0 else None)
                r = local(g,y if preset and g == 0 else None)
                for (q,j),(s,k) in product(l,r):
                    for a,b in product(range(2), repeat=2):
                        xx,yy = (x,y) if preset else (q,s)
                        pr = (1+(-1)**(xx*yy+a+b)/sqrt(2))/4
                        key = (f,g,q,s,j,k,a if f==0 else -1,b if g==0 else -1)
                        out[key] = out.get(key,0)+pr*l[q,j]*r[s,k]*weights[f]*weights[g]/4
        return out
    real, fake = cells(False), cells(True)
    check(sum(real.values()),1)
    for item in real:
        check(real[item],fake[item])
    print("Three-mode path replication checked on",len(real),"public entries.")


def clocks(L=64,n=16):
    # The second clock and the local dressing factor out exactly. Diagonalize
    # the first clock and both carriers before local dressing at T=1.
    j = np.arange(L)
    fourier = np.exp(2j*pi*np.outer(j,j)/L)/sqrt(L)
    freq = 2*pi*j/L
    c = (fourier*freq) @ fourier.conj().T
    h0 = np.kron(c,np.eye(4))
    d = np.eye(4*L,dtype=complex)
    d[:4,:4] = G.conj().T
    h = d @ h0 @ d.conj().T
    exact = 2*sin(pi/8)*pi*sqrt((1-1/L**2)/3)
    check(np.max(abs(np.linalg.eigvalsh(h-h0))),exact)
    energy,v = np.linalg.eigh(h)
    def u(t):
        return (v*np.exp(-1j*energy*t)) @ v.conj().T
    walk = np.kron(np.roll(np.eye(L),1,axis=0),np.eye(4,dtype=complex))
    walk[4:8,:4] = G
    walk[:4,-4:] = G.conj().T
    check(u(1),walk)
    check(u(L),np.eye(4*L))
    bound = 2*sin(pi/8)/(L*sin(pi*n/L))
    worst = 0.
    for t in np.linspace(n,L-n,65):
        actual = v @ (np.exp(-1j*energy*t)*v[0].conj())
        ideal = np.kron(fourier @ np.exp(-1j*freq*t)/sqrt(L),joint)
        delta = np.linalg.norm(actual-ideal)
        check(delta,2*sin(pi/8)*abs(ideal[:4] @ joint.conj()))
        worst = max(worst,delta)
    assert worst <= bound+1e-12
    print(f"{L} clock positions each. Core dimension {4*L}, all one-tick columns checked.")
    print(f"Interaction norm at T=1: {exact:.10f}. Away-from-contact bound {bound:.10f}, sample max {worst:.10f}.")


def trace_norm(a):
    return np.sum(abs(np.linalg.eigvalsh(a)))


def audit():
    # Independent checks on correlated pure and mixed inputs.
    rng = np.random.default_rng(361)
    for k in range(120):
        env = 1+k%6
        a = rng.normal(size=(4*env,1+k%3))+1j*rng.normal(size=(4*env,1+k%3))
        rho = (a @ a.conj().T)/norm2(a)
        p = rho.reshape(2,2,env,2,2,env)
        weights = [p[x,y,:,x,y,:] for x,y in product(range(2),repeat=2)]
        distance = sum(trace_norm(z-sum(weights)/4) for z in weights)/2
        budget = 0.
        for side in range(2):
            s = p if side == 0 else p.transpose(1,0,2,4,3,5)
            s = s.reshape(2,2*env,2,2*env)
            d = trace_norm(s[0,:,0,:]-s[1,:,1,:])/2
            visibility = 2*np.trace(s[0,:,1,:]).real
            b = sqrt(max(0.,1-visibility**2))/2
            assert d <= b+1e-12
            budget += b
        assert distance <= budget+1e-12
    for angle in np.linspace(0,pi/2,41):
        a, b = I[0], np.array([cos(angle),sin(angle)])
        d = trace_norm(np.outer(a,a)-np.outer(b,b))/4
        check(d,sin(angle)/2)
    print("120 side-information states and 41 equality cases checked.")
    trials, plays, wins = 2**20, 2**18, 223754
    vmin = 1-4*log(300)/trials
    fair = wins/plays-sqrt(log(300)/(2*plays))-sqrt(1-vmin**2)
    theta = asin(sqrt((4*fair-2)**2-1))/2
    print(f"Synthetic counts only. Fair win lower {fair:.9f}, late action lower {theta:.9f}.")


if __name__ == "__main__":
    data()
    paths()
    clocks()
    audit()
