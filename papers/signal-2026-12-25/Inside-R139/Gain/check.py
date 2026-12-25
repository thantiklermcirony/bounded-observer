"""Critical two-speed envelope. No continuum data from outside this package."""
import numpy as np
from math import pi, sqrt

def bound(T):
    return max(0.,(T*T/2-T/4-1-2*pi)/(2*pi*sqrt((T+2)*(4*T+9))))

def gate(x):
    # C^3 smoothstep
    s=np.clip(x,0,1)
    return s**4*(35+s*(-84+s*(70-20*s)))

def packets(X,T):
    f=gate(X+1)*gate(T+1-X)
    g=gate(X+2)*gate(4*T/3+1-X)
    return f/np.linalg.norm(f),g/np.linalg.norm(g)

def run(T,n=24,rho=.5):
    # Canonical envelopes A and sqrt(3) B. T integer. X grid step 1/(3n).
    # Zero exterior at each step. All characteristics fit within this grid.
    b=int((7*T/3+6)*3*n)
    X=np.arange(-b,b+1)/(3*n)
    f,q=packets(X,T)
    p=q*0
    z=rho/(sqrt(3)*n*np.cosh(X))
    c,s=np.cosh(z),np.sinh(z)
    for i in range(T*n):
        if i==0:
            p,q=np.sinh(z/2)*q,np.cosh(z/2)*q
        p[3:]=p[:-3]
        p[:3]=0
        q[:-1]=q[1:]
        q[-1]=0
        if i==T*n-1:
            c,s=np.cosh(z/2),np.sinh(z/2)
        p,q=c*p+s*q,c*q+s*p
    return f@p,q@q-p@p

if __name__=='__main__':
    print('T  lower beta   critical n=24   critical n=36  lower occupation  g=1/16 control')
    for T in (4,8,12,16,24,40,64):
        a,e=run(T)
        b,h=run(T,n=36)
        c,j=run(T,rho=.25)
        assert max(abs(v-1) for v in [e,h,j])<1e-9
        assert abs(a-b)<.0003 and b>=bound(T) and c<b
        if T>=12:assert bound(T)>=T/40
        print('%2d    %.6f     %.6f        %.6f     %.6f          %.6f'%(T,bound(T),a,b,b*b,c))
