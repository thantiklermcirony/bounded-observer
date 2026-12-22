"""One fixed autonomous parity interaction for two different spectra."""
from levels import regular,compact,labels,groups
from matrix import ensemble,chk
import numpy as np
from scipy.linalg import expm
from fractions import Fraction as Q
from math import pi,sin,cos
def run():
    P=np.zeros((64,64)); I=np.eye(64)
    for x in range(8):
        for y in range(8):
            if (x<4)!=(y<4):
                i=8*x+y;j=8*((x+4)%8)+(y+4)%8
                P[i,i]=.5;P[i,j]=-.5
    chk(P@P,P)
    X=np.array([[0.,1.],[1.,0.]])
    for lines in [regular,compact]:
        a=labels(lines)
        diagonal=np.add.outer(a,a).ravel()*pi/4
        free=np.diag(diagonal)
        chk(free@P,P@free)
        H=np.kron(free,np.eye(2))+np.kron(P,X)
        states=ensemble(a)
        waste=Q(0)
        for s,B in groups(a).items():
            r=len(B)
            m=sum((j<4)!=(((s-j)%8)<4) for j in B)
            waste+=Q(2*m*(r-m),64*r)
        print('lines',lines,'  odd support rejection at peak =',waste)
        assert waste==(Q(89,420) if lines==regular else 0)
        for d,rho in enumerate(states):
            chk(np.trace(P@rho),.5 if d%2 else 0.)
        keep=[D@np.linalg.pinv(D) for D in states]
        for t in [0,pi/4,pi/2,pi]:
            U=expm(-1j*t*H)
            for c in [0.,.8,1.]:
                sigma=np.diag([(1+c)/2,(1-c)/2])
                rate=0;errors=[]
                for d,rho in enumerate(states):
                    post=U@np.kron(rho,sigma)@U.conj().T
                    out=np.trace(post.reshape(64,2,64,2),axis1=0,axis2=2)
                    left=np.trace(post.reshape(64,2,64,2),axis1=1,axis2=3)
                    if lines==compact:chk(left,rho)
                    err=np.trace((I-keep[d])@left).real
                    chk(err,(1-cos(t))*float(waste)*(d%2))
                    errors.append(err)
                    rate+=out[d%2,d%2].real/8
                chk(rate,.5+.25*c*sin(t)**2)
                if abs(t-pi/2)<.01:
                    print('  polarization %.1f   success %.6f   rejection on odd inputs %.6f'%(c,rate,errors[1]))
    assert Q(331,420)**20<Q(1,100)
    print('20 independent odd calibrations. Regular model chance of no rejection %.8f'%float(Q(331,420)**20))
if __name__=='__main__':run()
