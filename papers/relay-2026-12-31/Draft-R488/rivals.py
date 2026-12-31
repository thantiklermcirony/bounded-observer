"""Control examples with the same single-pair records and different internal mechanisms."""
from math import pi,sin,sqrt
import numpy as np
from ladder import trial,selected,tol


def alias():
    E=np.array([-1.,0.,0.,1.])
    R=np.zeros((8,8),complex)
    for j,(i,v) in enumerate([(0,1),(2,1),(4,-1),(6,-1),(1,1),(3,1),(5,1),(7,1)]):
        R[i,j]=v
    assert np.allclose(R.conj().T@R,np.eye(8))
    e=np.r_[E,E+1]
    assert np.allclose(R*e,R*e[:,None])
    x=np.array([0,1,1,0])/sqrt(2)
    for n in range(17):
        out=trial(R,E,x,1,n*pi/4)
        assert abs(selected(out,[1])-sin(n*pi/8)**2)<tol
    loss=1-selected(trial(R,E,x,2,0),[0,0])
    assert loss>.1
    print('Faster gap matches 17 single readings. Double loss at zero',format(loss,'.6f'))


def controller(alpha,beta):
    E=np.tile(np.arange(5),4)
    h=len(E)
    R=np.zeros((2*h,2*h),complex)
    for phase in range(4):
        d=(0,0,alpha,beta)[phase]
        for j in range(5):
            for a in range(2):
                l=j+2*a-1
                o=1-a
                if l<0 or l>=5:
                    l,o=j,a
                R[o*h+5*((phase+1)%4)+l,a*h+5*phase+j]=np.exp(1j*d*a)
    e=np.r_[E,E+1]
    assert np.max(abs(R*e-R*e[:,None]))<tol
    assert np.max(abs(R.conj().T@R-np.eye(2*h)))<tol
    return R,E,np.eye(h)[2]


def independent():
    count=0
    for n in range(8):
        angle=n*pi/8
        for a in (0,.27,.5,1):
            R,E,x=controller(-2*angle,-2*angle+2*np.arcsin(sqrt(a)))
            z=trial(R,E,x,2,angle)
            d=selected(z,[0,1])+selected(z,[1,0])
            assert abs(d-a)<tol,(d,a)
            for j in range(9):
                assert abs(selected(trial(R,E,x,1,j*pi/8),[1])-sin(j*pi/8)**2)<tol
            count+=1
    print('Distinct counter settings with prescribed disagreement checked',count)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    alias()
    independent()
