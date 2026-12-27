"""Finite asynchronous contact. Explicit unitary steps and first-hit projection."""
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
from math import sqrt,acos
import numpy as np

C=.8
S=sqrt(1-C*C)
H=.42
def packet(L,u,c=C,width=1.1):
    s=sqrt(1-c*c)
    k=acos(u*s/(c*sqrt(1-u*u)))
    U=np.diag([np.exp(1j*k),np.exp(-1j*k)])@np.array([[c,s],[s,-c]])
    vals,A=np.linalg.eig(U)
    psi=A[:,np.argmax(vals.real)]
    assert abs(abs(psi[0])**2-abs(psi[1])**2-u)<1e-12
    sigma=width*sqrt(L)
    r=min(int(3*sigma/2),(L-1)//3)
    offsets=2*np.arange(-r,r+1)
    f=np.exp(-1j*k*offsets-.25*(offsets/sigma)**2)
    return np.outer(psi,f/np.linalg.norm(f)),2*r

def update(x,l):
    # Direction is first axis and position is last.
    stay=l!=0
    n=x.shape[-1]
    out=np.zeros((*x.shape[:-1],n+1+int(stay)),complex)
    right=C*x[0]+S*x[1]
    left=S*x[0]-C*x[1]
    if stay:
        q=sqrt(1-l*l)
        out[0,...,2:]=q*right
        out[1,...,:n]=q*left
        out[1,...,1:n+1]+=1j*l*right
        out[0,...,1:n+1]+=1j*l*left
    else:
        out[0,...,1:]=right
        out[1,...,:n]=left
    return out

def launch(L,u,l):
    x,r=packet(L,u)
    if l:
        a=np.zeros((2,2*r+1),complex)
        a[:,::2]=x
        x=a
    return x,r

def exact(L,u,v,lag,arm,h=H,mult=4):
    assert 0<=lag<=L
    f,g=(h/(2*L) if arm==1 else 0),(h/(2*L) if arm==2 else 0)
    x,r=launch(L,u,f)
    y,s=launch(L,v,g)
    assert 2*L-lag-r-s>1
    for _ in range(lag):x=update(x,f)
    state=np.einsum('ix,jy->ijxy',x,y)
    totals=np.zeros(2)
    for t in range(1,mult*L+1):
        state=update(state.swapaxes(0,1),g).swapaxes(0,1)
        state=update(state.swapaxes(2,3),f).swapaxes(2,3)
        x0=-L-r-lag-t
        y0=L-s-t
        dx=1 if f else 2
        dy=1 if g else 2
        iy=np.arange(state.shape[-1])
        for gap in [0,1]:
            z=y0+dy*iy-x0-gap
            valid=(z>=0)&(z%dx==0)&(z<state.shape[-2]*dx)
            i,j=z[valid]//dx,iy[valid]
            totals[gap]+=np.sum(abs(state[:,:,i,j])**2)
            state[:,:,i,j]=0
    miss=np.sum(abs(state)**2)
    assert abs(totals.sum()+miss-1)<2e-11
    return np.r_[totals,miss]

def row(L,u,v,lag,mult=4):
    counts=np.array([exact(L,u,v,lag,i,mult=mult) for i in (0,1,2)])
    mass=counts[:,:2].sum(axis=1)
    z=(counts[:,0]-counts[:,1])/mass
    assert abs(z[0]-(-1)**lag)<1e-11
    return counts, np.arccos(np.clip(z[0]*z[1:],-1,1))/H

def values(a,b,c,d):
    z=b+c
    C=(z*z-a*a-d*d)/(2*a*d)
    if C<=1: return [z-a-d,C,0,0,0]
    A=(a+C*d)/z
    t=a*A-b
    x=a*sqrt(A*A-1)
    return [z-a-d,C,t,x,t*t-x*x]

def test(L,lag,mult=6):
    readings=[]
    hits=[]
    for u,v in [(.6,0),(0,-.6),(.6,-.6),(0,-.75)]:
        counts,h=row(L,u,v,lag,mult)
        hits.append(counts[0,:2].sum())
        readings.extend(h)
        print(f'{L:3d} {lag:3d} {mult} {u:4.2f} {v:5.2f}',*(f'{a:.6f}' for a in [*counts[:,:2].ravel(),*h]))
    p,q,r,s,e,f,g,j=readings
    gap,c,t,x,y=values(p,q,r,s)
    assert gap>0 and x>0
    e0,f0=p*r/(q+r),q*s/(q+r)
    j0=sqrt((g-t)**2-x*x)
    print('triangle',*(f'{a:.6f}' for a in [gap,c,t,x,y]))
    print('held out: predicted, inferred, error',*(f'{a:.6f}' for a in [e0,e,e-e0,f0,f,f-f0,j0,j,j-j0]))
    print('hit probabilities',*(f'{a:.6f}' for a in hits))
    return readings

if __name__=='__main__':
    print('N lag end/N u v  P0 P1 at (0,0), (H,0), (0,H)  durations from contrasts')
    for a,b,c in [(20,10,6),(32,16,4),(32,16,6),(40,21,6),(48,24,6)]:
        test(a,b,c)
