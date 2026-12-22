"""Separate finite-strip check. Equation (1) in Transfer.md. NumPy only."""
import math
import numpy as np
pi=math.pi
delta=pi/8
beta=pi/16
a=(1+math.sqrt(.5))/2
lam=np.array([math.sqrt(2*a),math.sqrt(2*(1-a))])
def solve(pairs,query,two,n=64,nr=32):
    scale=lam if two else np.array([1.,1.])
    delta_i=delta*np.array([1,-3 if two else 1])
    r=np.linspace(0,1e-4,nr+1)
    dr=r[1]
    # Smooth plateau with the rising ramp before r=w/3.
    u=3*np.minimum(r,r[-1]-r)/r[-1]
    phi=np.ones_like(r)
    j=(u>0)&(u<1)
    phi[j]=1/(1+np.exp(1/u[j]-1/(1-u[j])))
    phi[u<=0]=0
    p=np.zeros((nr+1,2,3))
    p[:,:,0]=phi[:,None]*scale
    s=0.
    # Integrate the radial ODE and advance the travelling record in s.
    def deriv(s,p,q0):
        h=math.exp(-s/2)
        t1=(1+r*h*h/2)
        q=np.empty_like(p)
        q[0]=q0
        # Fixed point for the composite trapezoid in r (a narrow strip).
        q[:]=q0
        for it in range(4):
            f=np.cross(q,p)*h+(2*h*p-h*h*q)/(4*t1[:,None,None])
            q[1:]=q0+dr/2*np.cumsum(f[:-1]+f[1:],axis=0)
        dp=np.cross(q,p)+(r[:,None,None]*h*h*p+h*q)/(4*t1[:,None,None])
        return dp,q
    def step(ds,q0,qh,q1):
        nonlocal p,s
        k=deriv(s,p,q0)[0]
        l=deriv(s+ds/2,p+ds*k/2,qh)[0]
        m=deriv(s+ds/2,p+ds*l/2,qh)[0]
        o=deriv(s+ds,p+ds*m,q1)[0]
        p+=ds*(k+2*l+2*m+o)/6
        s+=ds
    zero=np.zeros((2,3))
    for _ in range(n):step(14/n,zero,zero,zero)
    def turn(axis,areas,read=False):
        unit=zero.copy()
        ell=2*max(abs(areas))
        unit[:,axis]=areas/ell
        def pulse(j):
            return (1-math.cos(2*pi*j/n))*unit
        for j in range(n):
            step(ell/n,pulse(j),pulse(j+.5),pulse(j+1))
            if read and j+1==n//2:
                q=deriv(s,p,pulse(j+1))[1][nr//2]
                v=p[nr//2]
                score=np.sum(q*v)/np.linalg.norm(q)/np.linalg.norm(v)
                return score
    fixed=pi/2*np.ones(2)
    for x,y in pairs:
        turn(0,x*fixed)
        turn(2,beta*scale)
        turn(2,-beta*scale)
        turn(1,-y*delta_i)
        turn(0,-x*fixed)
    turn(0,query*fixed)
    return turn(2,beta*scale,True)
if __name__=='__main__':
    assert __debug__
    print('block_count S ideal coarse fine')
    for two in (False,True):
        for s in (-4,-2,0,2,4):
            pairs=[(x,x*(1 if i<(4+s)//2 else -1)) for i,x in enumerate((1,-1,1,-1))]
            ideal=s/4 if two else math.sin(pi*s/8)
            coarse=solve(pairs,1,two,24,16)
            fine=solve(pairs,1,two,48,32)
            print(1+int(two),s,*['%.9f'%v for v in (ideal,coarse,fine)],flush=True)
            assert abs(fine-ideal)<.005 and abs(fine-coarse)<.00001
    print('All numerical comparisons passed.')
