"""Uncalibrated clocks: observed matrices, true trajectory and graph bounds."""
import itertools as it
from math import pi, sin, sqrt
import numpy as np
from scipy.linalg import eigh, expm

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
LAMBDA = 1/16
target = 1-.75*sin(LAMBDA)**2


def kron(seq):
    a = np.ones((1,1),complex)
    for w in seq:
        a = np.kron(a,w)
    return a


def algebra(n):
    P = [[kron([w if j==i else I for j in range(n)]) for w in (X,Y,Z)] for i in range(n)]
    swaps = {(i,j): (np.eye(2**n)+sum(a@b for a,b in zip(P[i],P[j])))/2
             for i,j in it.combinations(range(n),2)}
    return P, swaps


def hs2(A):
    return np.vdot(A,A).real/len(A)


def channel(U,site):
    new = [U@p@U.conj().T for p in site]
    M = np.array([[np.vdot(a,b).real/len(U) for b in new] for a in site])
    err = sum(hs2(b-sum(d*p for d,p in zip(col,site))) for col,b in zip(M.T,new))
    assert abs(3-np.sum(M*M)-err)<2.e-11
    return M,err


def evaluate(H,T,P,swaps,edges):
    n = len(P)
    d = len(H)
    val,V = eigh(H)
    freq = (val[:,None]-val[None,:])*T
    U = expm(-1j*T*H)
    free = [channel(U,site) for site in P]
    zeta = np.array([e for _,e in free])
    results = []
    for i,j in edges:
        W = swaps[i,j]
        full = V.conj().T@W@V
        avg = V@(full*np.exp(.5j*freq)*np.sinc(freq/(2*pi)))@V.conj().T
        var = max(0.,1.-hs2(avg))
        runs = [expm(-1j*(T*H+b*W)) for b in (LAMBDA,-LAMBDA)]
        for idx in (i,j):
            site = P[idx]
            M0,err = free[idx]
            M = sum(channel(u,site)[0] for u in runs)/2
            observed = (1+np.sum(M0*M))/4
            true = (1+sum(np.trace(channel(U.conj().T@u,site)[0]) for u in runs)/2)/4
            assert abs(observed-true)<=sqrt(3*err)/4+1.e-11
            # projection Q averages over the Pauli actions on the marked site
            qavg = (avg+sum(p@avg@p for p in site))/4
            D = var+hs2(qavg-.5*np.eye(d))
            assert abs(D-(.75-hs2(avg-qavg))) < 2.e-11
            gap = true-target
            assert .5*LAMBDA**2*D-1.e-11 <= gap <= 1.5*LAMBDA**2*D+1.e-11
            bound = (observed-target+sqrt(3*err)/4)*2/LAMBDA**2
            assert var <= bound+1.e-8
            results.append([err,observed-target,D,var,bound,hs2(H@W-W@H)])
    return np.array(results),zeta


def aliases():
    print("case                  N   max free loss    max contact gap    max variance")
    for n in [3,4,5]:
        P,S = algebra(n)
        edges = [(i,i+1) for i in range(n-1)]
        base = sum(.24*X0-.37*Y0+.09*Z0 for X0,Y0,Z0 in P)
        count = np.array([b.bit_count() for b in range(2**n)])
        collective = 2*pi*np.diag(np.abs(count-n//2))
        cases = [("common",base,1.),("split",base+.75*P[-1][2],1.),
                 ("one_wait_alias",collective,1.),("alias_second_wait",collective,sqrt(2)),
                 ("nonsymmetric_revival",2*pi*P[-1][1],1.),
                 ("nonlocal",base+.31*P[0][0]@P[1][2],1.)]
        for name,H,T in cases:
            r,z = evaluate(H,T,P,S,edges)
            print(f"{name:21} {n} {z.max():14.8f} {max(abs(r[:,1])):18.10f} {r[:,3].max():15.9f}")
            passes = z.max()<1.e-10 and max(abs(r[:,1]))<1.e-10
            assert passes == (name in ["common","one_wait_alias"])
            if name=="nonsymmetric_revival":
                assert z.max()<1.e-10 and max(abs(r[:,1]))>1.e-6
            if name=="alias_second_wait":
                assert z.max()>1.e-4 and r[:,3].max()<1.e-10


def random_checks():
    rng = np.random.default_rng(396)
    total=0
    for n in [3,4,5]:
        P,S = algebra(n)
        edges = [(i,i+1) for i in range(n-1)]
        lap = np.zeros((n,n))
        for i,j in edges:
            lap[i,i]+=1
            lap[j,j]+=1
            lap[i,j]=lap[j,i]=-1
        gamma = np.linalg.eigvalsh(lap)[1]
        for trial in range(8):
            k = 2+trial%2
            # Expand explicit word coefficients, leaving (0,n-1) absent.
            co = {}
            for word in it.product(range(4),repeat=n):
                if sum(bool(c) for c in word)>k or not any(word) or (word[0] and word[-1]):
                    continue
                if sum(bool(c) for c in word)>1 and rng.random()>.2:
                    continue
                co[word] = rng.normal()
            A = sum(v*kron([[I,X,Y,Z][j] for j in word]) for word,v in co.items())
            J = max(sum(abs(v) for w,v in co.items() if w[i]) for i in range(n))
            b0 = 2*J*sqrt(k*(2*k-1))
            b = 2*J*sqrt((k+1)*(2*k))
            orbit = {}
            fields = np.zeros((n,3))
            pairs = set()
            multi = 0.
            for word,v in co.items():
                loc = [i for i,w in enumerate(word) if w]
                if len(loc)==1:
                    fields[loc[0],word[loc[0]]-1]=v
                else:
                    multi+=v**2
                    pairs.update(it.combinations(loc,2))
                key = tuple(sorted(word))
                orbit[key] = orbit.get(key,0)+v
            density = len(pairs)/len(S)
            symmetric2 = sum(v*v/len(set(it.permutations(key))) for key,v in orbit.items())
            dispersal = hs2(A)-symmetric2
            err = multi+np.sum((fields-fields.mean(0))**2)
            assert err*(1-density) <= dispersal+1.e-10
            for T in [.95/(b0+2*J),1.,3.]:
                r,z = evaluate(A,T,P,S,edges)
                total+=len(r)
                comm = r[::2,5].sum()
                assert 2*gamma*dispersal<=comm+1.e-8
                assert np.all(r[:,5]*T**2<=20*(1+b*b*T*T)*r[:,3]+1.e-8)
                L = 10*(1+b*b*T*T)*np.maximum(0,r[::2,4]).sum()/(gamma*T*T)
                assert dispersal<=L+1.e-8
                if T*(b0+2*J)<=1:
                    assert multi<=z.sum()/(4*T*T)+1.e-8
                    assert err<=L+z.sum()/(4*T*T)+1.e-8
    print("PASS: oriented random comparisons",total)
    print("Free projection, general Contact (A), variance, graph and short-wait bounds")


if __name__ == "__main__":
    aliases()
    random_checks()
