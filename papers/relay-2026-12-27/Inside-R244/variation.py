"""Check the exact action identity and the weak phase derivative independently."""
import numpy as np
from scipy.integrate import solve_ivp,simpson
from echo import rhs,drive,duration,k,a
# Fixed printed schedule for the pair of quadratic laws. Never retuned below.
control=np.array([9.7623348,-5.8681090,15.0941952,-2.7518376,5.9037946])
def run(g,c):
    s=np.array([1.,1.,1.,1.,1.,.25,1.,0.,0.])
    Y=np.linspace(0,duration,4001)
    out=solve_ivp(rhs,(0,duration),s,t_eval=Y,rtol=2e-13,atol=1.e-16,
               args=(c,g,False),method="DOP853")
    assert out.success
    X,R,Z,H,J,G,C,q,p=out.y
    V=X*R*Z
    charge=V*(H-J)
    Q=V*(H+J)
    L=(q*k/X)**2
    strain=charge[-1]-charge[0]-simpson(a*V*(1/X**2-1/R**2)/C,x=Y)
    area=simpson(V*L/C,x=Y)
    assert abs(strain-g*area)<3e-13,(strain,g*area)
    mom=V[-1]*np.array([-(J+G)[-1],-(H+G)[-1],-(H+J)[-1],p[-1]])
    end=np.array([np.log(X[-1]),np.log(R[-1]),np.log(Z[-1]),q[-1]])
    lag=-H*J-H*G-J*G-a*(X**-2+R**-2)/2-.5/(X*R)+.5*C**2
    lag+=(p**2/(.5+.5/(X*R))-g*L)/2
    lag+=np.sin(q)*np.array([drive(y,c)[0] for y in Y])
    S=simpson(V*lag/C,x=Y)
    assert abs(S+Q[-1]-Q[0])<1e-12
    return np.r_[S,end],mom,area

def slope(fun,g,d):
    return (fun(g-2*d)-8*fun(g-d)+8*fun(g+d)-fun(g+2*d))/(12*d)
def full():
    for c in (control,np.array([2.,0.,0.,0.,0.])):
        for g in [.375,.425,.49]:
            end,mom,area=run(g,c)
            v=slope(lambda t:run(t,c)[0],g,.00075)
            paid=v[0]-np.dot(mom,v[1:])
            print('g %.3f  raw derivative % .6g  corrected % .6g  integral % .6g'%(g,v[0],paid,-area/2))
            assert abs(paid+area/2)<max(8e-11,1e-7*area),(paid,-area/2)
            assert abs(v[0]+area/2)>.1*area

# Four disjoint pieces of one clock schedule on a nonstationary blank.
# Use Y as the independent variable. No resetting between slots.
def weak():
    def blank(y,s):
        X,Z,H,G,C=s
        return np.array([X*H,Z*G,X**(-2)-H*(2*H+G),-G*(2*H+G),-C*(2*H+G)])/C
    tr=solve_ivp(blank,(0,duration),[1.,1.,1.,.25,1.],dense_output=True,rtol=1e-13,atol=1e-15,method='DOP853')
    assert tr.success
    width=duration/4
    gs=[.375,.5]
    def columns(slot,g):
        # initial displacement, initial momentum, then four basis drives
        def flow(t,x):
            X,Z,H,G,C=tr.sol(t)
            V=X*X*Z
            h=(1+1/X**2)/2
            u=t/width-slot
            w=(4*u*(1-u))**4
            force=w*np.array([0.,0.,1.,2*u-1,(2*u-1)**2,(2*u-1)**3])
            return np.r_[x[6:]/(V*h*C), V/C*(force-g*(k/X)**2*x[:6])]
        out=solve_ivp(flow,(slot*width,(slot+1)*width),np.eye(2,6).flatten(),
            method="DOP853",rtol=1.e-12,atol=1e-14)
        assert out.success
        return out.y[:,-1].reshape(2,6)
    blocks={g:[columns(i,g) for i in range(4)] for g in gs}
    def solve(slot):
        mat=[]; vec=[]
        for g in gs:
            b=blocks[g]
            x=b[slot-2][:,2]
            for i in range(slot-1,slot+1):x=b[i][:,:2]@x
            mat.extend(b[slot][:,2:])
            vec.extend(-x)
        return np.linalg.solve(mat,vec)
    A=solve(2);B=solve(3)
    def integrate(g,a,b):
        # Also evolve d q/dg, d P/dg, S, its derivative, and the stress integral.
        coeff=[np.array([1.,0.,0.,0.])]*2+[A,B]
        x=np.zeros(7)
        for slot in range(4):
            u0=slot*width
            def calc(t,x):
                X,Z,H,G,C=tr.sol(t)
                V=X*X*Z
                h=(1+1/X**2)/2
                u=(t-u0)/width
                f=(a if slot%2==0 else b)*(4*u*(1-u))**4*np.polynomial.polynomial.polyval(2*u-1,coeff[slot])
                J=V*f/C
                W=V*(k/X)**2/C
                T=V*h*C
                q,p,v,r=x[:4]
                return np.array([p/T,J-g*W*q,r/T,-W*(g*v+q),J*q/2,J*v/2,W*q*q])
            sol=solve_ivp(calc,(u0,u0+width),x,method='DOP853',rtol=3e-13,atol=1e-15)
            assert sol.success
            x=sol.y[:,-1]
        q,p,v,r,S,dS,I=x
        assert abs(2*dS+I-v*p+q*r)<1e-10
        return x
    for g in gs+[.44]:
        plus=integrate(g,1,1)
        minus=integrate(g,1,-1)
        diff=(plus-minus)/2
        print('g %.3f  residual %.2e  mixed phase %.8g  derivative %.8g  shear inference %.8g'%(
                g,max(abs(plus[:2])),diff[4],diff[5],-diff[6]/2))
        if g in gs:
            assert max(abs(plus[:2]))<1e-9 and max(abs(minus[:2]))<1e-9
            # Symplectic product at the end of the second slot
            m=blocks[g]
            v=m[1][:,:2]@m[0][:,2]
            w=m[1][:,2]
            assert abs(diff[4]-(v[0]*w[1]-v[1]*w[0]))<1e-10
            assert abs(diff[5]+diff[6]/2)<1e-10
        else:
            assert max(abs(plus[:2]))>1e-6 and abs(diff[5]+diff[6]/2)>1e-9
    print('Boundary terms checked on all six signed trajectories.')
if __name__=='__main__':
    full()
    weak()
