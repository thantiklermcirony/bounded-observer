"""R226, trajectory reconstruction. Synthetic checks, NumPy only."""
from itertools import combinations
from fractions import Fraction
from math import sqrt, ceil
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def close(x,y):
    assert np.max(np.abs(x-y)) < 2e-10


def launches(n,tau=.5):
    r = (n+1)//2
    E = np.eye(n)
    rays = list(E)
    for i,j in combinations(range(n),2):
        # Members of the same colour point from the even index to the odd.
        # Two colours i,j cycle through i_even, j_even, i_odd, j_odd.
        if i//2 != j//2 and i%2 != j%2:
            i,j = j,i
        rays.append(E[i]+tau*E[j])
    for a in range(r):
        rays.append(1.+(np.arange(n)//2==a))
    # A concrete independent future basis. These are its coefficients.
    B = np.eye(n)
    B[0] = 2.
    for x in rays:
        v = B@x
        assert v[0]>np.linalg.norm(v[1:])
    return np.array(rays)


def table(n,rays):
    # Independent entries of symmetric S after fixing S^i_ii=0.
    columns = [(a,b,c) for a in range(n) for b in range(n)
               for c in range(b,n) if not (a==b==c)]
    a,b,c = np.array(columns).T
    rows = []
    for v in rays:
        pivot = np.argmax(v)
        shape = v[b]*v[c]*(1+(b!=c))
        for j in range(n):
            if j!=pivot:
                rows.append(shape*(v[pivot]*(a==j)-v[j]*(a==pivot)))
    return np.array(rows)


def exact_rank(L):
    # Rational elimination. Entries are dyadic with denominator at most 8.
    M = [[Fraction(int(round(8*x))) for x in row] for row in L]
    close(8*L,np.array(M,dtype=float))
    rank = 0
    for j in range(L.shape[1]):
        for i in range(rank,len(M)):
            if M[i][j]:
                break
        else:
            continue
        M[i], M[rank] = M[rank], M[i]
        for i in range(rank+1,len(M)):
            if M[i][j]:
                q = M[i][j]/M[rank][j]
                M[i] = [x-q*y for x,y in zip(M[i],M[rank])]
        rank += 1
    return rank


def directions():
    for n in range(3,9):
        rays = launches(n)
        L = table(n,rays)
        d = n*(n-1)*(n+2)//2
        assert len(rays)==ceil(n*(n+2)/2)
        assert np.linalg.matrix_rank(L)==d
        assert np.linalg.matrix_rank(table(n,rays[:-1])) < d
        if n==4:
            assert exact_rank(L)==36
            for j in range(len(rays)):
                assert np.linalg.matrix_rank(table(n,np.delete(rays,j,axis=0)))==33
            # Setting tau=1 loses rank on these same colours.
            bad = exact_rank(table(n,launches(n,1.)))
            assert bad<36
            print("Four dimensions, exact rank 36. Equal pair weights give",bad)
        print("n=%d   paths=%d   shape rank=%d"%(n,len(rays),d))


def force():
    H = np.diag([1.,-1.,-1.,-1.])
    E = np.eye(4)
    e,r = E[:2]
    rng = np.random.default_rng(226)
    J = rng.normal(size=(4,4))
    Z = H@(J-J.T)
    B = np.array([.35,-.72,.46,-.13])
    def acc(u,B,Z):
        return B-(B@H@u)*u+Z@u
    for speed in (.05,1/sqrt(3),.82,.96):
        c = 1/sqrt(1-speed**2)
        z = c*speed
        u = np.array([e,c*e+z*r,c*e-z*r])
        t = np.array([r,c*r+z*e,c*r-z*e])
        A = np.array([acc(v,B,Z) for v in u])
        ell = -np.sum(t*(A@H),axis=1)
        rec = np.r_[(ell[2]-ell[1])/(2*z),
                    (np.mean(ell[1:])-ell[0])/(c-1),
                    (c*A[0,2:]-np.mean(A[1:,2:],axis=0))/(c-1)]
        close(rec,B)
        for i in range(3):
            w = u[i,1:]/u[i,0]
            chart = (A[i,1:]-w*A[i,0])/u[i,0]**2
            close(ell[i],u[i,0]**3*chart[0])
            close(A[i,2:],u[i,0]**2*chart[1:])
        # Identical answers to two launches for a changed gradient and force.
        b = E[2]
        alpha = e/c
        change = -np.outer(b,alpha)+np.outer(H@alpha,H@b)
        close(H@change+change.T@H,np.zeros((4,4)))
        for v in u[1:]:
            close(acc(v,B+b,Z+change),acc(v,B,Z))
        assert np.linalg.norm(acc(e,B+b,Z+change)-A[0])>1e-4
    # Recover the entire gradient and force from independent directions.
    U = np.eye(4)
    U[:,0]=[1.,sqrt(2),sqrt(2),sqrt(2)]
    A = np.array([acc(v,B,Z) for v in U])
    pair = np.zeros((4,4))
    for i,j in combinations(range(4),2):
        pair[i,j] = pair[j,i] = (A[i]@H@U[j]+A[j]@H@U[i])/(1-U[i]@H@U[j])
    b0 = (pair[0,1]+pair[0,2]-pair[1,2])/2
    b = np.r_[b0,pair[0,1:]-b0]
    rec = np.linalg.solve(U@H,b)
    close(rec,B)
    close(np.linalg.solve(U,A-rec+b[:,None]*U).T,Z)
    print("Three coplanar directions isolate the gradient. Four recover the force.")


def aperture():
    g = 2/(3*sqrt(3))
    M = 1.
    for delta in (1e-6,1e-9,1e-12):
        l = (24*delta/M)**.25
        H = M*l*l/6
        close(2*delta/l**2+M*l*l/12,H)
        k = 1/(1+12*H*l/g+56*H**3/(M*g*g))
        t = np.linspace(-l,l,4001)
        dt = t[1]-t[0]
        chi = k*(H*t-M*t**3/6)/g
        chi1 = k*(H-M*t**2/2)/g
        chi2 = -k*M*t/g
        chi3 = -k*M/g
        worst = 0.
        for b in (.01,.2,1/sqrt(3),.9,.999):
            speeds=[]
            for sign in (-1.,1.):
                v = b/np.sqrt(b*b+(1-b*b)*np.exp(2*sign*chi))
                R1 = -v*(1-v*v)
                R2 = (3*v*v-1)*R1
                R3 = 6*v*R1**2+(3*v*v-1)*R2
                fourth = sign*R3*chi1**3+3*R2*chi1*chi2+sign*R1*chi3
                assert max(abs(fourth))<=M
                speeds.append(v)
            dv = speeds[0]-speeds[1]
            x = np.r_[0.,np.cumsum((dv[1:]+dv[:-1])*dt/2)]
            gap = max(abs(x-x[len(t)//2]))/(2*delta)
            assert gap<=1.
            worst=max(worst,gap)
        print("position error %.1g   lower/upper %.7f   sampled gap/(2 delta) %.7f"%
              (delta,k,worst))


def loops_and_waves():
    # A four-edge circuit with one inconsistent return.
    values = np.array([.15,.2,-.1,-.12])
    units = np.array([.01,.02,.01,.025])
    radius = sum(values)/sum(units)
    close(radius,2.)
    phi = np.r_[0.,np.cumsum(values-radius*units)[:-1]]
    close(max(abs(np.roll(phi,-1)-phi-values)/units),radius)
    print("Four-edge minimum common error enlargement",round(radius,7))
    roots = [-4.,-5.,-6.]
    D = np.diag([1.,2.])
    gradients = [0.]
    for r in roots:
        B0 = 1/(-2-r)
        gradients.append(B0)
        coeff = np.linalg.solve(D,[1.,2*B0])
        for R in np.linspace(-2.9,-1.1,30):
            close(coeff@[1.,2+R],(R-r)/(-2-r))
    close(min(np.diff(sorted(gradients))),1/12)
    close(2/(3*sqrt(3))/24,1/(36*sqrt(3)))
    print("Wave gradients",gradients,"distinct below acceleration error",1/(36*sqrt(3)))


if __name__=="__main__":
    directions()
    force()
    aperture()
    loops_and_waves()
    print("All trajectory checks passed.")
