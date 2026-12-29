"""Finite synthetic checks for Return.md. Angles are dimensionless.
Only the twelve oriented one-reader scores represent the experiment.
All other matrices are independent mathematical comparisons.
"""
import os
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"

from itertools import combinations
from math import atanh, cos, sin, sqrt, log
from functools import lru_cache
import numpy as np
from scipy.special import logsumexp, roots_legendre

X = np.array([[0,1],[1,0]], complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.])
tol = 4.e-11


def lift(op, i, count):
    return np.kron(np.kron(np.eye(2**i), op), np.eye(2**(count-1-i)))


class Evolution:
    def __init__(self, A):
        self.val, self.Q = np.linalg.eigh(A)
        self.width = self.val[-1]-self.val[0]

    def U(self, v):
        return (self.Q*np.exp(-1j*v*self.val)) @ self.Q.conj().T

    def mean_rotated(self, W):
        # Integral of exp(+ivA) W exp(-ivA) over 0 <= v <= 1.
        gap = self.val[:,None]-self.val[None,:]
        kernel = np.exp(.5j*gap)*np.sinc(gap/(2*np.pi))
        return self.Q @ ((self.Q.conj().T @ W @ self.Q)*kernel) @ self.Q.conj().T


def sq(A, weights):
    return float(np.sum(abs(A)**2*weights))


@lru_cache(None)
def integral(order):
    x,w = roots_legendre(order)
    return list(zip(.5+.5*x,.5*w))


class Test:
    def __init__(self, n, G, T, r, eta=1.):
        self.n,self.G,self.T,self.r,self.eta = n,G,T,r,eta
        self.d = 4**n
        self.eye = np.eye(self.d)
        self.S = sum(lift(Z,i,n) for i in range(n))
        self.A0 = -G*self.S
        self.reader = np.eye(2**n)
        self.z = [lift(Z,n+i,2*n).diagonal() for i in range(n)]
        self.B = -G*np.diag(sum(self.z))
        self.H0 = np.kron(self.A0,self.reader)+self.B
        self.pop = np.prod([1+r*z for z in self.z],axis=0)/self.d
        self.logpop = np.log(self.pop)
        self.swap, self.rows = [], []
        cube = np.arange(self.d).reshape((2,)*(2*n))
        for i in range(n):
            # Full SWAP, including equal-sign fixed points.
            self.swap.append(self.eye[cube.swapaxes(i,n+i).ravel()])
            self.rows.append(np.moveaxis(cube,n+i,0).reshape(2,-1))
        self.bare = np.diag(np.exp(1j*T*G*Z.diagonal()))
        self.marked = 0
        self.subsets = 0

    def contact(self, Hminus, i, lam):
        # All H matrices in this method already include the factor T.
        r,T,n = self.r,self.T,self.n
        rows,W = self.rows[i],self.swap[i]
        pop = self.pop/(1+r*self.z[i])  # tracial at the marked position
        env = 2*pop[rows[0]]
        assert abs(env.sum()-1)<tol
        base = Evolution(Hminus)
        refrot = base.U(1)
        meanW = base.mean_rotated(W)
        V = 1-sq(meanW,pop)
        scores, bell = [], []
        for sign in [-1,1]:
            # Physical generator is Hminus/T + sign*lam*W/T.
            U = Evolution(Hminus+sign*lam*W).U(1.)
            for axis in [X,Y,Z]:
                # Prepared and measured on a single reader. Only bare B
                # rotates the axis used at the terminal inspection.
                arm = self.bare @ axis @ self.bare.conj().T
                for orientation in [-1,1]:
                    marked = (np.eye(2)+orientation*r*axis)/2
                    init = np.zeros((self.d,self.d),complex)
                    for a in [0,1]:
                        for b in [0,1]:
                            init[rows[a],rows[b]] = env*marked[a,b]
                    final = U @ init @ U.conj().T
                    marginal = np.array([[final[rows[a],rows[b]].sum()
                                          for b in [0,1]] for a in [0,1]])
                    prob = .5+.5*orientation*np.trace(arm @ marginal).real
                    scores.append(prob)
            # Bell contraction is <Phi|U_I tensor I|Phi> = Tr_R(U_I)/2.
            UI = refrot.conj().T @ U
            block = sum(UI[np.ix_(row,row)] for row in rows)/2
            fidelity = sq(block,env)
            estimate = .5+r*(4*fidelity-1)/6
            assert abs(np.mean(scores[-6:])-estimate)<tol
            bell.append(estimate)
        P = np.mean(scores)
        P0 = .5+.5*r*cos(lam)**2
        assert len(scores)==12 and abs(P-np.mean(bell))<tol
        assert V>=-tol and V<=1+tol
        assert r*lam**2*V/3-tol <= P-P0 <= r*lam**2*V+tol
        self.marked += 1
        return P,V,base,meanW,pop

    def subset(self, A, selected, theta, lam):
        # Ordinary exchange is entirely virtual. All readers use omega_r.
        r,n,T = self.r,self.n,self.T
        H = np.kron(A,self.reader)+self.B
        WT = theta*sum(self.swap[i] for i in selected)
        ordinary = Evolution(T*H+WT)
        ideal = Evolution(T*self.H0+WT)
        tests = [self.contact(T*H+WT-theta*self.swap[i], i, lam)
                 for i in selected]
        width = max(ordinary.width, ideal.width, *(a[2].width for a in tests))
        nodes = integral(max(24, int(16+width)))
        D = 0.
        vs = np.zeros(len(selected))
        err = np.zeros(len(selected))
        for v,wt in nodes:
            U = ordinary.U(v)
            Urel = ideal.U(v).conj().T @ U
            # Equal spectra. Evaluate relative entropy in the two eigenbases.
            loss = np.sum((self.logpop[None,:]-self.logpop[:,None]) *
                          abs(Urel)**2 * self.pop)
            D += wt*loss/n
            signed = 0.
            for l,(i,test) in enumerate(zip(selected,tests)):
                P,V,base,meanW,pop = test
                W = self.swap[i]
                Ui = base.U(v)
                Wv = Ui.conj().T @ W @ Ui
                vs[l] += wt*sq(Wv-meanW,pop)
                # Undo the marked ordinary swap as a mathematical comparison.
                undo = cos(theta*v)*U + 1j*sin(theta*v)*(W @ U)
                e2 = sq(undo-Ui,pop)
                err[l] += wt*e2
                miss = r - self.z[i] @ (abs(undo)**2 @ self.pop)
                assert abs(miss) <= 2*(1+r)*e2+tol
                signed += miss
            assert abs(loss-atanh(r)*signed)<tol
        vlist = np.array([a[1] for a in tests])
        assert np.max(abs(vlist-vs))<tol
        assert np.all(err<=theta**2*vlist+tol)
        V = vlist.mean()
        Dstar = 2*atanh(r)*(1+r)*theta**2*len(selected)/n*V
        assert -tol <= D <= Dstar+tol
        self.subsets += 1
        return np.mean([a[0] for a in tests]), V, D, Dstar

    def run(self, name, A, k, theta, lam, scalar=False):
        n,r,T,G = self.n,self.r,self.T,self.G
        assert max(k*theta,(k-1)*theta+lam)<=self.eta*T and 0<lam<=.125
        settings = [self.subset(A,s,theta,lam) for s in combinations(range(n),k)]
        P,V,D,Dstar = np.mean(settings,axis=0)
        gap = P-(.5+.5*r*cos(lam)**2)
        if scalar:
            assert max(abs(gap),abs(V),abs(D),abs(Dstar))<tol
            gap=V=D=Dstar=0.
        else:
            assert gap>1.e-13 and V>1.e-10
        assert r*lam**2*V/3-tol <= gap <= r*lam**2*V+tol
        assert -tol <= D <= Dstar+tol
        # Check the terminal-interval certificate with the observed gap.
        delta = .45
        q = np.array([r*k/n*sin(theta*(1-delta+delta*v))**2 for v,_ in integral(48)])
        I = ((1+q)*np.log1p(q)+(1-q)*np.log1p(-q))/2
        leading = np.sum([w for _,w in integral(48)]*(G*q-I))
        d = 6*atanh(r)*(1+r)*theta**2*k*gap/(r*lam**2*n*delta)
        rhs = leading-d-(G+atanh(r))*sqrt(2*d)-(log(n+1)+2*self.eta)/n
        eig = np.linalg.eigvalsh(A)
        price = eig.mean()+logsumexp(-eig)-log(len(eig))
        assert price/n >= rhs-tol
        ratio = gap/(r*lam**2*V) if V>0 else 0.
        print(f"{name:11s} {n} {k} {theta:.4f} {lam:.4f} {gap:.6e} {V:.6e} "
              f"{ratio:.5f} {D:.6e} {Dstar:.6e}")
        return rhs,price/n


def main():
    rng = np.random.default_rng(396)
    total = 0
    marked = 0
    subsets = 0
    star = 1.165561185207211
    print("Synthetic thermal units. G=0.81 r=0.67 eta=1 T=4.8 unless specified.")
    print("Columns: family n k theta lambda P-P0 V (P-P0)/(r*lambda^2*V) Dint/n Dstar")
    print("Scalar rows display zero for the undefined ratio.")
    for n in [1,2,3]:
        lab = Test(n,.81,4.8,.67)
        raw = rng.normal(size=(2**n,2**n))+1j*rng.normal(size=(2**n,2**n))
        C = raw+raw.conj().T
        C /= np.linalg.norm(C,2)
        assert np.linalg.norm(C @ lab.A0-lab.A0 @ C)>.01
        for k in range(1,n+1):
            theta = star if k<n else 1.41
            lab.run("scalar",lab.A0+1.37*np.eye(2**n),k,theta,.125,True)
            lab.run("dense",lab.A0+.78*C,k,theta,.125)
            lab.run("near-1e-3",lab.A0+1.e-3*C,k,theta,.125)
            lab.run("bandwidth",lab.A0+9*C,k,theta,.0625)
            total += 4
            if n>1:
                cut = lab.A0+.81*np.diag(np.maximum(abs(lab.S.diagonal())-.44*n,0.))
                lab.run("cut",cut,k,theta,.125)
                total += 1
        marked += lab.marked
        subsets += lab.subsets
    # Highly polarized unused readers and an oriented weak contact.
    lab = Test(3,1.32,5.35,.98)
    print("Additional noncommuting runs with G=1.32 r=0.98 eta=1 T=5.35")
    for k in [1,2,3]:
        lab.run("polarized",lab.A0+.2*C,k,star,.125)
    total += 3
    marked += lab.marked
    subsets += lab.subsets
    print("Nonvacuous finite certificate: G=2.60 r=0.98 eta=1 T=5.35 delta=0.45")
    lab = Test(3,2.6,5.35,.98)
    rhs,price = lab.run("near-1e-3",lab.A0+.001*C,3,1.5,.125)
    assert rhs>0
    print(f"Equation (5) lower bound {rhs:.5f} per site, actual {price:.5f}")
    total += 1
    marked += lab.marked
    subsets += lab.subsets
    print(f"{total} full designs, {subsets} subsets, {marked} marked tests, "
          f"{12*marked} oriented contact probabilities")
    print("Bell contraction, spectral V, squared undo error, (2), (4), (5) passed")
    # A site never marked is invisible here if uncoupled from all marked sites.
    lab = Test(2,.81,4.8,.67)
    alt = lab.A0+.53*lift(X,1,2)
    absolute = lab.T*(np.kron(alt,lab.reader)+lab.B)
    p0 = .5+.5*lab.r*cos(.125)**2
    missing = lab.contact(absolute,0,.125)[0]-p0
    found = lab.contact(absolute,1,.125)[0]-p0
    assert abs(missing)<tol and found>1.e-5
    print("Missing-site control: single marked contact, rival changes only site 2")
    print(f"Mark 1: absolute gap < {tol:.1e}. Mark 2: gap {found:.7f}")


if __name__=="__main__":
    main()
