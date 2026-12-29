"""One autonomous momentum pointer. Synthetic matrix tests of the static readout."""
import os
for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[var] = "1"

from fractions import Fraction
from math import pi, sqrt
import numpy as np

I = np.eye(2)
X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])

def term(s):
    a = 1.
    for label in s:
        a = np.kron(a,dict(I=I,X=X,Y=Y,Z=Z)[label])
    return a

def models():
    for s in [-1,1]:
        for t in [-1,1]:
            H = term("XI")+term("IX")+s*term("ZI")+t*term("IZ")
            yield f"sep{s:+d}{t:+d}",0,H,term("ZI"),term("IZ")
    yield "link",1,term("XI")+term("ZX"),term("ZI"),term("IZ")
    for p in [.25,.5,.75]:
        for v in [-1,1]:
            H = (term("XII")+v*term("IZX")+sqrt(1-p)*(term("IXI")+term("ZIX"))+
                 sqrt(p)*(term("ZYZ")+term("IZY")))
            yield f"{p:.2f}/{v:+d}",p,H,term("ZII"),term("IZI")

def comm(A,B):
    return A@B-B@A

def dag(A):
    return A.conj().swapaxes(-2,-1)

def spectral(H,T):
    vals,V = np.linalg.eigh(H)
    return (V*np.exp(-1j*vals*T)[...,None,:]) @ dag(V)

def beam(U):
    return np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(U,axes=0),axis=0),axes=0)

def effect(K):
    return np.sum(dag(K)@K,axis=0)


tol = 2.e-8
sizes = [3,9,33,59,65,101,129,141,223,257,401,513]
strength = [.05,1.,2.,4.,8.,16.]
panel = [0.,.25,.5,.75,1.]


def misses(M,p):
    # Exact rational tests. Equality at tolerance 1/10 or 1/4 counts as a hit.
    m = np.arange(M,dtype=np.int64)-M//2
    q = np.minimum(16*m*m,2*M*M)
    numerator = M**4-(q-M*M)**2
    target = Fraction(str(p))
    diff = abs(target.denominator*numerator-target.numerator*M**4)
    return [den*diff>target.denominator*M**4 for den in [10,4]]


def risk(K,masks):
    return np.array([np.linalg.eigvalsh(effect(K[bad]))[-1] for bad in masks])


def peaks(M,ps):
    # Independent ideal Fejer probabilities for both possible magnitudes of Vbar.
    # The negative frequencies give the same losses by symmetric clipping.
    x = np.sqrt(1+np.sqrt(1.-np.array(ps))[:,None]*np.array([-1.,1.]))
    m = np.arange(M)-M//2
    delta = m/M-x[:,:,None]/4
    probs = (np.sinc(M*delta)/np.sinc(delta))**2
    assert np.max(abs(probs.sum(axis=-1)-1))<tol
    return np.array([[(P*bad).sum(axis=-1).max() for bad in misses(M,p)]
                     for P,p in zip(probs,ps)])


def direct(H,V,j,g,T):
    # Independent dense check only for M=3. Source x momentum ordering.
    M = len(j)
    d = len(H)
    U = spectral(np.kron(H,np.eye(M))+g*np.kron(V,np.diag(j)),T)
    F = np.exp(2j*pi*np.outer(j,j)/M)
    return np.einsum("mn,anbr->mab",F,U.reshape(d,M,d,M))/M


def check(D):
    name,p,H,a,b = D
    V = a+b
    bar = V-comm(H,comm(H,V))/8
    A,B = [(H-q @ H @ q)/2 for q in [a,b]]
    C = comm(A,B)
    unit = np.eye(len(H))
    w,S = np.linalg.eigh(H)
    energy_blocks = abs(w[:,None]-w[None,:]) < 1.e-9
    dephased = S @ ((dag(S) @ V @ S)*energy_blocks) @ dag(S)
    assert np.linalg.norm(dephased-bar)<tol and np.linalg.norm(comm(H,bar))<tol
    P = unit - (bar@bar-unit) @ (bar@bar-unit)
    assert np.linalg.norm(P-p*unit)<tol and np.linalg.norm(P-dag(C)@C/4)<tol
    return name,p,H,V,bar


def test(M,devices,gammas):
    J = M//2
    j = np.arange(-J,J+1)
    ideal = peaks(M,[p for _,p,_,_,_ in devices])
    table = np.zeros((len(gammas),len(devices),4))
    for index,(_,p,H,V,bar) in enumerate(devices):
        masks = misses(M,p)
        S = spectral(j[:,None,None]*bar,pi/2)
        assert np.max(abs(risk(beam(S),masks)-ideal[index])) < tol
        for k,gamma in enumerate(gammas):
            g = gamma/(J*J)
            T = pi/(2*g)
            U = spectral(H+g*j[:,None,None]*V,T)
            err = U-spectral(H,T) @ S
            # Max conditional operator error, and the operator error for a
            # uniform coherent pointer launch, both uniform over input states.
            worst = sqrt(np.linalg.eigvalsh(dag(err)@err).max())
            uniform = sqrt(np.linalg.eigvalsh(effect(err)/M)[-1])
            assert uniform<=worst+tol
            K = beam(U)
            assert np.linalg.norm(effect(K)-np.eye(len(H)))<tol
            if M==3:
                assert np.max(abs(K-direct(H,V,j,g,T)))<tol
            miss = risk(K,masks)
            assert np.max(abs(miss-ideal[index])) <= uniform+tol
            table[k,index] = [worst,uniform,*miss]
    return ideal,table


def scan():
    odd = np.arange(3,514,2)
    curve = np.array([peaks(int(M),panel).max(axis=0) for M in odd])
    print("Ideal only. First odd M in 3..513 meeting risk cap on the five p values")
    print("risk cap | tolerance 0.10 | tolerance 0.25")
    for cap in [.25,.10,.05,.025,.01]:
        first = [min(odd[curve[:,i]<=cap],default="none") for i in [0,1]]
        print(f"{cap:.3f} {str(first[0]):>5s} {str(first[1]):>5s}")


def continuum(M,count=16384):
    # Ideal pointer, all x in [0,sqrt(2)] by reflection. At each cell centre
    # enlarge the bad set by 4 sqrt(2) times its half-width h. The estimate
    # map has at most that slope. For this enlarged fixed event the change
    # in probability is bounded by the pure pointer's norm displacement,
    # at most h*pi/2*sqrt(mean(j^2)). Also take the direct sine-ratio bound
    # on each bad bin. Arithmetic is not interval-certified.
    m = np.arange(M)-M//2
    hist = np.minimum(2.,(4*m/M)**2)
    labels = hist*(2-hist)
    h = sqrt(2)/(2*count)
    cost = h*pi/2*sqrt(np.mean(m*m))
    lower,upper = np.zeros(2),np.zeros(2)
    for start in range(0,count,512):
        x = (2*np.arange(start,min(start+512,count))+1)*h
        z = m/M-x[:,None]/4
        prob = (np.sinc(M*z)/np.sinc(z))**2
        assert np.max(abs(prob.sum(axis=1)-1))<tol
        error = abs(labels-(x*x*(2-x*x))[:,None])
        # All bins share |sin(pi*M*x/4)|. Maximise over the cell including
        # any extremum and use a Lipschitz lower bound for |sin(pi*z)|.
        phase,delta = pi*M*x/4,pi*M*h/4
        abs_cos = abs(np.cos(phase))
        num = np.where(abs_cos<=np.sin(delta),1.,
                       abs(np.sin(phase))*np.cos(delta)+abs_cos*np.sin(delta))
        den = abs(np.sin(pi*z))-pi*h/4
        per_bin = np.minimum(1.,(num[:,None]/(M*np.maximum(den,1.e-30)))**2)
        per_bin[den<=0.] = 1.
        for i,t in enumerate([.1,.25]):
            lower[i] = max(lower[i],(prob*(error>t)).sum(axis=1).max())
            mask = error>=t-4*sqrt(2)*h
            cell = np.minimum((prob*mask).sum(axis=1)+cost,(per_bin*mask).sum(axis=1))
            upper[i] = max(upper[i],cell.max())
    assert np.all(upper>=lower)
    print(f"{M:3d} {lower[0]:.6f} {upper[0]:.6f} {lower[1]:.6f} {upper[1]:.6f}")


def main():
    devices = [check(D) for D in models()]
    scan()
    print("Ideal continuum, 16384 cells. M, sampled10, envelope10, sampled25, envelope25")
    for M in [257,401,513]:
        continuum(M)
    print("Finite g. All four separate orientations, link and six interior blocks.")
    print("Columns M gamma T ||coupling|| ideal10 ideal25 maxOp uniformOp miss10 miss25")
    print("gamma=g*J^2, J=(M-1)/2, T=pi/(2g), ||coupling||=2Jg. Maxima per column.")
    records = []
    for M in sizes:
        ideal,results = test(M,devices,strength)
        for gamma,row in zip(strength,results):
            j = M//2
            T = pi*j*j/(2*gamma)
            vals = row.max(axis=0)
            records.append((T,M,gamma,*vals[2:]))
            print(f"{M:3} {gamma:5.2f} {T:11.4f} {2*gamma/j:9.6f} "
                  +" ".join(f"{x:.6f}" for x in [*ideal.max(axis=0),*vals]))
        if M==401:
            focus = results[1]
    print("Fastest tested row for each cap, over the displayed finite grid only")
    print("tolerance risk_cap M gamma T worst_risk")
    for i,width in enumerate([.10,.25]):
        for cap in [.25,.1,.05,.025,.01]:
            keep = [r for r in records if r[3+i]<=cap]
            if keep:
                best = min(keep)
                print(f"{width:.2f} {cap:.3f} {best[1]:3} {best[2]:5.2f} {best[0]:11.4f} {best[3+i]:.6f}")
    print("M=401 gamma=1 details: block maxOp uniformOp miss10 miss25")
    for D,row in zip(devices,focus):
        print(f"{D[0]:8s} "+" ".join(f"{x:.6f}" for x in row))
    # The panel is not a continuum guarantee. Compare an omitted rational point.
    p = .36
    cases = [check((f"0.36/{v:+d}",p,term("XII")+v*term("IZX")+
                    .8*(term("IXI")+term("ZIX"))+.6*(term("ZYZ")+term("IZY")),
                    term("ZII"),term("IZI"))) for v in [-1,1]]
    other = test(401,cases,[1.])[1][0].max(axis=0)
    assert other[2]>3*focus[:,2].max()
    print(f"Omitted p=0.36, M=401 gamma=1: miss10 {other[2]:.6f}, miss25 {other[3]:.6f}")
    # Excess strength at fixed dimension. Include all sectors, no fitting.
    strong = test(257,devices,[.2*128**2])[1][0].max(axis=0)
    assert strong[2]>.8
    print(f"Strong g=0.2, M=257: miss10 {strong[2]:.6f}, miss25 {strong[3]:.6f}")


if __name__=="__main__":
    main()
