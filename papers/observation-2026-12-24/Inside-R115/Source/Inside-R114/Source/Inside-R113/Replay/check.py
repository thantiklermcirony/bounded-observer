"""R113 proper-time replay. Float64 checks with NumPy and SciPy, no input data."""
from math import comb, log
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq

if not __debug__:
    raise RuntimeError("Enable assertions")

weights = np.array([comb(12,6+n)*(2 if n else 1)/4096 for n in range(7)])
freq2 = (np.arange(7)*10.)**2
H0, h0, nu = 607/1920, 1/12, .1
w1, w2 = .05, .115
mu, load, noise = .001, 1/4096, 1.e-10


def initial(xi):
    y = np.zeros(24,dtype=np.result_type(xi,float))
    y[3:8] = (H0,h0,h0+xi,log(3),np.sqrt(1/36-(nu**2+mu)/3+4*(H0+h0)*xi/3))
    y[15:22] = nu*np.sqrt(weights)
    return y


def material(s,phase,B):
    # Smooth continuation of each branch, stopped at the true event.
    t1 = 1-s/w1 if phase==0 else 0.
    t2 = 1-s/w2 if phase<=1 else 0.
    f1,f2 = t1*t1,t2*t2
    energy = mu*(1+B*(f1+f2-2))
    derivative = -2*mu*B*(t1/w1+t2/w2)
    return energy,derivative,f1,f2


def rhs(phase,eta,B):
    def f(t,y):
        la,lb,lc,h,i,j,phi,P = y[:8]
        x,v = y[8:15],y[15:22]
        s = la+lb+lc
        V = 6*np.exp(s)
        a2 = .25*np.exp(-2*la)
        k2 = freq2*np.exp(-2*lb)/3
        F = np.exp(-phi)
        # Ordinary dot products, without conjugation for complex steps.
        K,W = v@v,x@(k2*x)
        D = eta*a2*W
        dD = 2*eta*a2*(x@(k2*v)-(h+i)*W)
        theta = h+i+j
        E,dE,f1,f2 = material(s,phase,B)
        common = .75*(E+dE)/V
        Y2 = 1/(96*(F*V)**2)
        out = np.empty_like(y)
        out[:6] = (h,i,j,
                   1.5*a2*(.2+F/96)+common-theta*h,
                   1.5*F*W+common-theta*i,
                   1.5*D*P*P+common-theta*j)
        out[6] = P
        out[7] = -theta*P-(P*dD+.5*F*(Y2+K-a2/96-W))/(1+D)
        out[8:15] = v
        out[15:22] = (P-theta)*v-(1-eta*P**2*a2/F)*k2*x
        out[22:24] = (f1,f2)
        return out
    return f


def solve(eta,xi,B=load,stops=None,check=False,cap=.006):
    # Proper time is the only independent variable.
    y = initial(xi).astype(np.result_type(xi,eta,B,float))
    t = 0.
    times = []
    trajectory = []
    for phase,mark in enumerate((w1,w2)):
        def crossed(t,y):
            return sum(y[:3])-mark
        crossed.terminal=True
        crossed.direction=1
        obj = solve_ivp(rhs(phase,eta,B),(t,.4 if stops is None else stops[phase]),y,
                        method='DOP853',events=crossed if stops is None else None,
                        dense_output=check,rtol=4.e-14,atol=2.e-16,max_step=cap)
        assert obj.success
        t,y = obj.t[-1],obj.y[:,-1]
        if stops is None:
            assert obj.status==1 and abs(sum(y[:3])-mark)<2.e-15
        times.append(t)
        if check:
            trajectory.append(obj)
    if check:
        # Watch both channels stay fixed under continued expansion.
        tail=solve_ivp(rhs(2,eta,B),(t,.32),y,method='DOP853',dense_output=True,
                       rtol=4.e-14,atol=2.e-16,max_step=cap)
        assert tail.success and t<.32 and np.all(tail.y[-2:]==y[-2:,None])
        trajectory.append(tail)
        audit(eta,B,trajectory)
    return y[22:24],np.array(times)


def audit(eta,B,trajectory):
    acc = np.zeros(2)
    for phase,obj in enumerate(trajectory):
        lo,hi = obj.t[0],obj.t[-1]
        samples = np.linspace(lo,hi,101)
        y = obj.sol(samples)
        la,lb,lc,h,i,j,phi,P = y[:8]
        s = la+lb+lc
        a2,F,V = .25*np.exp(-2*la),np.exp(-phi),6*np.exp(s)
        K = np.sum(y[15:22]**2,axis=0)
        W = freq2@(y[8:15]**2)*np.exp(-2*lb)/3
        E,dE,_,_ = material(s,phase,B)
        rho = .5*((1+eta*a2*W)*P**2+F*(K+W+1/(96*(V*F)**2)+a2/96)+a2/5)+E/V
        assert np.all(h+i+j>0) and np.all(-dE<E)
        assert max(abs(h*i+i*j+h*j-1.5*rho))<1.e-12
        for n,width in enumerate((w1,w2)):
            acc[n]+=quad(lambda t:max(1-sum(obj.sol(t)[:3])/width,0.)**2,
                         lo,hi,epsabs=1.e-14,epsrel=1.e-13)[0]
    assert max(abs(acc-trajectory[-1].y[-2:,-1]))<2.e-14


def jacobian(eta,xi,B=load,stops=None):
    if stops is None:
        stops=solve(eta,xi,B)[1]
    h=1.e-16
    return np.column_stack([solve(eta+u*h*1j,xi+v*h*1j,B,stops)[0].imag/h
                            for u,v in [(1,0),(0,1)]])


def fit(target,B):
    p=np.array([5.,0.])
    for step in range(4):
        j,t=solve(*p,B)
        p-=np.linalg.solve(jacobian(*p,B,stops=t),j-target)
        assert 0<p[0]<12 and abs(p[1])<5.e-5
    assert max(abs(solve(*p,B,cap=.0025)[0]-target))<1.e-13
    return p


def main():
    print("Loaded clock, xi=0")
    print("eta        t1              t2             J1                J2")
    grid=[]
    for eta in (0.,3.,6.,9.,12.):
        for xi in (-5.e-5,0.,5.e-5):
            J,t=solve(eta,xi,check=True)
            M=jacobian(eta,xi,stops=t)
            grid.append([*M.ravel(),np.linalg.det(M)])
            if xi==0:
                print(f"{eta:2.0f}  {t[0]:.12f}  {t[1]:.12f}  {J[0]:.15f} {J[1]:.15f}")
                if 0<eta<12:
                    ref=np.column_stack([(solve(eta+u,v)[0]-solve(eta-u,-v)[0])/(2*(u+v))
                                         for u,v in [(.01,0),(0,1.e-6)]])
                    assert np.max(np.abs(M/ref-1))<1.e-5
            fine,ft=solve(eta,xi,cap=.0025)
            assert max(abs(fine-J))<2.e-14 and max(abs(ft-t))<2.e-13
    print("15 launches, expansion, frozen registers, constraint, quadrature and step check passed")
    print("Complex steps compared with central differences at eta 3,6,9 and xi 0")
    print("Sample minima and maxima")
    for key,col in zip(("J1_eta","J1_xi","J2_eta","J2_xi","det"),np.asarray(grid).T):
        print(f"{key:6} {min(col):.7e} {max(col):.7e}")
        assert max(col)<0

    target=solve(12.,0.)[0]
    twin=brentq(lambda x: solve(0.,x)[0][1]-target[1],0.,5.e-5,xtol=1.e-15)
    gap=solve(0.,twin,cap=.0025)[0]-target
    assert abs(gap[1])<2.e-14 and gap[0]<-1.e-6
    print(f"Late fit to (12,0) with eta=0, xi={twin:.13f}, early difference {gap[0]:.8e}")

    truth,t=solve(6.,0.)
    passive=solve(6.,0.,0.,check=True)[0]
    bias=(truth-passive)/noise
    print("Loaded minus dust at (6,0) in units of 1e-10",*(f"{e:.3f}" for e in bias))
    assert bias[0]>80 and bias[1]>340
    # Direction of the constant-readout curve for fractional calibration b=B/load.
    z=solve(6.,0.,load*(1+1.e-16j),stops=t)[0].imag/1.e-16
    response=-np.linalg.solve(jacobian(6.,0.,stops=t),z)
    print("Local change in eta,xi per unit b at b=1",*(f"{e:.7e}" for e in response))
    print("Synthetic fits to loaded (6,0), offsets in units of 1e-10")
    print("offsets      loaded eta    loaded xi         dust eta       dust xi")
    for pair in [(0,0),(1,-1),(-1,1),(1,1),(-1,-1)]:
        target=truth+noise*np.asarray(pair)
        a,x=fit(target,load)
        b,y=fit(target,0.)
        assert abs(a-6)<.0016 and abs(x)<1.7e-9
        assert 5.92<b<5.94 and -1.1e-7<y<-1.e-7
        print(f"{str(pair):9}   {a:.7f}    {round(x,12) or 0.: .12f}   {b:.7f}   {y: .12f}")

    print("Witness with a loaded nonzero coupling and a dust zero coupling")
    a=solve(.07593,0.,check=True)[0]
    b=solve(0.,-.00000010374,0.,check=True)[0]
    print("Loaded",*(f"{e:.15f}" for e in a))
    print("Dust  ",*(f"{e:.15f}" for e in b))
    target=np.array([.03481088736,.08094212038])
    for c in (a,b,solve(.07593,0.,cap=.0025)[0],solve(0.,-.00000010374,0.,cap=.0025)[0]):
        assert max(abs(c-target))<.04*noise
    assert max(abs(a-b))<.002*noise
    print("Both fit (0.03481088736,0.08094212038) with residuals below 4e-12")
    print("PASS")


if __name__=="__main__":
    main()
