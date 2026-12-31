"""Repeated local comparisons in finite real matrices. Synthetic checks only."""
import numpy as np
from hidden import check, readings, products

rng = np.random.default_rng(50307)


def pt(r, m, n):
    return r.reshape(m,n,m,n).transpose(2,1,0,3).reshape(m*n,m*n)


def pair(r, s, m, n):
    """Reorder A B A' B' to A A' B B'."""
    return np.kron(r,s).reshape([m,n]*4).transpose(
        0,2,1,3,4,6,5,7).reshape((m*n)**2,(m*n)**2)


def axes(m):
    a = np.eye(m*m).reshape(m*m,m,m)
    s = [a[i*m+j]+a[j*m+i] for i in range(m) for j in range(i,m)]
    k = [a[i*m+j]-a[j*m+i] for i in range(m) for j in range(i)]
    return s,k


def moments(r, m, n):
    a,x = axes(m)
    b,y = axes(n)
    return readings(r,products(a,b)),readings(r,products(x,y))


def cross(r, s, m, n):
    x = axes(m)[1]
    y = axes(n)[1]
    xy = [(a,b) for a in x for b in y]
    h = pair(r,s,m,n)
    effects = [np.kron(np.kron(a,c),np.kron(b,d))
               for a,b in xy for c,d in xy]
    block = readings(h,effects).reshape(len(xy),len(xy))
    check(block,np.outer(moments(r,m,n)[1],moments(s,m,n)[1]))
    return block


def random_state(m,n):
    g = rng.normal(size=(m*n,m*n))
    r = g@g.T
    return r/np.trace(r)


I = np.eye(4)
J = np.array([[0.,-1.],[1.,0.]])
W = np.kron(J,J)
def sign(t):
    return (I+t*W)/4


def local(m):
    a = rng.normal(size=(m,m))
    return a+a.T


print('Number of copies  Random symmetric local products compared')
plus = minus = np.ones((1,1))
for k in range(1,6):
    def add(r,t):
        h = 2**(k-1)
        return np.kron(r,sign(t)).reshape([h,h,2,2]*2).transpose(
            0,2,1,3,4,6,5,7).reshape(4**k,4**k)
    plus,minus = add(plus,1),add(minus,-1)
    check(pt(plus,2**k,2**k),minus)
    for _ in range(12):
        e = np.kron(local(2**k),local(2**k))
        check(np.sum(plus*e),np.sum(minus*e))
    print(f'{k:16d} {12:42d}')
for t in (-1.,-.3,0.,.5,1.):
    for s in (-1.,1.):
        check(cross(sign(s),sign(t),2,2),s*t)
        check(cross(sign(s),sign(s),2,2),1.)
print('Reference correlations agree with target times reference.')
u = np.array([1.,0.,0.,1.])/np.sqrt(2.)
bell = np.outer(u,u)
check(np.linalg.eigvalsh(pt(bell,2,2)),[-.5,.5,.5,.5])
print('Bell alternative rejected by positivity. Minimum eigenvalue -0.5.')
for m,n in [(2,2),(2,3),(3,3)]:
    for _ in range(8):
        r,s = random_state(m,n), random_state(m,n)
        a,b = moments(r,m,n)
        c,d = moments(pt(r,m,n),m,n)
        check(a,c)
        check(b,-d)
        M = cross(r,r,m,n)
        j = np.argmax(np.diag(M))
        recovered = M[j]/np.sqrt(M[j,j])
        check(recovered,np.sign(b[j])*b)
        z = moments(s,m,n)[1]
        check(cross(r,s,m,n)@z/(z@z),b)
        # Both signs for a sufficiently small perturbation of the identity.
        w = .98*np.eye(m*n)/(m*n)+.02*r
        assert np.linalg.eigvalsh(pt(w,m,n)).min()>0
    print(f'{m} by {n}: 8 independent two-copy and calibrated-reference reconstructions passed.')
print('All checks synthetic. Absolute tolerance 1e-10.')
