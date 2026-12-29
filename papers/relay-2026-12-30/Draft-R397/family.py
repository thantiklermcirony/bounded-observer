"""Three-bit family. Matrix checks, sequential records, exact Pauli recurrences."""
from collections import defaultdict
from itertools import product
from math import comb
from math import sqrt, pi
import numpy as np
from scipy.linalg import block_diag, svdvals

I = np.eye(2, dtype=complex)
X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.])

def op(label):
    a,b,c = [dict(I=I,X=X,Y=Y,Z=Z)[v] for v in label]
    return np.kron(np.kron(a,b),c)

Q = [op("ZII"),op("IZI")]
A1 = op("XII")+op("IZX")
R = op("IXI")+op("ZIX")
S = op("ZYZ")+op("IZY")

def model(p):
    return [A1,sqrt(1-p)*R+sqrt(p)*S]

def evolution(H,t):
    w,v = np.linalg.eigh(H)
    return (v*np.exp(-1j*w*t)) @ v.conj().T

def drive(A,schedule,bias=0.):
    U = np.eye(len(A[0]))
    for u,v,t in schedule:
        U = evolution(u*A[0]+v*A[1]+bias*(Q[0]+Q[1]),t) @ U
    return U

def corr(U):
    return np.array([[(U.conj().T @ a @ U @ b).trace().real/8 for a in Q] for b in Q])

tol = 3.e-10
eye = np.eye(8)


def history(q,steps):
    # All sign strings, including the first read, from the tracial input.
    signs = [(eye+x*q)/2 for x in (1,-1)]
    paths = signs
    for U in steps:
        paths = [P @ U @ K for K in paths for P in signs]
    probs = np.array([np.linalg.norm(K)**2/8 for K in paths])
    assert abs(probs.sum()-1.)<tol
    return probs


def triples(p):
    c,s = sqrt(1-p),sqrt(p)
    return [(Q[0],op("YII"),c*op("XIX")+s*op("XYZ")),
            (Q[1],c*op("IYI")-s*op("ZXZ"),c*op("IXX")-s*op("YXZ"))]


def check_rotation(p,controls):
    # Adjoint action on two orthogonal three-dimensional sign spaces.
    axes = triples(p)
    for j,(q,y,x) in enumerate(axes):
        for i,h in enumerate([controls[j],controls[1-j]]):
            target = (y,-q,0.*q) if i==0 else (0.*q,x,-y)
            for a,b in zip([q,y,x],target):
                assert np.linalg.norm(.5j*(h@a-a@h)-b)<tol
        for a,b in product(axes[j],repeat=2):
            assert np.linalg.norm(a@b+b@a-(2*eye if a is b else 0.))<tol
    for a,b in product(*axes):
        assert abs(np.trace(a@b))<tol


def flags(controls,j):
    # Parity after the first and last sign copies. Project the odd
    # branch of each intermediate source propagator V onto (V-QVQ)/2.
    q,w = Q[j],Q[1-j]
    U = evolution(sum(controls),pi/(2*sqrt(2)))
    def odd(mid):
        V = U @ mid @ U
        return .5*(V-q@V@q)
    phase = odd(w)
    record = [odd((eye+a*w)/2) for a in [1,-1]]
    return phase,record


def effect(branches):
    return sum(F.conj().T@F for F in branches)


def repeat(branches):
    # Two successive runs on the same source with fresh blank records.
    return effect([b@a for a,b in product(branches,repeat=2)])


def checks():
    rng = np.random.default_rng(397)
    programs = rng.normal(size=(8,4,3,3))
    programs[:,:,:,2] = abs(programs[:,:,:,2])
    baseline = [[drive(model(0.),part) for part in prog] for prog in programs]
    print("p  commutant  odd_phase  odd_record  two_phase  fixed_mix_two  biased_C11(pi)")
    for p in [0.,.01,.1,.25,.5,.75,.99,1.]:
        controls = model(p)
        check_rotation(p,controls)
        constraint = np.vstack([np.kron(g,eye)-np.kron(eye,g.T) for g in controls+Q])
        nullity = np.count_nonzero(svdvals(constraint)<tol)
        assert nullity==(2 if p==0 else 1)
        for u,v,_ in programs.reshape(-1,3):
            a = 2*sqrt(u*u+v*v)
            assert np.max(abs(np.linalg.eigvalsh(u*A1+v*controls[1])-
                              np.array([-a,-a,0.,0.,0.,0.,a,a])))<tol
        for prog,ref in zip(programs,baseline):
            intervals = [drive(controls,part) for part in prog]
            U,V = eye,eye
            for step,base in zip(intervals,ref):
                U,V = step@U,base@V
                assert np.max(abs(corr(U)-corr(V)))<tol
                assert np.max(abs(corr(U)-np.diag(np.diag(corr(U)))))<tol
            for q in Q:
                dist = history(q,intervals)
                assert np.max(abs(dist-history(q,ref)))<tol
                # Conditional sign-transition probabilities factor for each word.
                for prob,word in zip(dist,product([1,-1],repeat=5)):
                    prediction = .5
                    for a,b,step in zip(word,word[1:],intervals):
                        f = np.trace(q@step.conj().T@q@step).real/8
                        prediction *= (1+a*b*f)/2
                    assert abs(prob-prediction)<tol
        for j in [0,1]:
            phase,record = flags(controls,j)
            assert np.linalg.norm(effect([phase])-p*eye)<tol
            assert np.linalg.norm(effect(record)-p/2*eye)<tol
            assert np.linalg.norm(repeat([phase])-p*p*eye)<tol
            assert np.linalg.norm(repeat(record)-(p/2)**2*eye)<tol
            # Draw the endpoint once and keep that sector for both runs.
            mix = block_diag(flags(model(0.),j)[0],flags(model(1.),j)[0])
            pop = block_diag((1-p)*eye/8,p*eye/8)
            fixed = np.trace(pop@repeat([mix])).real
            assert abs(np.trace(pop@effect([mix])).real-p)<tol and abs(fixed-p)<tol
        H = sum(controls)+sum(Q)
        assert abs(np.trace(np.linalg.matrix_power(H,4))/8-(80+24*sqrt(1-p)))<tol
        C11 = corr(evolution(H,pi))[0,0]
        print(f"{p:.2f} {nullity:2d} {np.trace(effect([phase])).real/8:.7f} "
              f"{np.trace(effect(record)).real/8:.7f} {np.trace(repeat([phase])).real/8:.7f} "
              f"{fixed:.7f} {C11:.9f}")
    print("96 spectra, 32 cumulative propagators and 16 five-sign distributions per p passed.")
    def biased(x):
        return corr(evolution(sum(model(x))+sum(Q),pi))[0,0]
    gap = (biased(0.)+biased(1.))/2-biased(.5)
    assert .50<gap<.51
    print(f"Bias Q1+Q2 at time pi: fixed endpoints minus interior C11 at p=1/2 = {gap:.9f}")


def commutator(a,b):
    # Exact coefficient and Pauli word for i[a,b].
    order = 0
    word = ""
    for x,y in zip(a,b):
        if x=="I" or y=="I":
            word += y if x=="I" else x
        elif x==y:
            word += "I"
        else:
            word += next(z for z in "XYZ" if z!=x and z!=y)
            order += 1 if x+y in ("XY","YZ","ZX") else -1
    return [0,-2,0,2][order%4],word


def coefficient(terms,word):
    # Replace c^2 by 1-p and s^2 by p, retaining possible odd factors.
    out = defaultdict(int)
    for (w,i,j),n in terms.items():
        if w!=word or n==0:
            continue
        for k in range(i//2+1):
            out[i%2,j%2,j//2+k] += n*(-1)**k*comb(i//2,k)
    assert all(v==0 for (i,j,k),v in out.items() if i or j)
    return {k:v for (i,j,k),v in out.items() if v}


def exact_bias():
    # H=A1+A2+Q1+Q2. Keys are word, exponent of c, exponent of s.
    H = [("XII",0,0),("IZX",0,0),("IXI",1,0),("ZIX",1,0),
         ("ZYZ",0,1),("IZY",0,1),("ZII",0,0),("IZI",0,0)]
    terms = {("ZII",0,0):1}
    for order in range(15):
        row = [coefficient(terms,w) for w in ["ZII","IZI"]]
        if order<6:
            assert not row[1]
        if order==6:
            assert row==[{0:-832,1:-64},{1:320}]
            print("Exact sixth derivatives C11 = -832 - 64p, C12 = 320p")
        if order<14:
            assert all(all(k<=1 for k in poly) for poly in row)
        else:
            assert all(all(k<=2 for k in poly) for poly in row)
            assert row[0][2]==7012352 and row[1][2]==-5963776
            print("First derivative order separating fixed mixture from interior: 14")
            print("Interior minus fixed mixture: C11 derivative = -7012352 p(1-p), "
                  "C12 derivative = 5963776 p(1-p)")
            break
        new = defaultdict(int)
        for (a,i,j),n in terms.items():
            if n:
                for h,u,v in H:
                    factor,w = commutator(h,a)
                    if factor:
                        new[w,i+u,j+v] += n*factor
        terms = new


if __name__=="__main__":
    checks()
    exact_bias()
