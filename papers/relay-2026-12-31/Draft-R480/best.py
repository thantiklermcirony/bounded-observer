"""Optimal heralded probability at width 13. Exact real and imaginary integer coordinates."""
from fractions import Fraction as F
from math import isqrt
import numpy as np
from turn import channel,eye,k,zeros,block,pairmul,solve
from cut import study,rank


def coordinates():
    # The metric of the 20 working columns of turn.channel.
    v=np.array([[2],[1],[1],[1],[1]],object)
    I=eye(2);X=I[::-1];Z=np.diag(np.array([1,-1],object))
    a=k(Z,eye(4))
    b=-3*k(Z,X,I)
    d=np.diag(np.array([1,1,1,-1],object))
    c=-2*a+k(np.array([[0,5],[1,0]],object),d)
    g=k(eye(5),np.diag(np.array([1,5],object)),eye(4))
    B=np.hstack((k(v,eye(8)),np.vstack([6*a,b,b,-3*a,c]),eye(40)[:,[34,35,38,39]]))
    H=B.T@g@B
    (r,s),div,_,_,J,_=channel(3,4)
    assert (r.T@H@r+s.T@H@s==25*div**2*H).all() and (r.T@H@s==s.T@H@r).all()
    assert (J.T@H@J==8*k(np.diag(np.array([1,5],object)),I)).all()
    return H,25*div**2


def compute(spin,H,w):
    trial=study(3,4,spin,13)
    assert trial(13)==(20,39,1)
    # N=13. Solve K times launch history = gamma times identity.
    C=trial.constraints
    for i in range(40):
        L=(np.vstack((C[0].T,eye(40)[i])),np.vstack((C[1].T,zeros(1,40))))
        if rank(L)==40:
            break
    target=zeros(80,1)
    target[39,0]=1
    col,d=solve(block(L),target)
    K=(col[:40].reshape(2,20),col[40:].reshape(2,20))
    assert K[0].flat[i]==d
    a,b=pairmul(K,trial.mats)
    total=F(0)
    norm=8*(spin[0]**2+5*spin[1]**2)
    for t in range(13):
        for q in (a,b):
            assert q[0,2*t+1]==q[1,2*t]==0 and q[0,2*t]==q[1,2*t+1]
        total+=F(a[0,2*t]**2+b[0,2*t]**2,norm*w**t)
    assert total>0
    # K is unscaled, so d drops out of the ratio.
    inv,h=solve(H,eye(20))
    x,y=pairmul((K[0]@inv,K[1]@inv),(K[0].T,-K[1].T))
    assert (x==x.T).all() and (y==-y.T).all()
    t=x[0,0]+x[1,1]
    disc=(x[0,0]-x[1,1])**2+4*(x[0,1]**2+y[0,1]**2)
    assert t>0 and t*t>=disc
    root=isqrt(disc)
    assert root*root<=disc<(root+1)**2
    # Upper and lower bounds on mean success. Scale K by an upper
    # bound on the greatest singular value to realize the lower one.
    low=2*h*total/(13*(t+root+1))
    high=2*h*total/(13*(t+root))
    assert 0<low<=high<=1
    unit=10**12
    left=int(low*unit)
    right=-((-high*unit)//1)
    print("spin",spin,"normalizing coordinate",i,"probability x10^12",left,right)
    assert right-left<=2
    return low,high


if __name__=='__main__':
    H,w=coordinates()
    for spin in [(1,0),(0,1),(1,1)]:
        compute(spin,H,w)
