"""Reproduce the three-displacement test on the R309 model.
Python 3, NumPy, motion.py. Run with assertions enabled.
"""
from itertools import permutations, product
from math import cos, sin, pi, sqrt
import numpy as np
from motion import A, D, G, O, adj, gap, split, hidden, check, size, rot, theta, beta

if not __debug__:
    raise RuntimeError('Enable assertions')


def dot(x, y):
    return np.vdot(x, y).real/4


def dephase(x, j):
    return (x+j@x@j)/2


def path_law(v, axes, all_signs=False):
    # Sum separate sign histories. Record the middle sign even when
    # dropping that column before computing the first/last correlation.
    out = {}
    for sig in product((-1,1),repeat=len(axes)):
        m = D
        for a, s in zip(axes, sig):
            m = v @ ((D+s*a)/2) @ m
        out[sig] = size(m)
    check(sum(out.values()), 1)
    return sum((np.prod(s) if all_signs else s[0]*s[-1])*p for s,p in out.items())


def turn(v, i, j):
    check(i@j+j@i,0)
    f0 = v@i@adj(v)
    b0 = adj(v)@i@v
    a = dot(f0, i)
    check(a, path_law(v,[i,i]))
    f, b = f0-a*i, b0-a*i
    d, e = dephase(f,j), dephase(b,j)
    c = path_law(v,[i,j,i])
    check(c, dot(d,e))
    loss = 1-a*a+c
    check(2*loss, size(f-d)+size(b-e)+size(d+e))
    assert loss >= -1e-12 and size(f+b) <= 4*loss+1e-11
    return a,c,loss


def relabel(t):
    return sum(q*m for q,m in zip(t,A))/np.linalg.norm(t)


u = relabel((1,1,1))
extra = [relabel((1,-1,0)),relabel((1,1,-2))]


def four(v):
    return [path_law(v,[A[i],A[j],A[j],A[i]],True) for i,j in ((0,1),(1,2))]


def sample(v):
    check(adj(v)@v,D)
    return np.array([turn(v,i,j) for i,j in permutations(A,2)]+[turn(v,u,j) for j in extra])


def grid(v, choices):
    # Check each three-leg record using full spatial wave functions.
    # Use separate one-leg position registers, each with a fresh origin.
    # Transfer the spin unchanged to the next register irrespective of sign.
    results = []
    for i in range(3):
        a = np.zeros((5,5,5,4,4),complex)
        a[0,0,0] = D
        axes = tuple(k for k in range(3) if k!=i)
        a = np.fft.ifftn(a,axes=axes,norm='ortho')
        for k in (2,1,0):
            a = sum(np.roll(((D+s*A[k])/2)@a,s,axis=k) for s in (-1,1))
        a = v @ np.fft.fftn(a,axes=axes,norm='ortho')
        out = {s:a[tuple(s*np.eye(3,dtype=int)[i])] for s in (-1,1)}
        check(sum(size(m) for m in out.values()),1)
        results.append(out)
    for i,j in permutations(range(3),2):
        val = sum(s*r*size(results[i][r]@results[j][t]@results[i][s])
                  for s,t,r in product((-1,1),repeat=3))
        check(val, choices[i,j])


def main():
    a = cos(2*theta)
    ref = -(1-a*a)
    print("Model                a1         a2         a3       C12        C31")
    for label,v in [('common',gap), ('planar split',split), ('echo split',hidden)]:
        x = sample(v)
        print(f'{label:14}',*(f'{q:10.6f}' for q in [*x[[0,2,4],0], *x[[0,4],1]]))
        grid(v,dict(zip(permutations(range(3),2),x[:6,1])))
    check(sample(gap), [a,ref,0])
    check(sample(hidden), [a,ref*cos(2*beta),-ref*(1-cos(2*beta))])
    check(sample(split)[[0,2,4],0],[a,a,1])
    # Exceptional angle. A pi rotation in the third axis distinguishes
    # transverse signs without changing any unrotated corner correlation.
    half = rot(G,pi/4)
    exception = half @ O @ A[2]
    check(sample(exception)[:6],[0,-1,0])
    check(sample(half),[0,-1,0])
    check(four(half),[-1,-1])
    check(four(exception),[-1,1])
    for choice in (D,O@A[0],O@A[1],O@A[2]):
        w = half@choice
        check(sample(w)[:6],[0,-1,0])
        check(np.allclose(four(w),[-1,-1])*1, int(choice is D))
    print("Four signs on original axes, common", np.rint(four(half)).astype(int),
          "exception",np.rint(four(exception)).astype(int))
    eps = sample(exception)[6:,2]
    assert max(eps) > .5
    print('Optional rotated settings, exceptional deficits',*(f'{q:.9f}' for q in eps))
    for phi in np.linspace(-pi,pi,13):
        for ang in (0.03,pi/6,pi/4,pi/3,pi/2-.03):
            v = rot(G,ang) @ rot(O,phi)
            x = sample(v)
            check(x[:,1],-sin(2*ang)**2*cos(2*phi))
            h = cos(phi)*G + 1j*sin(phi)*G@O
            check(sample(rot(h,ang))[:,2],0)
    rng = np.random.default_rng(309)
    for _ in range(200):
        q,_ = np.linalg.qr(rng.standard_normal((4,4))+1j*rng.standard_normal((4,4)))
        sample(q)
    print('Full grids for three rivals. 65 echo twists, 65 common axes, 200 additional unitaries.')
    print('All correlation, deficit and stability checks passed.')


if __name__=='__main__':
    main()
