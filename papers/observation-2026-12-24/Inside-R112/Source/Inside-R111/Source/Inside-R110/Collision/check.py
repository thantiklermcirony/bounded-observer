"""Two incoming packets. NumPy only. No curvature term is fed into the PDE."""
import numpy as np
from numpy.polynomial.legendre import leggauss, legvander

k, T0, C, w, L = 4/3, 1., 2., .65, .8
a = np.sqrt(2*k/3)


def packet(t):
    z = t/w
    inside = (z>0) & (z<1)
    r = np.where(inside,z*(1-z),1.)
    y = np.where(inside,np.exp(4-1/r),0.)
    return y, y*(1-2*z)/(w*r*r)


def analytic(n):
    # Integrate the original signed source and the positive integrated form.
    x,wt = leggauss(n)
    t = w*(1+x)/2
    y,dy = packet(t)
    p = w*wt/2
    signed = np.outer(p*y*dy,p*y*dy)
    positive = np.outer(p*y*y,p*y*y)/4
    S = 2*(C+L)
    H = 2*C+t[:,None]+t[None,:]
    X = np.outer(L-t,L-t)
    out = np.zeros(2)
    for theta,b in zip((1+x)*np.pi/4,wt/2):
        s = np.sin(theta)**2
        D = H+s*X/S
        kernel = np.sqrt(2/D)
        mixed = kernel*(3*(1-s)+s*D/S)/(4*D**2)
        out += b*np.array([np.sum(signed*kernel),np.sum(positive*mixed)])
    return k*T0/np.sqrt(C+L)*out


def mesh(n):
    # Integral matrix for cardinal polynomials on two Gauss panels.
    x,wt = leggauss(n)
    P = legvander(x,n)
    J = np.zeros((n,n))
    J[:,0] = 1+x
    J[:,1:] = (P[:,2:]-P[:,:-2])/np.arange(3,2*n,2)
    Q = J @ ((P[:,:n].T*wt)*np.arange(1,2*n,2)[:,None]/2)
    r = (1+x)/2
    nodes = np.r_[w*r,w+(L-w)*r,L]
    I = np.zeros((2*n+1,2*n+1))
    I[:n,:n] = w*Q/2
    I[n:,:n] = w*wt/2
    I[n:2*n,n:2*n] = (L-w)*Q/2
    I[-1,n:2*n] = (L-w)*wt/2
    assert max(abs(I@nodes**4-nodes**5/5)) < 1.e-12
    return nodes,I


def incoming(sign,b,I):
    # Unit geodesic starting along the Y coordinate. b is signed speed.
    x,px,py = sign+0*b,0*b,np.exp(-sign/6)+0*b
    for _ in range(40):
        nx = sign+I@(b*px)
        npX = I@(b*x*x*np.exp(x**3/3)*py**2/2)
        npY = np.exp(-sign/6)-I@(b*x*x*px*py)
        err = max(np.max(abs(v)) for v in (nx-x,npX-px,npY-py))
        x,px,py = nx,npX,npY
        if err<2.e-15:
            break
    assert err<1.e-13
    assert max(abs(px**2+np.exp(x**3/3)*py**2-1))<2.e-10
    return x,b*px,b*py


def solve(grid,sign,lam):
    t,I = grid
    T = C+(t[:,None]+t[None,:])/2
    _,dy = packet(t)
    b = lam*dy
    baseX,vx,vy = incoming(sign,b,I)
    # Direction order is (chi, X, Y). X is the only fibre coordinate
    # entering the coefficients. Y is recovered by quadrature if needed.
    l = np.array([0*b,b,0*b])[:,:,None]
    r = np.array([0*b,vx,vy])[:,None,:]
    P,Q = l,r
    for step in range(45):
        chi = I@P[0]
        X = baseX + I@P[1]
        H = np.exp(X**3/3)
        cross = P[1]*Q[1]+H*P[2]*Q[2]
        src = np.array([
            -(P[0]+Q[0])/(4*T)-a*T0/(2*T)*np.exp(-a*chi)*cross,
            .5*X**2*H*P[2]*Q[2]+a/2*(P[0]*Q[1]+Q[0]*P[1]),
            -.5*X**2*(P[1]*Q[2]+P[2]*Q[1])+a/2*(P[0]*Q[2]+Q[0]*P[2])])
        newP,newQ = l+src@I.T,r+I@src
        err = max(np.max(abs(newP-P)),np.max(abs(newQ-Q)))
        P,Q = newP,newQ
        if err<3.e-16:
            break
    assert err<2.e-14
    assert np.max(abs(I@P+r@I.T-(Q@I.T+I@l)))<1.e-12
    def constraint(U,b0):
        return (k/a*U[0]+k*T*U[0]**2
                +k*T0*(np.exp(-a*chi)*(U[1]**2+H*U[2]**2)-b0**2))
    du,dv = constraint(P,b[:,None]),constraint(Q,b[None,:])
    assert np.max(abs(I@du-dv@I.T))<2.e-11
    db = I[-1]@dv[-1]
    # Fractional spacetime Ricci scalar shift in units of |Scal_in|.
    z = (-1,-1)
    t = T[z]
    p,q = 2*a*t*P[0][z],2*a*t*Q[0][z]
    offset = p+q+p*q+4*a*a*t*T0*np.exp(-a*chi[z])*cross[z]
    scala = -np.expm1(-2*db)-np.exp(-2*db)*offset
    return np.array([db,scala])


if __name__ == '__main__':
    predicted,positive = analytic(128)
    assert predicted>0 and abs(predicted-positive)<2.e-14
    assert max(abs(analytic(96)-predicted))<2.e-14
    print("T0=1, C=2, w=.65, u=v=.8. Expected Delta B / lambda^4")
    print("signed %.11g   positive %.11g"%(predicted,positive))
    print("PDE panels  |lambda|  forward         reversed        even average")
    for n in (72,96):
        grid = mesh(n)
        for lam in (.08,.04,.02):
            out,ric = np.array([(solve(grid,1,j*lam)-solve(grid,-1,j*lam))/lam**4
                                for j in (1,-1)]).T
            avg = sum(out)/2
            print("%10d    %.2f     %.8g  %.8g  %.8g"%(n,lam,*out,avg))
            assert min(out)>0 and min(ric)>0
            assert abs(avg/predicted-1)<10*lam**2
    print("Characteristic equations, both constraints, metric and Ricci scalar signs passed")
