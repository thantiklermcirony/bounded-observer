"""R470. Matched fixed point amplification in a finite eight-state circuit."""
from tables import np,pi,acos,sqrt,cos,sin,I,X,Y,Z,turn
from scipy.linalg import block_diag
from math import cosh,acosh
vec=np.sqrt(np.array([2.,1.,1.,1.])/5)
diff=vec-np.eye(4)[0]
W=np.kron(np.eye(4)-2*np.outer(diff,diff)/(diff@diff),I)
P=np.diag([1,1,0,0,0,0,0,0]).astype(complex)
Q=np.eye(8)-P
J=1j*Y
tau=cos(pi/18)*5/sqrt(24)
D9=cosh(9*acosh(tau))
def T3(x):return x*(4*x*x-3)
def T9(x):return T3(T3(x))
def pair(z):
    a=4*z*z/(4*z*z-3)
    r=1-a/2+1j*sqrt(a*(4-a))/2
    return a,r
pairs=[pair(tau),pair(T3(tau))]
def amplitude(p):
    l=complex(1)
    for a,r in pairs:
        l*=2*r-1+(r-1)**2*p
        p=1-(1-p)*(1-a*p)**2
    return l
ref=amplitude(1/25)/5
assert abs(abs(ref)-1)<1.e-12
def raw(x,y,z):
    return W@block_diag(-I,turn(x,X),turn(y,Y),turn(z,Z))@W
def g(x,y,z):
    a=-2*I+turn(x,X)+turn(y,Y)+turn(z,Z)
    r=np.linalg.norm(a[:,0])
    return -J@a/r,r*r/25
def amp(x,y,z,phase=1.):
    u=raw(x,y,z)
    for _,r in pairs:
        c=Q+r*P
        u=u@c@u.conj().T@c@u
    return block_diag(-J*ref.conjugate(),phase*np.eye(6))@u
def node(sign):return np.array([0.,sign*pi/2,0.])

def calibration():
    from scipy.linalg import schur
    A=amp(*node(1))[2:,2:]
    B=amp(*node(-1))[2:,2:]
    S,V=schur(A.conj().T@B,output='complex')
    assert np.linalg.norm(S-np.diag(S.diagonal()))<2e-13
    phases=np.where(S.diagonal().imag>1.e-11,-1j,1j)
    return V@np.diag(phases)@V.conj().T@A.conj().T
L=calibration()
def walk(x,y,z):
    return block_diag(I,L)@amp(x,y,z)
def linear(h,sgn):
    x,y,z=h
    return 1j*(sgn*z*X+y*Y-sgn*x*Z)
def check():
    from scipy.linalg import expm
    rng=np.random.default_rng(4693)
    print("two phase parameters"," ".join("%.10f"%a for a,r in pairs))
    print("success floor %.10f"%(1-D9**-2))
    for k in rng.uniform(-pi,pi,(800,3)):
        U=walk(*k)
        assert np.linalg.norm(U.conj().T@U-np.eye(8))<5e-13
        V,p=g(*k)
        A=U[:2,:2]
        assert np.linalg.norm(A-np.conj(ref)*amplitude(p)*sqrt(p)*V)<1e-13
        assert np.linalg.norm(A.conj().T@A-(1-(T9(tau*sqrt(max(0.,1-p)))/D9)**2)*I)<1e-13
        assert np.linalg.norm(A[:,0])**2>0.51997
    print("800 full unitary and conditional formula checks")
    for s in (1,-1):
        k=node(s);U=walk(*k)
        gap=np.min(abs(np.linalg.eigvals(U[2:,2:])-s))
        assert gap>sqrt(2)-1.e-10
        assert np.linalg.norm(U[:,:2]-s*np.eye(8)[:,:2])<1.e-12
        print("node %+d  complement gap %.9f"%(s,gap))
        for axis in np.eye(3):
            h=axis*1.e-5
            deriv=(walk(*(k+h))-walk(*(k-h)))/2.e-5
            assert np.linalg.norm(deriv[:2,:2]-s*linear(axis,s))<1.e-8
            assert np.linalg.norm(deriv[2:,:2])<1.e-8
        h0=np.array([1.,2.,-1.])/sqrt(6)
        for e in (.05,.025,.0125,.00625):
            h=e*h0;V=walk(*(k+h))
            err=np.linalg.norm(V[:,:2]-np.eye(8)[:,:2]@(s*expm(linear(h,s))),ord=2)
            miss=np.linalg.norm(V[2:,:2],ord=2)**2
            print("  q %.5f  norm error %.9g  leak %.9g"%(e,err,miss))
            assert err<=41*e*e
            for N in (1,4,11):
                d=np.linalg.matrix_power(V,N)[:,:2]-np.eye(8)[:,:2]@(s**N*expm(N*linear(h,s)))
                assert np.linalg.norm(d,ord=2)<=41*N*e**2
if __name__=="__main__":check()
