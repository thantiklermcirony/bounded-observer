"""Time-order comparisons. Three independent marks and no duration readout."""
import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
from two_waits import I,X,Y,Z,close,simulate
from scipy.linalg import expm

def grid(start=0.,end=1.,n=32):
    x,w = leggauss(n)
    return start+(end-start)*(x+1)/2,w*(end-start)/2

def planar(a,rate,change):
    # Heisenberg rotation: X maps to cos(a*t) X + sin(a*t) Y.
    # The physical mark is at time change(u). Integrate first over one
    # quantile and then over the smaller quantile in the ordered pair.
    t,w = grid()
    s = t[:,None]*t
    weight = w[:,None]*t[:,None]*w
    angle = a*change(t)
    delta = angle[:,None]-a*change(s)
    A = 2-2*w@np.cos(angle)
    B = -2*w@((1-t)*np.sin(angle))-2*np.sum(weight*np.sin(delta))
    C = 2*np.sum(weight*(1-t[:,None])*np.cos(delta))
    assert C>0
    return A+B*rate+C*rate**2, -B/(2*C), A-B*B/(4*C)

def residual(a,rate,change):
    def one(t):
        def coord(u):
            return np.exp(1j*a*change(u))
        mean = quad(lambda u:coord(u).real,0,t)[0]+1j*quad(lambda u:coord(u).imag,0,t)[0]
        return abs(coord(t)-1-1j*rate*mean)**2
    return quad(one,0,1)[0]

def clocks():
    print("Physical angle rate 1.7, mark span 0.8 before any invisible periods.")
    a = 1.7
    fit = .8*a
    base = lambda u:.8*u
    shift = lambda u:.8*u+(2*np.pi/a)*(u>.37)
    altered = lambda u:.8*u**2
    phase = lambda u:.8*u+.11
    for name,change in [("uniform",base),("quadratic",altered),
                        ("delayed",phase),("one skipped period",shift)]:
        score,best,value = planar(a,fit,change)
        if change is shift:
            close([score,best,value],planar(a,fit,base))
        else:
            for rate in (-1.,0.,best,fit):
                close(planar(a,rate,change)[0],residual(a,rate,change))
        if change in [base,shift]:
            close([best,value],[fit,0])
        else:
            assert value>1e-4
        print("%-20s best %.7f, minimum %.8f"%(name,best,max(value,0.)))
    # The period invisible to the first sign is visible using a second frequency.
    a2 = a*np.sqrt(2)
    assert abs(np.exp(1j*a2*(shift(.5)-base(.5)))-1)>1
    print("A second incommensurate turn detects the gap in the first clock.")

def forecast():
    def acting(T,A):
        return (T@A.ravel()).reshape(A.shape)
    def energy(rho,A):
        return np.trace(rho@A.conj().T@A).real
    def motion(H):
        return 1j*(np.kron(H,I)-np.kron(I,H.T))
    rng = np.random.default_rng(502)
    trials = 0
    for _ in range(25):
        rho = (I+.87*Y)/2
        h = sum(c*P for c,P in zip(rng.normal(size=3),[X,Y,Z]))
        for strength in [.001,.1,1.]:
            K = h+strength*X
            j = strength*(X+1j*Y)/2
            R,w = simulate(h,[j],1.,rho)
            B = motion(K)
            Q = np.eye(4)
            L = Q-np.linalg.inv(R)
            E = R@(Q-B)-Q
            cost = 0
            for A in [X,Y,Z]:
                D = acting(B,A)
                V = acting(R,A-D)
                c = 2*(1-np.trace(rho@A@V).real-np.trace(w@D@V).real)
                close(c,energy(rho,V-A)+energy(w,V-A)+energy(w,j@V-V@j))
                cost += c
            width = np.ptp(np.linalg.eigvalsh(K))
            for t in [.001,.1,.7,1.5,3.]:
                phi = expm(t*L)
                beta = expm(t*B)
                evolved = (phi.conj().T@w.ravel()).reshape(2,2)
                assert np.linalg.eigvalsh(np.exp(t)*w-evolved).min()>-1e-10
                bound = np.sqrt(cost)*(1+np.exp(t/2)+2*np.hypot(1,width)*np.expm1(t/2))
                for A in [X,Y,Z,(X+Y+Z)/np.sqrt(3)]:
                    assert energy(w,acting(phi-beta,A))<=bound**2+1e-9
                    trials += 1
            close(L@(Q+E)-(Q+E)@B,E@(Q-B))
    print(trials,"nonstationary forecast bounds passed.")
    print(" tilt denominator    score          derivative norm")
    for m in (10,100,1000):
        h = (m*m/2)*(X/m+np.sqrt(1-1/m**2)*Z)
        L = motion(h)
        R = np.linalg.inv(np.eye(4)-L)
        c = 2*(1-np.trace(I/2@Z@acting(R,Z)).real)
        d = np.sqrt(energy(I/2,acting(L,Z)))
        close(c,2*m*m/(1+m**4))
        close(d,float(m))
        print("%9d         %.9f      %.1f"%(m,c,d))
    print("A shrinking single-sign score can coexist with a diverging derivative.")

if __name__=="__main__":
    clocks()
    forecast()
