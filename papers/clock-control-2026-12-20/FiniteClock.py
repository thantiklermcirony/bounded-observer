"""Small exact-form compression. Complete finite unitary evolution, no fitted data."""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
from SlowClock import gates,ladder

def hats(order):
    knots=np.arange(-3.,5.)
    d=len(knots)-2
    nodes,weights=np.polynomial.legendre.leggauss(order)
    cut=sorted([*knots,.5])
    x=np.concatenate([(l+r)/2+(r-l)*nodes/2 for l,r in zip(cut,cut[1:])])
    wt=np.concatenate([weights*(r-l)/2 for l,r in zip(cut,cut[1:])])
    z=x[:,None]-knots[None,1:-1]
    val=np.maximum(1-abs(z),0)
    der=-np.sign(z)*(abs(z)<1)
    L=np.linalg.cholesky((val.T*wt)@val)
    f=val@np.linalg.inv(L.T)
    fp=der@np.linalg.inv(L.T)
    def mult(y):
        mat=(f.T*(wt*y))@f
        mat[abs(mat)<1e-13]=0
        return (mat+mat.T)/2
    H,G,_,_=gates(x)
    T=(fp.T*wt)@fp/2
    c=L.T@np.array([1,1j,0,0,0,0])
    c/=np.linalg.norm(c)
    assert np.linalg.norm(mult((x>0).astype(float))@c)<1e-10
    return d,T,mult,x,c,H,G

def finite(j=1,link=1.,order=20,mass=1.,times=13):
    d,K,mul,x,c,h,g=hats(order)
    # Two clocks, six field coordinates. Compress complete terms as forms.
    I=np.eye(d)
    A=lambda v:np.kron(v,I)
    B=lambda v:np.kron(I,v)
    CC=np.eye(d*d)
    FF=np.eye(64)
    def local(a,m):
        return np.kron(np.eye(2**a),np.kron(m,np.eye(2**(5-a))))
    X,P=ladder(2,1,1)
    # P^2 and X^2 require the virtual level outside the two retained states.
    second=np.diag([.5,1.5])
    y=[local(a,X) for a in range(6)]
    p=[local(a,P) for a in range(6)]
    sq=[local(a,second) for a in range(6)]
    def term(clock,field):
        return sp.kron(sp.csr_matrix(clock),sp.csr_matrix(field),format='csr')
    spring=A(mul(x*x))+B(mul(x*x))-2*np.kron(mul(x),mul(x))
    H=term((A(K)+B(K))/mass+link*spring/2+CC*.5,FF)
    H+=term(CC,sum(sq)/2)
    for a,U in enumerate([A,B]):
        z=h*j if a==0 else 0*h
        H+=term(U(mul(z)),p[a])+term(U(mul(z*z)),FF/2)
        for w in (a+2,a+4):
            H+=term(U(mul(g)),p[w]@p[a])+term(U(mul(g*z)),p[w])
            H+=term(U(mul(g*g)),sq[a]/2)+term(U(mul(g*g*z)),p[a])
            H+=term(U(mul(g*g*z*z)),FF/2)
    # Signed coordinate differences on the one edge.
    def delta(a):
        return y[a+1]-y[a]
    def square(a):
        return sq[a]+sq[a+1]-2*y[a]@y[a+1]
    W=delta(2)+delta(4)
    W2=square(2)+square(4)+2*delta(2)@delta(4)
    avg=(A(mul(g))+B(mul(g)))/2
    avg2=(A(mul(g*g))+B(mul(g*g))+2*np.kron(mul(g),mul(g)))/4
    H+=term(CC,link*(square(0)+square(2)+square(4))/2)
    H-=term(avg,link*(delta(0)@W))
    H+=term(avg2,link*W2/2)
    assert sp.linalg.norm(H-H.getH())<1e-9
    init=np.kron(np.kron(c,c),FF[0])
    energy=np.vdot(init,H@init).real
    sensor=FF/2+y[3]/np.sqrt(2)
    assert np.linalg.norm(sensor@sensor-sensor)<1e-12
    states=expm_multiply(-1j*H,init,start=0,stop=6,num=times,traceA=-1j*H.diagonal().sum())
    out=[]
    for t,vv in zip(np.linspace(0,6,times),states):
        assert abs(np.vdot(vv,vv)-1)<1e-9
        assert abs(np.vdot(vv,H@vv)-energy)<1e-8
        u=vv.reshape(d*d,64)
        prob=np.vdot(u,u@sensor.T).real
        assert abs(prob-np.vdot(u,u@(FF/2+y[5]/np.sqrt(2)).T).real)<1e-10
        out.append([t,prob])
    return np.array(out),energy

if __name__=='__main__':
    first,e=finite()
    other,e2=finite(-1)
    idle,_=finite(0)
    cut,_=finite(link=0.)
    refined,_=finite(order=24)
    assert abs(e-e2)<1e-10 and abs(e-6.85)<1e-10
    assert np.max(abs(first[:,1]+other[:,1]-1))<1e-10
    assert np.max(abs(idle[:,1]-.5))<1e-10 and np.max(abs(cut[:,1]-.5))<1e-10
    assert np.max(abs(first-refined))<1e-10
    assert first[5,1]>.55 and first[-1,1]<.46
    print('Two sites. Dimension per sign 2304. Initial energy %.6f in both sign sectors.'%e)
    print('Local positive outcome at site 2. Source is at site 1.')
    print('time    plus        minus       disabled    disconnected')
    for i,(t,q) in enumerate(first):
        print('%4.1f    %.8f  %.8f  %.8f  %.8f'%(t,q,other[i,1],idle[i,1],cut[i,1]))
    print('Hermiticity, norm, energy, both readers, reversal, controls and refined quadrature passed.')
