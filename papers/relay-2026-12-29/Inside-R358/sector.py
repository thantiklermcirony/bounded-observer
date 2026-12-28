"""R358. Measure the weight of the opposite orientation and its entropy cost."""
import math
import numpy as np
from filter import I, P, depol, apply, expectation, rho, s, check, root


def binary(a,d):
    return sum(p*math.log2(p/r) for p,r in ((a,d),(1-a,1-d)) if p>0)


def entropy(state):
    return -sum(float(p)*math.log2(p) for p in np.linalg.eigvalsh(state) if p>1e-14)


def realize(n,k,e,wrong):
    # n qubit copies total, k carry the reflected first question.
    d = k/n
    q = 1-2*root*e
    a = max(d,(3*q-1)/2)
    alpha = a if wrong else min(d,1-a)
    cap = (1+2*alpha)/3 if wrong else 1-2*alpha/3
    scale = q/cap
    assert -1e-14 <= scale <= 1+1e-14
    # X conjugation rotates by diag(+,-,-). The negative scale -1/3
    # followed by X yields a first-axis reflection at visibility 1/3.
    simple = depol(min(1.,scale))
    reversal = [P[0] @ v for v in depol(-min(1.,scale)/3)]
    blocks = []
    effects = np.zeros((3,2*n,2*n),complex)
    for i in range(n):
        alt = i<k
        weight = alpha/k if alt else (1-alpha)/(n-k)
        ks = reversal if alt!=wrong else simple
        enc = np.zeros((2*n,2),complex)
        enc[2*i:2*i+2] = I
        blocks += [math.sqrt(weight)*enc @ v for v in ks]
        effects[:,2*i:2*i+2,2*i:2*i+2] = P
        if alt:
            effects[0,2*i:2*i+2,2*i:2*i+2] *= -1
    check(sum(v.conj().T @ v for v in blocks),I)
    center = apply(blocks,I/2)
    check(np.trace(center[:2*k,:2*k]),alpha)
    check(math.log2(2*n)-entropy(center),binary(alpha,d))
    assert binary(alpha,d) <= binary(a,d)+1e-10
    target = s.copy()/root
    if wrong:
        target[0] *= -1
    for col,x in enumerate((s/root).T):
        r = apply(blocks,rho(x))
        y = np.array([np.trace(v @ r).real for v in effects])
        check(y,target[:,col]*q)
        check(abs(y-target[:,col])/2,e)
    return a,binary(a,d)


def random_instruments():
    # Two output sectors, selective population and coherence allowed.
    rng = np.random.default_rng(358009)
    reflection = np.diag([-1,1,1])
    neg = 0
    for _ in range(500):
        k = np.linalg.qr(rng.normal(size=(12,2))+1j*rng.normal(size=(12,2)))[0].reshape(3,4,2)
        def effective(x):
            r = apply(k,x)
            return expectation(r[:2,:2])+reflection @ expectation(r[2:,2:])
        alpha = np.trace(apply(k,I/2)[2:,2:]).real
        t = np.column_stack([effective(v/2) for v in P])
        bound = 1+2*alpha if np.linalg.det(t) < 0 else 1+2*(1-alpha)
        assert np.linalg.svd(t,compute_uv=False).sum() <= bound+1e-10
        neg += int(np.linalg.det(t)<0)
    print('500 coherent two-sector channels. Negative orientations:',neg)


if __name__ == '__main__':
    errors = [0.,.01,.05,.1,.15,.18,1/(3*root)]
    for n,k in ((2,1),(5,1),(5,2),(16,1)):
        for e in errors:
            a,price = realize(n,k,e,True)
            realize(n,k,e,False)
            if n==16:
                print(f'error {e:.6f}  optimal wrong-sector mass {a:.8f}  bits {price:.9f}')
    print('56 channel constructions. Tetrahedron probabilities and entropy for a maximally mixed input checked.')
    random_instruments()
