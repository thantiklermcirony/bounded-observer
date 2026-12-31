"""R486. Conserved energy, complete small channels and exact transfer moments."""
from fractions import Fraction as Q
from itertools import product
import numpy as np


def blocks(t, phase=1, colour=1):
    """K[2*input + output] on a simple ladder, with phases on the output."""
    n = len(t)+1
    K = np.zeros((4,n,n),complex)
    K[0,0,0] = K[3,-1,-1] = 1
    for j,z in enumerate(t):
        K[3,j,j] = K[0,j+1,j+1] = np.sqrt(1-z)
        K[2,j+1,j] = np.sqrt(z)
        K[1,j,j+1] = -np.sqrt(z)
    K *= np.array([1,colour,1,colour])[:,None,None]
    K *= phase**np.arange(n)[None,:,None]
    U = np.block([[K[0],K[2]],[K[1],K[3]]])
    H = np.diag([*range(n),*range(1,n+1)])
    assert np.allclose(U.conj().T@U, np.eye(2*n))
    assert np.allclose(H@U,U@H)
    return K


def joint(K, start, n, cut=None):
    """Normalized joint Choi state of n retained ports with optional extra call."""
    rows = []
    for w in product(range(4), repeat=n):
        x = np.eye(len(K[0]),dtype=complex)[start]
        for i in range(n+1):
            if i == cut:
                x = (K@x)/np.sqrt(2)
            if i < n:
                x = x@K[w[i]].T
        rows.append(x.reshape(-1))
    R = np.array(rows)
    j = R@R.conj().T/(2**n)
    assert abs(np.trace(j)-1)<1e-11
    return j


def through(mixture, last):
    def read(n,cut):
        return sum(joint(K,start,n,cut) for K,start in mixture)/len(mixture)
    for n in range(1,last):
        ref = read(n,None)
        changed = False
        for cut in range(n+1):
            error = np.linalg.norm(ref-read(n,cut))
            assert error<1e-12 or error>1e-7
            changed |= error>1e-7
        assert changed == (n+1 == last)


def exceptional():
    # Two reflections, five site gradients, two output signs.
    boxes = []
    for flip,u,v in product(range(2),range(5),[1,-1]):
        t = [0.5]*4+[1.]
        if flip:
            t.reverse()
        boxes.append((blocks(t,np.exp(2j*np.pi*u/5),v),2+flip))
    through(boxes,4)
    print('20 disjoint six-site components, all retained Choi entries checked, first insertion difference 4.')


def uniform():
    base = blocks([1.])
    through([(base,0),(base,1)],3)
    for n in (7,8,9,10):
        K = blocks([0.5]*(n-1))
        r = (n-1)//2
        # Check the joint table through r observations by phase averaging.
        angles = np.exp(2j*np.pi*np.arange(2*r+1)/(2*r+1))
        w = np.array([np.sqrt(0.5)*np.array([1.,-1./z,z,1.]) for z in angles])
        a = w
        for i in range(1,r):
            a = np.einsum('ij,ik->ijk',a,w).reshape(len(w),-1)
        assert np.max(np.abs(a.T@a.conj()/(len(w)*2**r)-joint(K,r,r)))<1e-12
        # Insist on r−1 upward transfers. Adding a downward or upward forgotten
        # call exposes the top at the final probe only for the upward branch.
        start = n-1-r
        x = np.eye(n)[start]
        for _ in range(r-1):
            x = K[2]@x
        before = np.linalg.norm(K[2]@x)**2
        after = sum(np.linalg.norm(K[2]@k@x)**2/2 for k in K)
        assert abs((before-after)-2**(-r-2))<1e-12
    print('Two-site stationary channel first differs at 3. Homogeneous ladders 7 to 10 reach their bounds.')


def exact(t):
    n = len(t)+1
    u = [Q(0),*t,Q(0)]
    def step(f):
        return [x+u[j]*(f[j-1]-x)/2+u[j+1]*(f[(j+1)%n]-x)/2
                for j,x in enumerate(f)]
    def defect(f):
        return [a-b for a,b in zip(f,step(f))]
    def dot(f,g):
        return sum(a*b for a,b in zip(f,g))/n
    h = [Q(2*j+1-n,2) for j in range(n)]
    b = defect(h)
    q = sum(t)/n
    assert q == 2*dot(h,b)
    # Independently enumerate transfer covariances with and without one gap.
    # The first-step flow ending at j is (u[j]−u[j+1])/2 = b[j].
    incoming = [(u[j]-u[j+1])/2 for j in range(n)]
    outgoing = [-x for x in incoming]
    assert incoming == b
    delta = dot(incoming,step(outgoing))-dot(incoming,outgoing)
    assert delta == sum(t[j]*(b[j+1]-b[j])**2 for j in range(n-1))/(2*n)
    assert delta >= 18*q**3/(n*n-1)**2
    # Verify the no-transfer square identity for every initial site.
    f = [1-p for p in u[1:]]
    a = step([x*x for x in f])
    c = step(f)
    for j in range(n):
        d2 = u[j]*(f[j]-f[j-1])**2/2+u[j+1]*(f[j]-f[(j+1)%n])**2/2
        assert a[j]-2*f[j]*c[j]+f[j]**2 == d2
    return q,delta


def labels():
    for m in range(2,41):
        x = np.arange(m)
        energies = x/(2*m)
        assert len(set(energies)) == m and np.ptp(energies)<1
        X = np.exp(2j*np.pi*np.outer(x,x)/m)/np.sqrt(m)
        assert np.allclose(X.conj().T@X,np.eye(m))
        timer = np.stack([np.roll(np.eye(m)[-1],-j) for j in range(m)])
        assert np.all(timer[0,:-1]==0)
        assert np.array_equal(timer@timer.T,np.eye(m))
    print('39 narrow-band phase memories and 39 degenerate timers have perfectly readable labels.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    exceptional()
    uniform()
    labels()
    count = 0
    for n in range(2,7):
        for t in product([Q(0),Q(1,3),Q(1,2),Q(1)],repeat=n-1):
            exact(t)
            count += 1
    print(count,'rational profiles satisfy the square identity and stationary lower bound.')
    for n in range(2,51):
        t = [Q(j*(n-j),n*n//4) for j in range(1,n)]
        q,delta = exact(t)
        assert delta == 18*q**3/(n*n-1)**2
        if n in (2,6,7,10):
            print('N',n,'transfer',q,'insertion contrast',delta)
    print('Equality attained for all 49 sizes from 2 to 50.')
