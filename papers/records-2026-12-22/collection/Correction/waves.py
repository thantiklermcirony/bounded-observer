"""Optional nonlinear cross-check of Levels.md. Numerical convergence, no error certificate."""
import numpy as np
from numba import njit
import math

# Fourth-order centered differences, classical RK4. Domain [-20,20), dt=dx/4.
# SU(2) currents A=J_t, B=J_x represented by Pauli vectors (A,B).
@njit
def rhs(y,z,t,n):
    N=len(y)
    for i in range(N):
        im1,im2=i-1,i-2
        ip1=i+1 if i+1<N else 0
        ip2=i+2 if i+2<N else i+2-N
        for l in range(3):
            a=(l+1)%3
            b=(l+2)%3
            k=l+3
            z[i,l]=(8*(y[ip1,k]-y[im1,k])+y[im2,k]-y[ip2,k])*(n/12.)-y[i,l]/t
            z[i,k]=(8*(y[ip1,l]-y[im1,l])+y[im2,l]-y[ip2,l])*(n/12.)+2*(y[i,a]*y[i,b+3]-y[i,b]*y[i,a+3])
@njit
def add(y,z,x,scale):
    for i in range(len(y)):
        for j in range(6):
            x[i,j]=y[i,j]+scale*z[i,j]
@njit
def evolve(y,n):
    step=1./(4*n)
    z=np.empty_like(y)
    ks=np.empty((4,len(y),6))
    a,b,c,d=ks[0],ks[1],ks[2],ks[3]
    center=len(y)//2
    track=np.zeros((4,3))
    row=0
    for m in range(11*4*n):
        t=1+m*step
        rhs(y,a,t,n)
        add(y,a,z,step/2)
        rhs(z,b,t+step/2,n)
        add(y,b,z,step/2)
        rhs(z,c,t+step/2,n)
        add(y,c,z,step)
        rhs(z,d,t+step,n)
        for i in range(len(y)):
            for j in range(6):
                y[i,j]+=step/6*(a[i,j]+2*(b[i,j]+c[i,j])+d[i,j])
        if m+1 in (3*4*n,6*4*n,7*4*n,11*4*n):
            track[row,0]=(t+step)**2*np.sum(y[center]**2)
            track[row,1]=(t+step)*np.sqrt(np.sum(y[center,:3]**2))
            track[row,2]=(t+step)*np.sqrt(np.sum(y[center,3:5]**2))
            row+=1
    return track
def bump(x):
    z=np.zeros_like(x)
    active=np.abs(x)<1
    z[active]=np.exp(1-1/(1-x[active]**2))
    return z
def run(n,orientation,eps):
    x=np.arange(-20*n,20*n)/n
    u=np.abs(x)
    # Both profiles have integral pi/2 on the positive half line.
    f=bump(2*u-3)
    g=bump(2*u-9)
    y=np.zeros((len(x),6))
    y[:,5]=math.pi*n*(orientation*f/f.sum()-g/g.sum())
    # derivative of the small angle eps*bump((|x|-3)/.75).
    # The reflected current is conjugated by exp(i pi sigma3/2), reversing sigma1.
    v=(u-3)/.75
    a=np.abs(v)<1
    y[a,3]=eps*np.sign(x[a])*bump(v[a])*(-2*v[a])/(.75*(1-v[a]**2)**2)
    return evolve(y,n)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for eps in (0.,.12):
        prev=None
        for n in (32,64,128,256):
            z=run(n,1,eps)
            v=run(n,-1,eps)
            both=np.array([z[:,0],(z[:,0]+v[:,0])/2,v[:,0]])
            print('epsilon',eps,'n',n,'center |tJ_t| max %.4g'%max(z[:,1].max(),v[:,1].max()),
                  'off axis max %.4g'%max(z[:,2].max(),v[:,2].max()))
            for name,row in zip(('aligned','orthogonal','reversed'),both):
                print(name,*['%.7f'%x for x in row])
            if prev is not None:
                diff=np.max(np.abs(both-prev))
                print('max change %.6g'%diff)
            prev=both
        assert diff<.01
        assert np.max(both[0,1:])<.12 and np.min(both[1,1:])>2 and np.min(both[2,1:])>4
        if eps==0:
            from pathlib import Path
            cases=[list(map(float,line.split()[2:])) for line in Path('bounds.txt').read_text().splitlines() if line.startswith('row ')]
            for i,j in ((1,1),(2,2),(3,4)):
                for k in range(3):
                    assert cases[j][4+2*k]<both[k,i]<cases[j][5+2*k]
        else:
            assert max(z[:,2].max(),v[:,2].max())>.01
    print('Refinement checks passed.')
