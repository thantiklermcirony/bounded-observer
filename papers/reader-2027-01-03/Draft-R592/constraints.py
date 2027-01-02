"""R592. Exact directional ranks over F_1009 and finite consistency checks.
Python 3.11 + numpy. No inputs, disk writes, or random samples.
"""
from itertools import combinations, combinations_with_replacement
from math import sqrt
import numpy as np

def rank(mat):
    p = 1009
    assert all(p % d for d in range(2, 32))
    a = np.asarray(mat, dtype=np.int64) % p
    i = 0
    for c in range(a.shape[1]):
        ix = np.flatnonzero(a[i:, c])
        if len(ix):
            k = i + ix[0]
            a[[k, i]] = a[[i, k]]
            a[i] = a[i] * pow(int(a[i, c]), -1, p) % p
            a[i+1:] = (a[i+1:] - a[i+1:, c:c+1]*a[i]) % p
            i += 1
    return i

def sym(n):
    for i,j in combinations_with_replacement(range(n), 2):
        a = np.zeros((n,n), dtype=np.int64)
        a[i,j] = a[j,i] = 1
        yield a

def check_directions():
    # 6-by-6 symmetric bivector entries minus one Bianchi coordinate.
    pairs = list(combinations(range(4), 2))
    coords = [ij for ij in combinations_with_replacement(range(6), 2) if ij != (2,3)]
    stress = list(sym(4))[1:]
    g = np.diag([1,-1,-1,-1])
    for y in stress:
        y[0,0] = np.trace(y)
        assert np.trace(g@y) == 0
    normals = [(0,0,0), (1,1,-1), (-1,0,2), (0,1,2), (2,-1,1),
               (1,-1,1), (-2,-1,-1), (1,1,0), (1,0,1), (0,1,1)]
    allrows, curvature = [], []
    ranks = []
    for v in normals:
        d = np.array((5,)+v, dtype=np.int64)
        assert d @ g @ d > 0
        # d wedge y(d-sharp) vanishes iff these three components vanish.
        col = np.array([y@g@d for y in stress]).T
        test = d[0]*col[1:] - d[1:,None]*col[:1]
        assert rank(test)==3
        # Pairs d wedge e_i for three spatial covectors e_i.
        z = np.array([(d[i]*np.eye(4,dtype=int)[j] - d[j]*np.eye(4,dtype=int)[i])[1:]
                      for i,j in pairs])
        b = []
        for h in sym(3):
            r = z@h@z.T
            assert r[0,5]-r[1,4]+r[2,3]==0
            b.append([r[a] for a in coords])
        assert rank(b)==6
        curvature.extend(b)
        allrows.extend(np.kron(test,b))
        ranks.append(rank(allrows))
    print("timelike directions (5, v) with v =", normals)
    print("cumulative ranks mod 1009", ranks, "from", np.shape(allrows))
    assert ranks[-1]==170 and rank(curvature)==20
    print("curvature span rank 20 mod 1009 from", np.shape(curvature))

def check_slice():
    gradK = []
    for i in range(3):
        for a in sym(3):
            jet = np.zeros((3,3,3),dtype=np.int64)
            jet[:,i,:] = a
            C = jet - jet.swapaxes(1,2)
            assert not (C+C.transpose(1,2,0)+C.transpose(2,0,1)).any()
            rec = C + C.transpose(2,1,0)
            assert np.array_equal(rec-rec.swapaxes(1,2), 3*C)
            gradK.append(C.flatten())
    assert rank(gradK)==8
    dS = [(m-np.trace(m)*np.eye(3,dtype=int)).flatten() for m in sym(3)]
    assert rank(dS)==6
    print("Codazzi rank 8, spatial stress rank 6, explicit right inverse verified")

def check_compensation():
    # h = I at the sample point. Four nonorthogonal fields and two probes.
    E = np.array([[1.,-1,0,1],[0,1,1,0],[1,0,0,0]])
    P = np.array([2.,0,-1,2])
    nu = np.array([0.,1,-1,1])/sqrt(3.)
    assert np.allclose(E@nu,0) and nu@P > 0
    M, J, kinetic = E@E.T, E@P, P@P
    f = np.array([2., -1])
    b = np.array([1., -2])
    Z = np.array([[1.,3],[-2,0],[3,1]])
    mx = 0.
    for s in [0., .005, .01, .02]:
        for t in [0., .003, .04]:
            w = np.array([s,t])
            u,v,U = w*f,w*b,Z*w
            dj = U@v
            L = u@u + v@v + np.sum(U*U)
            proj = E.T@np.linalg.solve(M,J-dj)
            p = proj + sqrt(kinetic-L-proj@proj)*nu
            defects = [np.linalg.norm(E@p+dj-J), abs(p@p+L-kinetic)]
            delta = U@U.T + .5*(p@p-kinetic+v@v-np.sum(U*U)-u@u)*np.eye(3)
            defects.append(np.linalg.norm(delta-(U@U.T-(np.sum(U*U)+u@u)*np.eye(3))))
            mx=max(mx,*defects)
    assert mx<1e-12
    print("12 two-probe preparations, energy/momentum/stress residuals < 1e-12")

def FLRW(y):
    a,H,A,D,B,U = y
    rho = (D**2+U**2+A**2+B**2+3*(A/a)**2)/2
    p = (D**2+U**2-A**2-B**2-(A/a)**2)/2
    return np.array([a*H, a**-2-(rho+p)/2, D, -3*H*D-(1+3/a**2)*A, U,
                     -3*H*U-B]), 3*(H**2+a**-2)-rho

def check_sphere():
    print("S3 homogeneous development to t=0.1, RK4 with 256 steps")
    for s2 in (0.,.5,1.,1.5):
        y=np.array([1.,0.,1.,sqrt(2-s2),sqrt(s2),0.])
        acc=FLRW(y)[0][1]
        assert abs(acc-(s2-1)/2)<1e-14
        dt=.1/256
        err=0.
        for i in range(256):
            k1=FLRW(y)[0]
            k2=FLRW(y+.5*dt*k1)[0]
            k3=FLRW(y+.5*dt*k2)[0]
            k4=FLRW(y+dt*k3)[0]
            y+=dt/6*(k1+2*k2+2*k3+k4)
            err=max(err,abs(FLRW(y)[1]))
        assert err<1e-11
        print(f"s^2={s2:.1f}  a''(0)={acc:+.6f}  a(0.1)={y[0]:.9f}  constraint residual < 1e-11")

if __name__ == "__main__":
    check_directions()
    check_slice()
    check_compensation()
    check_sphere()
