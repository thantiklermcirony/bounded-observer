"""Synthetic fixed-motion experiments for Pair.md. Direct projective histories."""
from math import pi, sqrt, sin, cos
from itertools import product
import numpy as np
from scipy.linalg import block_diag

tol = 3.e-10
omega = 2*sqrt(2)
tau = pi/omega
rng = np.random.default_rng(39717)
I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])


def word(s):
    w = np.eye(1)
    for ch in s:
        w = np.kron(w,dict(I=I,X=X,Y=Y,Z=Z)[ch])
    return w


def core(p,v=1,t=1):
    # Each returned tuple is H, Q1, Q2, declared central probability effect.
    if p==0.:
        H = word("XI")+word("IX")+v*word("ZI")+t*word("IZ")
    elif p==1.:
        H = word("XI")+word("ZX")
    else:
        H = (word("XII")+v*word("IZX")+sqrt(1-p)*(word("IXI")+word("ZIX"))
             +sqrt(p)*(word("ZYZ")+word("IZY")))
    tail = "" if len(H)==4 else "I"
    return H,word("ZI"+tail),word("IZ"+tail),p*np.eye(len(H))


def combine(*parts):
    return tuple(block_diag(*field) for field in zip(*parts))


def sample(d):
    return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))


def rotate(operators):
    V = np.linalg.qr(sample(len(operators[0])))[0]
    return tuple(V@a@V.conj().T for a in operators)


def launch(d):
    A = sample(d)
    w = A @ A.conj().T
    return .9*w/np.trace(w)+.1*np.eye(d)/d


def read(q):
    return [(np.eye(len(q))+s*q)/2 for s in [1,-1]]


def mean(E,rho):
    return np.trace(E @ rho).real


def effect(paths):
    return sum(K.conj().T @ K for K in paths)


class Run:
    def __init__(self,H,a,b):
        self.H,self.Q = H,[a,b]
        self.d = len(H)
        self.I = np.eye(self.d)
        self.E,self.V = np.linalg.eigh(H)
        self.joint = [u @ v for u,v in product(read(a),read(b))]
        assert np.linalg.norm(a@b-b@a)<tol
        B1,B2 = [(H-q@H@q)/2 for q in self.Q]
        self.reverse = [B1,B2]
        self.both = (B1-b@B1@b)/2
        comm = B1@B2-B2@B1
        self.P = comm.conj().T@comm/4

    def U(self,t):
        return (self.V*np.exp(-1j*t*self.E)) @ self.V.conj().T

    def delayed(self,q,i,k,h,rho):
        pre = self.U(min(i,k)*h)
        step = self.U(abs(k-i)*h)
        paths = [r @ step @ s @ pre for s,r in permutations_of_signs(q)]
        return 1.-2*mean(effect(paths),rho)

    def interrupt(self,i,mid,time=tau):
        U = self.U(time)
        sign = read(self.Q[i])
        paths = [[],[]]
        for a,b in product(range(2),repeat=2):
            for m in mid:
                paths[a^b].append(sign[b] @ U @ m @ U @ sign[a])
        assert np.linalg.norm(effect(paths[0])+effect(paths[1])-self.I)<tol
        return paths

    def h(self,t):
        U = self.U(t)
        # Complement of joint two-sign word i is 3-i.
        return effect([self.joint[3-i] @ U @ self.joint[i] for i in range(4)])

    def diagnose(self,rho):
        def symmetric(t):
            return .5*mean(self.h(t)+self.h(2*tau-t),rho)
        inferred = omega**2/2*(4*symmetric(tau/3)-symmetric(tau/2))
        actual = mean(self.both @ self.both,rho)
        assert abs(inferred-actual)<tol
        return actual

    def conditions(self,rho,self_check=True):
        for i,q in enumerate(self.Q):
            for mid in [read(q),read(self.Q[1-i])]:
                assert abs(mean(effect(self.interrupt(i,mid,0.)[1]),rho))<tol
            for h in [pi/8,pi*sqrt(3)/8]:
                F = np.array([[self.delayed(q,j,k,h,rho) for j in range(4)]
                              for k in range(4)])
                assert abs(self.delayed(q,0,4,h,rho)-cos(sqrt(2)*4*h)**2)<tol
                ts = h*np.arange(4)
                assert np.max(abs(F-np.cos(sqrt(2)*(ts[:,None]-ts[None,:]))**2))<tol
                p = np.convolve([-1.,1.],[1.,-2*cos(omega*h),1.])
                filt = sum(x*self.U(t).conj().T@q@self.U(t) for x,t in zip(p,ts))
                assert abs(p @ F @ p-mean(filt.conj().T@filt,rho))<tol
            self_corr = 1.-2*mean(effect(self.interrupt(i,read(q))[1]),rho)
            assert abs(self_corr-(0. if self_check else 1.))<tol


def permutations_of_signs(q):
    plus,minus = read(q)
    return [(plus,minus),(minus,plus)]


def verify(name,model):
    H,a,b,P = model
    r = Run(H,a,b)
    rho = launch(r.d)
    assert np.min(np.linalg.eigvalsh(rho))>0 and np.linalg.norm(H@rho-rho@H)>.01
    for state in [rho,r.I/r.d]:
        r.conditions(state)
        assert r.diagnose(state)<tol
    assert np.linalg.norm(P-r.P)<tol
    for i in [0,1]:
        B,q = r.reverse[i],r.Q[1-i]
        assert np.linalg.norm(B@B-r.I)<tol and np.linalg.norm(B@q-q@B)<tol
        phase = effect(r.interrupt(i,[q])[1])
        measured = effect(r.interrupt(i,read(q))[1])
        assert np.linalg.norm(phase-P)<tol and np.linalg.norm(2*measured-P)<tol
    for g in [a,b,H]:
        assert np.linalg.norm(g@P-P@g)<tol
    # Verify effects on the entire source space, not only the sampled state.
    for t in [0.,tau/3,tau/2,tau,2*tau,*rng.uniform(0.,7.,6)]:
        assert np.linalg.norm(4*r.h(t)-sin(sqrt(2)*t)**4*(r.I-P))<tol
    p = mean(P,rho)
    d_read,d_phase,h = [mean(F,rho) for F in [measured,phase,r.h(tau)]]
    assert abs(2*d_read+4*h-1.)<tol and abs(d_phase-p)<tol
    print(f"{name:16s} {r.d:2d} {p:.7f} {d_phase:.7f} {d_read:.7f} {h:.7f}")


def agreement(r,state,n):
    # Reuse the same source. Coarse-grain both first and last answers into
    # their agreement flag at each repetition, with a fresh record per trial.
    classes = r.interrupt(0,[r.Q[1]])
    total = 0.
    for paths in classes:
        current = state.copy()
        for _ in range(n):
            current = sum(K@current@K.conj().T for K in paths)
        total += np.trace(current).real
    return total


def repetition():
    a,b = core(0),core(1)
    interior = Run(*core(.5,-1)[:3])
    fixed = Run(*combine(a,b)[:3])
    p,q = [agreement(r,r.I/r.d,20) for r in [interior,fixed]]
    assert abs(p-2.**-19)<tol and abs(q-1)<tol
    print(f"20 equal phase flags on the same source: interior p=1/2 {p:.12f}, fixed mixture {q:.12f}")
    # Using different sector weights in the two experiments loses the equality.
    rho = lambda w: block_diag((1-w)*np.eye(4)/4,w*np.eye(4)/4)
    mid = effect(fixed.interrupt(0,read(fixed.Q[1]))[1])
    mismatch = 2*mean(mid,rho(.8))+4*mean(fixed.h(tau),rho(.2))
    assert abs(mismatch-1.6)<tol
    print(f"Changed mixture weights .8 to .2: held-out sum {mismatch:.7f}")


def negatives():
    a,b = word("ZI"),word("IZ")
    direct = Run(word("XX")+a,a,b)
    # Equal tracial weights expose the distinction between tau(D^2) and tau(|D|)^2.
    direct_part = (direct.H,a,b,np.eye(4))
    mixed = Run(*rotate(combine(direct_part,core(1.)))[:3])
    # Half the dimension has a static question, the other half a full swing.
    swing = Run(block_diag(np.zeros((4,4)),sqrt(2)*(word("XI")+word("IX"))),
                block_diag(a,a),block_diag(b,b))
    print("Negatives: self correlation, inferred double strength squared, held-out sum")
    for name,r,self_ok,double,held in [("direct",direct,True,1.,3.),
                                        ("direct+link",mixed,True,.5,2.),
                                        ("static+swing",swing,False,0.,2.)]:
        state = r.I/r.d
        r.conditions(state,self_ok)
        if self_ok:
            unknown = launch(r.d)
            r.conditions(unknown)
            signal = r.diagnose(unknown)
            if r is mixed:
                assert abs(signal-double)>.001
                assert abs(np.mean(abs(np.linalg.eigvalsh(r.both)))**2-.25)<tol
            else:
                assert abs(signal-double)<tol
        value = r.diagnose(state)
        check = 2*mean(effect(r.interrupt(0,read(r.Q[1]))[1]),state)+4*mean(r.h(tau),state)
        assert abs(check-held)<tol and abs(value-double)<tol
        print(f"{name:16s} {int(not self_ok)} {value:.7f} {check:.7f}")


if __name__=="__main__":
    print("Model, dimension, mean p, phase disagreement, read disagreement, both change at tau")
    for s,t in product([-1,1],repeat=2):
        verify(f"separate {s:+d}{t:+d}",core(0.,s,t))
    verify("link",core(1.))
    for v,p in product([-1,1],[.01,.25,.5,.75,.99]):
        verify(f"v={v:+d} p={p:.2f}",core(p,v))
    parts = [core(.19,-1),core(.82,1),core(0.,-1),core(1.)]
    # Allow invisible scalar energy offsets and a hidden common change of basis.
    shifted = [(H+j*sqrt(3)*np.eye(len(H)),a,b,P) for j,(H,a,b,P) in enumerate(parts)]
    verify("rotated sum",rotate(combine(*shifted)))
    repetition()
    negatives()
