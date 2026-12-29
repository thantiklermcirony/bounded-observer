"""R393. Thermal price of autonomous timed records. Synthetic checks only."""
import itertools as it
from math import ceil, comb, cosh, e, log, pi, sqrt
import numpy as np


def signed_mean(n):
    return sum(abs(n - 2*k)*comb(n, k) for k in range(n + 1))/2**n


def limits(n, eps, all_inputs, B=1., beta=1., T=pi, W=1.):
    """Full tracial-launch price bounds for the drift family (+/- B)^n."""
    lam = n*B if all_inputs else signed_mean(n)*B
    mu = n*B if all_inputs else sqrt(n)*B
    delta = 8*sqrt(eps)/lam
    assert delta <= W
    lower = max(n*log(cosh(beta*B/2)),
                beta*lam/(32*sqrt(eps)) - beta*mu**2/(8*lam) - 2/e)
    # Round a requested delay to a finite program. Half the error is for this.
    programs = 2*(1 + ceil(B*sqrt(n)*T/(2*eps)))
    r = pi/B
    L = 2*r+T+W
    A = 2*mu
    moment = 1 if all_inputs else sqrt(3)
    d = 4
    while True:
        h = 16*L/d
        if 2*h <= r:
            p = (2*h/r)**3.5
            end = (6+20*pi*L/h)*p
            a = 3*h*A + end
            b = h*h*(2*A/r + 4.5*moment*A**2) + end
            if 2*b+a*a <= eps/2:
                break
        d *= 2
    upper = beta*(8*pi/h+n*B/2)+2*n*log(2)+log(3*programs*d)
    assert 0 < lower <= upper
    return lower, upper, programs, d


def matrix_test():
    """Check the projected Duhamel inequality without assuming diagonal K."""
    beta, B, delta = .9, 1.75, .023
    n = 3
    anc = np.array([.82, .18, 0.])
    signs = np.array(list(it.product((1,-1), repeat=n)))
    levels = len(signs)
    N = len(anc)*levels
    rng = np.random.default_rng(393)
    raw = rng.normal(size=(N,N)) + 1j*rng.normal(size=(N,N))
    K = .09*(raw + raw.conj().T)
    S,V = np.linalg.eigh(K)
    logZ = log(np.sum(np.exp(-beta*S)))
    probs = np.tile(anc/levels, levels)
    pos = probs > 0
    x = np.log(probs[pos,None])+beta*S[None,:]+logZ
    weights = probs[pos,None]*abs(V[pos,:])**2
    cost = np.sum(weights*x)
    assert np.sum(weights*np.exp(-x)) <= 1+1e-12
    assert np.sum(weights*abs(x)) <= cost+2/e
    Ds = np.repeat(B*(signs @ signs.T)/2,len(anc),axis=1)
    assert np.allclose((Ds**2).mean(axis=0), n*B*B/4)
    def unit(drift):
        E,Q = np.linalg.eigh(K+np.diag(drift))
        return (Q*np.exp(-1j*delta*E)) @ Q.conj().T
    U = np.stack([unit(drift) for drift in Ds])
    costs = np.array([np.dot(probs, beta*(np.diag(K).real+drift))
                      +np.dot(probs[pos],np.log(probs[pos]))
                      +log(np.exp(-beta*np.linalg.eigvalsh(K+np.diag(drift))).sum())
                      for drift in Ds])
    assert costs.mean() >= max(cost,n*log(cosh(beta*B/2)))-1e-12
    for all_inputs in (False,True):
        lam = n*B if all_inputs else B*signed_mean(n)
        mu = n*B if all_inputs else B*sqrt(n)
        response = 0.
        for z in range(levels//2):
            avg = np.sign(signs@signs[z])/levels
            if all_inputs:
                avg = np.eye(levels)[z]
            J = 2*(avg@Ds)/lam
            assert np.max(abs(J)) < 1+1e-12
            for a,w in enumerate(anc):
                if w == 0:
                    continue
                f = np.eye(N)[:,z*len(anc)+a]
                g = np.eye(N)[:,(levels-1-z)*len(anc)+a]
                u, v = (f+g)/sqrt(2), (f-g)/sqrt(2)
                assert np.allclose(J*v,u)
                c = -(log(w/levels)+logZ)/beta
                echo = np.dot(avg,((U-U[::-1]) @ v) @ u)
                response += w*2/levels*(1j*np.exp(1j*c*delta)*echo).real
        bound = lam*delta*(1-2*delta*(cost+2/e)/beta)-mu**2*delta**2/4
        assert response >= bound > 0
        print("universal" if all_inputs else "product",
              "drift difference, guaranteed floor",f"{response:.7f}",f"{bound:.7f}")


def small_reader(d):
    """Dressed Fourier clock, two +X inputs and four retained bits."""
    assert d % 40 == 0
    # B=pi, first X pair at 1, second Y pair at 1.5, inspection at 4.5.
    # Free drift orientations (+,-) imply X=(-,-), Y=(-,+).
    grid = np.arange(d)
    F = np.exp(2j*pi*grid[:,None]*grid/d)/sqrt(d)
    C = (F*(2*pi/20*grid)) @ F.conj().T
    pkt = np.exp(2j*pi*grid[:,None]*np.arange(d//4)/d).mean(axis=1)**4
    pkt /= np.linalg.norm(pkt)
    bits = np.array(list(it.product((0,1),repeat=4)))
    zs = bits[:4,2:]
    mem = (-1.)**(bits@bits.T)
    target = np.array([1,1,1,0])
    success = 0.
    for side in (0,1):
        propagators = {}
        # Common, unbiased rounding on the two sides of each cut.
        gates = (grid[:,None] >= d*np.array([2,3])//40+side) & (grid[:,None]<3*d//4)
        waves = np.zeros((16,d,4),complex)
        for j,b in enumerate(bits):
            for z in zs:
                after_x = z ^ (gates[:,0,None]*b[:2])
                ymask = gates[:,1,None]*b[2:]
                phase = np.prod((1j*(1-2*after_x))**ymask,axis=1)
                endz = after_x ^ ymask
                drift = pi*(endz[:,1]-endz[:,0])
                key = drift.tobytes()
                if key not in propagators:
                    E,V = np.linalg.eigh(C + np.diag(drift))
                    propagators[key] = (V*np.exp(-4.5j*E)) @ V.conj().T
                init = pkt*phase.conj()/2
                evo = propagators[key] @ init
                waves[j,grid,2*endz[:,0]+endz[:,1]] += phase*evo
        amps = mem @ waves.reshape(16,-1)/16
        law = np.sum(abs(amps)**2,axis=1)
        assert abs(law.sum()-1)<1e-10
        success += law[(bits==target).all(axis=1)][0]/2
    return 1-success


if __name__ == "__main__":
    matrix_test()
    for n in range(1,129):
        assert n/3-1e-10 <= signed_mean(n)**2 <= n+1e-10
    print("n epsilon class price_lower price_upper programs clock_levels")
    for n,eps in [(1,.0001),(64,.0001),(64,.000001),(1024,.0001)]:
        for universal in (False,True):
            lo,hi,P,d = limits(n,eps,universal)
            print(n,eps,"universal" if universal else "product",
                  f"{lo:.4f}", f"{hi:.2f}",P,d)
    for d in (80,160):
        err = small_reader(d)
        assert -1e-12 <= err <= 1+1e-12
        # Retain the failed 10% target on the coarser reader.
        assert (err < .1) == (d == 160)
        print("two-qubit block simulation, levels",d,"record error",f"{err:.8f}",
              "10% test", "PASS" if err < .1 else "FAIL")
