"""R91 projective composition. Python 3.10+ and NumPy. No external data."""
from collections import Counter
from itertools import product
from math import cosh, log, pi, sin
import numpy as np


def close(x,y):
    assert np.max(np.abs(x-y))<2e-10


def q(v):
    x,y = v
    return 2*x*x+2*x*y+3*y*y


def diagonal_checks():
    values = list(product(range(-3,4),repeat=2))
    add = lambda x,y: tuple(i+j for i,j in zip(x,y))
    neg = lambda x: tuple(-i for i in x)
    for x,y in product(values,repeat=2):
        assert q(add(x,y))+q(add(x,neg(y)))==2*q(x)+2*q(y)
        T = [x,y,neg(add(x,y))]
        sums = Counter(add(a,b) for a,b in product(T,repeat=2))
        assert sums == Counter([add(a,a) for a in T]+2*[neg(a) for a in T])
        assert sum(q(k)*v for k,v in sums.items())==6*sum(map(q,T))
        # Splitting one centered list after inserting a free sign pair.
        tail = [neg(y),neg(x)]
        assert Counter([x,y]+tail+[add(x,y),neg(add(x,y))])==Counter(T+[add(x,y)]+tail)
    print("PASS 2401 vector pairs, sign parallelograms, triple tensor spectra and inserted flags")
    lhs = log((cosh(2.)+1)/2)
    rhs = log(cosh(2.))/2
    assert lhs>rhs
    print(f"Counterexample without centered flags: {lhs:.9f} > {rhs:.9f}")


def tr(a):
    return np.trace(a)/len(a)


def dot(a,b):
    return tr(a.conj().T@b).real


def project(a):
    return a-tr(a)*np.eye(len(a))


def centered_metric(a,b):
    return dot(project(a),project(b))


def pair(a,b):
    return np.kron(a,np.eye(len(b)))+np.kron(np.eye(len(a)),b)


def matrix_checks():
    rng = np.random.default_rng(91)
    for d,e in ((2,2),(2,3),(3,4),(4,5)):
        def mat(n):
            x = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            return project(x+x.conj().T)
        x,y = mat(d),mat(d)
        z,w = mat(e),mat(e)
        flag = lambda a,b: np.block([[a,np.zeros((d,e))],[np.zeros((e,d)),b]])
        close(dot(flag(x,z),flag(y,w)),(d*dot(x,y)+e*dot(z,w))/(d+e))
        close(dot(pair(x,z),pair(y,w)),dot(x,y)+dot(z,w))
        comm = lambda a,b:a@b-b@a
        B,C = pair(x,x)/np.sqrt(2),pair(y,y)/np.sqrt(2)
        close(dot(comm(B,C),comm(B,C)),dot(comm(x,y),comm(x,y))/2)
        close(tr(np.linalg.matrix_power(B,4)),tr(np.linalg.matrix_power(x,4))/2+1.5*tr(x@x)**2)
    print("PASS centered flag and tensor costs, noncommuting commutator and fourth-moment identities")


def route_checks():
    I = np.eye(2)
    X = np.array([[0,1],[1,0]])
    Y = np.array([[0,-1j],[1j,0]])
    Z = np.diag([1,-1])
    # Two conjugate energy rays for real rotations and a launch detector.
    conjugates = np.array([[1.,1.],[1j,-1j]])/np.sqrt(2)
    close(abs(conjugates[0])**2,[.5,.5])
    splitter = conjugates.conj().T
    close(abs((splitter@conjugates)[0])**2,[1.,0.])
    v = splitter@Y@splitter.conj().T
    close(dot(v,Y),0)
    close(np.linalg.matrix_rank(np.stack([Y,v,1j*(Y@v-v@Y)]).reshape(3,4)),3)
    for d in (2,3,4,5,17):
        # A nontrivial closed projective loop in one coherent branch.
        h = np.eye(d)*(-1/d)
        h[0,0] += 1
        close(tr(h),0.)
        phase = np.exp(2j*pi*np.diag(h))
        close(phase,np.exp(-2j*pi/d))
        probability = abs(1-phase[0])**2/4
        close(probability,sin(pi/d)**2)
        if d<=3:
            print(f"Closed projective loop, d={d}, opposite-port probability {probability:.6f}")
        # Relative U(2) moving against d-2 fixed levels.
        lifted = [np.pad(a,((0,d-2),(0,d-2))) for a in (I,X,Y,Z)]
        gram = np.array([[centered_metric(a,b) for a in lifted] for b in lifted])
        close(gram,np.diag([2*(d-2)/d**2,2/d,2/d,2/d]))
        assert np.linalg.matrix_rank(gram)==(3 if d==2 else 4)
    print("PASS d=2 conjugate-energy split and three control directions")
    print("PASS relative U(2) trace metrics, rank 3 without a spare level and 4 with one")


def pressure_test():
    # A three-dimensional target, with three independent spatial gradients.
    # The 18 symmetric first derivatives of the gravitational momentum
    # enter the divergence through just three combinations.
    pairs = [(i,j) for i in range(3) for j in range(i,3)]
    derivs = [(a,i,j) for a in range(3) for i,j in pairs]
    div = np.zeros((3,len(derivs)))
    for a in range(3):
        for b in range(3):
            div[b,derivs.index((a,min(a,b),max(a,b)))] += 2
    assert np.linalg.matrix_rank(div)==3
    _,_,vh = np.linalg.svd(div,full_matrices=True)
    null = vh[3:]
    close(div@null.T,0.)
    A = np.array([[1.,1.,0.],[0.,2.,1.],[1.,0.,3.]])
    G = A.T@A
    right = div.T@np.linalg.inv(div@div.T)
    jets = []
    for p in np.concatenate([np.eye(3),-np.eye(3)]):
        j = A.T@p
        close(j@np.linalg.solve(G,j),1.)
        # Some diagonal derivative always solves the momentum-norm constraint.
        response = (np.linalg.solve(G,j)@div)
        assert any(abs(response[derivs.index((a,a,a))])>.01 for a in range(3))
        J = right@j
        for jet in [J,*(J+null)]:
            close(div@jet,j)
            jets.append(jet)
    assert np.linalg.matrix_rank(np.array(jets)[1:]-jets[0])==18
    print("PASS 96 constrained first-derivative samples, affine rank 18, dimension-three target")


if __name__=="__main__":
    diagonal_checks()
    matrix_checks()
    route_checks()
    pressure_test()
