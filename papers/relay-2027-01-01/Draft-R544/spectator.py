"""Checks for Spectator.md. Python 3.11 + NumPy, with assertions enabled."""
from functools import reduce
from itertools import product
import numpy as np


def dag(a):
    return a.conj().T


def dot(a, b):
    return np.vdot(a,b) / len(a)


def norm2(a):
    return dot(a, a).real


def close(x, y, tol=5e-10):
    assert np.allclose(x, y, atol=tol, rtol=tol), (x, y)


def kron(*ops):
    return reduce(np.kron, ops)


def shiftclock(n):
    z = np.diag(np.exp(2j*np.pi*np.arange(n)/n))
    x = np.roll(np.eye(n), 1, axis=0)
    return {(u,v): np.linalg.matrix_power(z,u) @ np.linalg.matrix_power(x,v)
            for u,v in product(range(n), repeat=2)}


I = np.eye(3)
W = shiftclock(3)
P = [(1,0),(0,1)]
T = [(1,0),(0,1),(1,1),(1,2)]
omega = np.exp(2j*np.pi/3)


def local(m, j, r):
    return kron(*[m if i==j else np.eye(d) for i,d in enumerate((3,3,3,r))])


def system(r):
    return [{uv:local(op,i,r) for uv,op in W.items()} for i in range(3)]


def additive(h, bases):
    # Direct projection onto all local algebras and the spectator algebra.
    r = len(h)//27
    h0 = kron(np.eye(27,dtype=complex), np.einsum('iaib->ab', h.reshape(27,r,27,r))/27)
    for site in bases:
        for k,b in site.items():
            if k!=(0,0):
                h0 += dot(b,h)*b
    return h0


def wait(h, t):
    e,v = np.linalg.eigh(h)
    return (v*np.exp(-1j*t*e)) @ dag(v)


def weights(h, bases):
    # Reconstruct local terms from one complex slope per +/- Weyl pair.
    r = len(h)//27
    h0 = additive(h, bases)
    gamma = h-h0
    measured = 0.
    direct = 0.
    for i,site in enumerate(bases):
        for p in P:
            b = site[p]
            measured += norm2(h@b-b@h)
            direct += norm2(gamma@b-b@gamma)
        for u,v in T:
            p = P[1] if u else P[0]
            b = site[p]
            q = site[(u+p[0])%3,(v+p[1])%3]
            slope = dot(q, 1j*(h@b-b@h))
            factor = omega**(-v*p[0]) - omega**(-u*p[1])
            close(slope/(1j*factor),dot(site[u,v],h))
            measured -= 2*((u!=0)+(v!=0))*abs(slope)**2
    close(measured, direct)
    # Independently compute weighted support from partial trace projections.
    energy = 0.
    for j in range(3):
        dims = [3,3,3,r]
        order = [j]+[i for i in range(4) if i!=j]
        g = gamma.reshape(dims*2).transpose(order+[i+4 for i in order])
        g = g.reshape(3,9*r,3,9*r)
        absent = np.einsum('iajb,ij->ab',g,I)/3
        energy += norm2(gamma)-norm2(absent)
    close(sum(norm2(gamma@b-b@gamma) for site in bases
              for b in site.values())/9,2*energy)
    assert 3*norm2(gamma)-1e-9 <= direct <= 18*norm2(gamma)+1e-9
    return norm2(gamma), energy, measured


def gate(u,bases):
    # Full operator Schmidt cuts, independently of trace overlap calculations.
    dims = [3,3,3,len(u)//27]
    vec = u.reshape(dims*2).transpose(0,4,1,5,2,6,3,7).reshape(
            9,9,9,dims[3]**2)/np.sqrt(len(u))
    loss = 0.
    impurity = 0.
    dominant = []
    for i,site in enumerate(bases):
        m = np.moveaxis(vec,i,0).reshape(9,-1)
        a,s,_ = np.linalg.svd(m,full_matrices=False)
        dominant.append(a[:,0])
        ent = 1.-sum(s**4)
        loss_site = 0.
        total = 0.
        for k,b in site.items():
            y = dag(u)@b@u
            miss = 1.-sum(abs(dot(q,y))**2 for l,q in site.items() if l!=(0,0))
            if k!=(0,0):
                total += miss
            if k in P:
                loss_site += miss
        close(total/9,ent)
        assert 1.5*ent-1e-10 <= loss_site <= 3*ent+1e-10
        loss += loss_site
        impurity += ent
    rest = np.einsum('i,j,k,ijkl->l',*[v.conj() for v in dominant],vec)
    assert np.vdot(rest,rest).real>=1-impurity-1e-10
    if np.linalg.norm(rest)>1e-12:
        def polar(v,n):
            a,_,b = np.linalg.svd(v.reshape(n,n))
            return a@b
        prod = kron(*[polar(v,n) for v,n in zip(dominant+[rest],dims)])
        bound = 4*(2-2*np.sqrt(max(0,1-2*loss/3)))
        assert norm2(prod-u)<=bound+1e-9
    return loss,impurity


def test(h,bases,t):
    e = np.linalg.eigvalsh(h)
    x = (e[-1]-e[0])*t
    assert 0 < x < np.pi
    g2,energy,c = weights(h,bases)
    u = wait(h,t)
    loss,ent = gate(u,bases)
    f = np.sinc(x/np.pi)**2
    assert 2*energy*t*t*f-1e-9 <= ent <= 2*energy*t*t+1e-9
    assert 3*g2*t*t*f-1e-9 <= loss <= 18*g2*t*t+1e-9
    v = wait(additive(h,bases),t)
    assert norm2(u-v) <= t*t*g2+1e-9
    # Two forward paths, at the same known elapsed time.
    j = sum(norm2(site[p]@u-u@dag(v)@site[p]@v) for site in bases for p in P)
    assert j >= loss-1e-9
    assert j/24 >= (t*np.sinc(x/np.pi))**2*g2/8-1e-9
    vref = v.reshape(27,len(v)//27,27,len(v)//27)
    # The reference includes spectator evolution, which drops out of every conjugation.
    relative = (u@dag(v)).reshape(vref.shape)
    rem = np.einsum('iaib->ab',relative)/27
    a,_,b = np.linalg.svd(rem)
    assert norm2(u-kron(np.eye(27),a@b)@v)<=2*j/3+1e-9
    return loss,c


def example():
    rng = np.random.default_rng(54452)
    for r in (1,2,3):
        bases = system(r)
        for t in (.04,.2,.75,1.5):
            y = rng.normal(size=(27*r,27*r))+1j*rng.normal(size=(27*r,27*r))
            h = (y+dag(y))/2
            h /= np.linalg.norm(h,ord=2)
            test(h,bases,t)
            close(gate(wait(additive(h,bases),t),bases)[0],0.)
    print('12 dense generators and 12 additive comparisons passed, r=1,2,3')
    r = 2
    bases = system(r)
    R = np.diag([1.,1.,-1.])
    S = np.diag([1.,-1.])
    h = kron(R,I,I,S)
    g2,_,c = weights(h,bases)
    close(g2,8/9)
    close(c,3*g2)
    for t in (.02,.25,.6,np.pi/4,1.38):
        loss,_ = test(h,bases,t)
        close(loss, (2/3)*np.sin(2*t)**2)
    close(gate(wait(h,np.pi/2),bases)[0],0.)
    print('Lower bound saturated at five waits, exact alias at diameter x wait = pi')
    q = kron(*([W[1,1]]*3),np.eye(r))
    h = q+dag(q)
    g2,_,c = weights(h,bases)
    close(c,18*g2)
    t=.001
    loss,_=test(h,bases,t)
    close(loss/t**2/g2,18,1e-5)
    print('Upper constant from slopes and finite ratio',round(c/g2,6),round(loss/t**2/g2,5))
    # One hidden dimension acts as a control. At the printed wait the conditional
    # operations I and diag(1,1,-1) map a balanced input to orthogonal outputs.
    for r in (2,3,5,1000):
        analytic=(8/3)*(r-1)/r**2
        if r<=5:
            sel = np.diag([1.]+[0.]*(r-1))
            loss,_ = gate(wait(kron(R,I,I,sel),np.pi/2), system(r))
            close(loss,analytic)
        print('Rare control r',r,'loss',round(analytic,8))
    for q,p in [(5,7),(29,41),(169,239),(985,1393)]:
        assert p*p-2*q*q==-1
        print('Two-delay alias q',q,'second loss',round(2/3*np.sin(np.pi*q*np.sqrt(2))**2,10))
    assert 20*199**598 < 200**598 and 20*199**597 >= 200**597
    print('Ideal validation at interaction ratio 1/5, 598 zero failures, bound',round((199/200)**598,9))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Replay needs assertions')
    example()
