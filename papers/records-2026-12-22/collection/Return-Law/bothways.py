"""Reconstruct M and B from the doubled path. Solve both front equations separately."""
import numpy as np
from math import sqrt,pi,cos,sin
from scipy.integrate import solve_ivp
I=np.eye(2)
J=np.array([[0.,-1.],[1.,0.]])
Z=np.zeros_like(J)
H=np.diag([1.,-1.])
def rot(a):return cos(a)*I+sin(a)*J
S=pi*sqrt(5)
mu=3/sqrt(5)
L=np.eye(4)
frame=np.block([[L,L],[-L,L]])/sqrt(2)
idx=[0,1,6,7]
def path(s):
    t=s/2
    q=rot(mu*t)
    d=q@H@q.T
    amp=sin(t*2/sqrt(5))*sqrt(5)/2
    p=q@(cos(t*2/sqrt(5))*I-mu*amp*J)
    r=q@(amp*H)
    C=np.eye(8)
    C[np.ix_(idx,idx)]=np.block([[p,r],[r,p]])
    A=np.zeros_like(C)
    A[np.ix_(idx,idx)]=np.block([[Z,d],[d,Z]])/2
    V=np.linalg.inv(C@frame.T)
    G=V@V.T
    g=-2*V@A@V.T
    M=np.linalg.inv(G[4:,4:])
    B=G[:4,4:]@M
    dM=-M@g[4:,4:]@M
    dB=g[:4,4:]@M+G[:4,4:]@dM
    return M,B,dM,dB,frame@C.T@frame.T
def tests():
    for s in np.linspace(0,S,129):
        M,B,dM,dB,U=path(s)
        assert np.linalg.norm(B+B.T)<1.e-11
        assert np.linalg.norm(dB+dB.T)<1.e-11
        e,v=np.linalg.eigh(M)
        assert min(e)>0
        R=(v*e**(-.5))@v.T
        assert abs(np.linalg.norm(R@(dM-dB)@R,2)-1)<1.e-10
        h=.00001
        l=path(s-h);r=path(s+h)
        assert max(np.linalg.norm((r[j]-l[j])/(2*h)-dv) for j,dv in enumerate((dM,dB)))<2.e-8
    assert np.linalg.norm(M-L)+np.linalg.norm(B)<1.e-12
    for eps in (1,-1):
        def fun(s,y):
            M,B,dM,dB,_=path(s)
            return (-.5*np.linalg.solve(M,dM-eps*dB)@y.reshape(4,4)).ravel()
        out=solve_ivp(fun,(0,S),L.ravel(),method='DOP853',max_step=.1,rtol=1e-12,atol=1.e-13)
        assert out.success
        for s,y in zip(out.t,out.y.T):
            M,B,_,_,U=path(s)
            E=np.vstack([L,B-eps*M])
            assert np.linalg.norm(U@np.vstack([L,-eps*L])-E@y.reshape(4,4))<1.e-9
        target=np.block([[-J,Z],[Z,I]]) if eps==1 else np.block([[I,Z],[Z,-J]])
        assert np.linalg.norm(y.reshape(4,4)-target)<1.e-10
        print('direction',eps,'final rotation pairs (degrees)',(-90,0) if eps==1 else (0,-90))
    print('129 matrix tests. Both M and B returned. Separate directional integrations match.')
def handed_gains():
    b=I[:,0]
    for u in np.linspace(0,1,101):
        M=np.array([[1,u],[u,1+u*u]])
        B=u*J
        U=np.array([[1,-u],[0,1]])
        dM=np.array([[0,.5],[.5,u]])
        D=dM-.5*J
        W=np.linalg.inv(M)
        assert np.linalg.norm(U@U.T-W)<1e-12
        assert np.linalg.norm(W@D@U-np.array([[0,1],[0,0]]))<1e-12
        e,v=np.linalg.eigh(M)
        R=(v*e**(-.5))@v.T
        assert abs(np.linalg.norm(R@D@R,2)-1)<1e-12
        G=np.block([[M-B@W@B,B@W],[-W@B,W]])
        for eps in [1,-1]:
            w=np.r_[b,-eps*b]/sqrt(2)
            obs=1+(1-eps)*u*u
            assert abs(w@G@w-obs)<1e-12 and abs(w@np.linalg.solve(G,w)-obs)<1e-12
        row=U.T@b
        p=U.T@(b+M@b+B@b)/2
        assert abs(np.linalg.norm(row-p)-u)<1e-12
    print('101 false resets. Final ordinary angle 45 degrees, gain pair 1 and 3.')
    for s in np.linspace(0,S,129):
        M,B,_,_,U=path(s)
        W=np.linalg.inv(M)
        b=np.array([1.,4.,2.,-1.])/sqrt(22)
        G=np.block([[M-B@W@B,B@W],[-W@B,W]])
        e=frame[:,:4]@b
        f=frame[:,4:]@b
        p,q=np.split(frame.T@U.T@e,2)
        z=(U[:4,:]@frame[:,:4]*sqrt(2)).T@b
        assert abs(q@q-(e@G@e-1)/2)<1e-10
        assert abs((p-z)@(p-z)-(f@G@f-1)/2)<1e-10
    print('129 ordinary vs doubled two-sign gain identities passed.')
if __name__=='__main__':
    tests()
    handed_gains()
