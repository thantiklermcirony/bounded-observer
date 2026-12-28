"""R310. Sign words, a three-flight impostor and four-flight identification.

NumPy only. The finite calculations illustrate the exact argument in Words.md.
A history index 2*i + q chooses axis i and records sign 2*q-1.
"""
from math import cos, sin, pi
from itertools import permutations, product
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions for the numerical checks.")

I = np.eye(2)
x = np.array([[0, 1], [1, 0]])
z = np.diag([1, -1])
y = 1j*x@z
D = np.eye(4)
A = [np.kron(z,y), np.kron(z,x), np.kron(y,I)]
X = np.kron(x,I)
Z = 1j*A[0]@A[1]@A[2]
Y = -1j*Z@X
T = [Z@a for a in A]
U = [-1j*X@a for a in A]
blind = [X,Y,Z] + T
axes = (0,1,2)
signs = (-1,1)
letters = list(product(axes,signs))
P = np.array([(D+s*A[i])/2 for i,s in letters])


def adj(m):
    return m.conj().swapaxes(-1,-2)


def check(m,n):
    assert np.max(abs(np.asarray(m)-np.asarray(n))) < 2e-11


def rot(m,t):
    return cos(t)*D-1j*sin(t)*m


def ind(i,s):
    return 2*i + int(s == 1)


def eps(i,j,k):
    return ((j-i)*(k-i)*(k-j))//2


def model(t,beta,signs_by_axis=(1,1,1)):
    """Use a distinct correction for each axis for the impostor."""
    gates = []
    for i in axes:
        q = D
        j,k = [a for a in axes if a != i]
        if signs_by_axis[i] != signs_by_axis[k]:
            q = q@U[j]
        if signs_by_axis[i] != signs_by_axis[j]:
            q = q@U[k]
        check(q@A[i],A[i]@q)
        gates.append(rot(X,signs_by_axis[i]*t)@rot(Z,beta)@q)
    m = np.array([gates[i]@p for p,(i,_) in zip(P,letters)])
    check(adj(m)@m,P)
    check((m@adj(m)).reshape(3,2,4,4).sum(axis=1),np.tile(D,(3,1,1)))
    return m


def histories(m):
    chain = D.reshape(1,4,4)
    probs,blocks = [],[]
    for n in range(1,5):
        chain = (m[None,:] @ chain[:,None]).reshape(-1,4,4)
        effects = adj(chain)@chain
        states = chain@adj(chain)/4
        for h in blind:
            check(np.trace(effects@h,axis1=-2,axis2=-1),0)
            check(np.trace(states@h,axis1=-2,axis2=-1),0)
        probs.append(np.trace(states,axis1=-2,axis2=-1).real.reshape((6,)*n))
        blocks.append((effects,states))
    return probs,blocks


def rank(m):
    return np.linalg.matrix_rank(m,tol=1e-9)


def spans(blocks):
    widths = []
    for effects,states in blocks[:2]:
        e = effects.reshape(-1,16)
        r = states.reshape(-1,16)
        widths.append((rank(e),rank(r),rank((e.conj()@r.T).real)))
    return widths


def measurements(p,t,beta):
    a,b = cos(2*t),sin(2*t)
    for i,j in permutations(axes,2):
        for u,v in product(signs,repeat=2):
            check(p[1][ind(i,u),ind(i,v)],(1+a*u*v)/4)
            check(p[1][ind(i,u),ind(j,v)],.25)
        for k in axes:
            if k == j:
                continue
            for u,v,w in product(signs,repeat=3):
                g = cos(2*beta) if i == k else v*eps(i,j,k)*sin(2*beta)
                expected = (1-u*w*b*b*g)/8
                check(p[2][ind(i,u),ind(j,v),ind(k,w)],expected)


def transition_check(m,t,beta):
    """Check the two compressed Bloch directions and same-axis rotations."""
    for n,(j,r) in enumerate(letters):
        h = P[n]
        transverse = [k for k in axes if k != j]
        basis = [h@U[k]@h for k in transverse]
        for k,q in zip(transverse,basis):
            z = 2*h@(m[ind(k,1)]@adj(m[ind(k,1)]) / 2)@h
            check(z,(h+sin(2*t)*q)/2)
            e = adj(m[n])@A[k]@m[n]
            check(e,-sin(2*t)*h@adj(rot(Z,beta))@U[k]@rot(Z,beta)@h)
        for l,s in enumerate(signs):
            g = P[ind(j,s)]
            w = g@m[n] / sqrt_positive((1+r*s*cos(2*t))/2)
            check(adj(w)@w,h)
            check(w@adj(w),g)
            matrix = [[np.trace(g@U[k]@w@q@adj(w)).real/2 for q in basis]
                      for k in transverse]
            check(np.array(matrix).T@matrix,I)


def sqrt_positive(v):
    assert v>0
    return v**.5


def endpoint(t,beta):
    p,blocks = histories(model(t,beta))
    assert spans(blocks)[-1] == (4,4,4)
    a = round(cos(2*t))
    # Measure and replace, matching even the endpoint conditional spin for I/4.
    for n,(i,s) in enumerate(letters):
        state = (D+s*a*A[i])/4
        check(blocks[0][1][n],state/2)
        for j,u in letters:
            m = model(t,beta)[ind(j,u)]
            update = m@state@adj(m)
            check(update,np.trace(update)*(D+u*a*A[j])/4)
    print("Endpoint a=%+d. Rank 4. Replacement matches every one-step update on the reachable list." % a)


def example(t,beta):
    m = model(t,beta)
    p,blocks = histories(m)
    measurements(p,t,beta)
    transition_check(m,t,beta)
    assert spans(blocks)[0][:2] == (4,4)
    assert spans(blocks)[1] == (10,10,10)
    rival,_ = histories(model(t,beta,(1,1,-1)))
    gauge,_ = histories(model(-t,beta))
    for v,w in zip(p,gauge):
        check(v,w)
    diff = [np.max(abs(u-v)) for u,v in zip(p,rival)]
    check(diff[:3],0)
    assert diff[3] > 1e-6
    a,b = cos(2*t),sin(2*t)
    prefix = (ind(0,1),ind(2,1),ind(2,1))
    check(p[2][prefix],cos(t)**2/4)
    gaps = [p[3][prefix+(ind(k,1),)]-rival[3][prefix+(ind(k,1),)] for k in (0,1)]
    check(np.linalg.norm(gaps),cos(t)**2*b*b/4)
    print("a=% .6f beta=% .6f. Two-step ranks 10,10,10. Three-step gap zero. Four-step max gap %.9f." %
          (a,beta,diff[3]))
    print("Turns C_121=% .9f, triple M_123=% .9f." %
          (-b*b*cos(2*beta), -b*b*sin(2*beta)))


def audit_settings():
    tr = {(i,j,k) for i,j,k in product(axes,repeat=3) if k!=j}
    qu = {(i,j,j,k) for i,j,k in product(axes,repeat=3) if i!=j or k!=j}
    assert (len(tr),len(qu)) == (18,24)
    seen = {word[:k] for word in tr | qu for k in range(1,len(word)+1)}
    assert all(tuple(w) in seen for n in range(1,4) for w in product(axes,repeat=n))
    for i,j,k in product(axes,repeat=3):
        if i!=j or k!=j:
            assert (i,j,j,k) in seen
    print('18 triples and 24 four-flight settings include every shorter word as a prefix.')


if __name__ == "__main__":
    audit_settings()
    for t,beta in ((pi/3,0.),(pi/3,pi/5),(pi/4,pi/4),(.31,-.72)):
        example(t,beta)
    for t in (0.,pi/2):
        endpoint(t,pi/5)
