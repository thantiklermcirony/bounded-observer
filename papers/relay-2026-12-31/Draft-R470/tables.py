"""R470. Two finite tables. Rightmost matrix acts first."""
import numpy as np
from math import cos,sin,atan,sqrt,acos,pi
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)
def R(a):
    return np.kron([[cos(a),sin(a)],[-sin(a),cos(a)]],I)
t=acos(sqrt(2/5))/2
b=atan(2)/2
pstar=(2-sqrt(2))/4
def turn(x,B):
    return cos(x)*I+1j*sin(x)*B
def D(x,B):
    r=np.eye(4,dtype=complex)
    r[2:,2:]=turn(x,B)
    return r
def gates(x,y,z,angle=t,beta=b):
    return (D(z,Z)@R(-angle),D(y,Y)@R(-beta),R(angle)@D(x,X)@R(beta))
def four(x,y,z,angle=t,beta=b):
    A,B,C=gates(x,y,z,angle,beta)
    return C@B@A
def analytic(x,y,z,angle=t,beta=b):
    def terms(u):
        return np.array([sin(2*beta)*cos(2*angle)+cos(2*beta)*sin(2*angle)*cos(u),
                          sin(2*angle)*sin(u),
                          cos(2*beta)*cos(2*angle)-sin(2*beta)*sin(2*angle)*cos(u)])
    a,h,c=terms(x)
    j,l,d=terms(z)
    return (1+c*d+a*j*cos(y)+h*l*sin(y))/2
w=np.exp(2j*pi/3)
M=np.array([[1,1,1],[1,w.conjugate(),w],[1,w,w.conjugate()]])/sqrt(3)
G=np.array([[1,0,0],[0,1,1],[0,1,-1]])/np.array([[1],[sqrt(2)],[sqrt(2)]])
def three(x,y,z):
    return G@np.diag([1,np.exp(1j*z),1])@M@np.diag([1,np.exp(1j*x),np.exp(1j*y)])@M
def coeff(fun,d,n=3):
    u=np.array([fun(*(2*pi*np.array(k)/n)) for k in np.ndindex((n,)*3)])
    f=np.fft.fftn(u.reshape(n,n,n,d,d),axes=(0,1,2),norm="forward")
    return {tuple(x if x<=n//2 else x-n for x in k):f[k] for k in np.ndindex((n,)*3)
            if np.linalg.norm(f[k])>1e-12}
def quat(A):
    return np.real([np.trace(A)/2,*[np.trace(A@B)/(2j) for B in (X,Y,Z)]])
if __name__=="__main__":
    rng=np.random.default_rng(470)
    for fun,d in [(three,3),(four,4)]:
        F=coeff(fun,d,5)
        print("labels",d,"shift vectors",len(F))
        assert len(F)==(6 if d==3 else 27)
        tests=0
        for k in rng.uniform(-pi,pi,(1000,3)):
            u=fun(*k)
            assert np.linalg.norm(u.conj().T@u-np.eye(d))<1.e-12
            v=sum(A*np.exp(1j*np.dot(k,n)) for n,A in F.items())
            assert np.linalg.norm(v-u)<1.e-12
            if d==4:
                A=u[:2,:2]
                P=analytic(*k)
                assert np.linalg.norm(A.conj().T@A-P*I)<1.e-12
                assert P>=pstar
                alt=four(*k,angle=.39,beta=.56)
                Ab=alt[:2,:2]
                assert np.linalg.norm(Ab.conj().T@Ab-analytic(*k,angle=.39,beta=.56)*I)<1e-12
            else:
                assert np.linalg.norm(u[:2,0])**2>=1/9
            tests+=1
        print(tests,"unitaries match their finite tables and satisfy the bounds")
    assert abs(np.linalg.norm(three(pi,pi,pi)[:2,0])**2-1/9)<1.e-12
    x0=acos(1/sqrt(6))
    y0=5*pi/4
    assert abs(analytic(x0,y0,x0)-pstar)<1e-13
    print("three-state minimum %.12f"%(1/9))
    print("four-state minimum %.12f"%pstar)
    print("x=z %.10f y %.10f"%(x0,y0))
