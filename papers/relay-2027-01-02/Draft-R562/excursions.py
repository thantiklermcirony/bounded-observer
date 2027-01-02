"""Local excursions, cyclic eigenvalue readout, and a two-vertex rare-path obstruction."""
import numpy as np
from itertools import product
if not __debug__: raise RuntimeError('Enable assertions')
rng=np.random.default_rng(56203)

def dag(a):return a.conj().T
def lift(a):return np.kron(a,a.conj())
def haar(q):return np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0]
def error(x):return np.linalg.norm(x)
def pt(F,q):
    return F.reshape(q,q,q,q).transpose(0,3,1,2).reshape(q*q,q*q)/q
def power(A,n):return np.linalg.matrix_power(A,n)
def moment(F,q,k):
    return np.trace(power(pt(F,q),k)).real
def delta(F,q):return q-q**3*moment(F,q,3)

def cycle_measurement(F,q,k):
    d=q**k
    C=np.zeros((d,d),complex)
    for i in range(d):C[(i%q)*(d//q)+i//q,i]=1
    w=np.exp(2j*np.pi*np.arange(k)/k)
    Z=[power(C,j) for j in range(k)]
    proj=[sum(z**(-j)*m for j,m in enumerate(Z))/k for z in w]
    # Apply F independently to each factor without materializing F^(tensor k).
    def send(a):
        b=a.reshape([q]*(2*k))
        for j in range(k):
            y=np.moveaxis(b,(j,j+k),(0,1))
            b=np.moveaxis((F@y.reshape(q*q,-1)).reshape(y.shape),(0,1),(j,j+k))
        return b.reshape(d,d)
    table=np.array([[np.vdot(Y,b)/d for Y in proj] for b in map(send,proj)])
    assert table.real.min()>-1e-12 and error(table.imag)<1e-11 and abs(table.sum()-1)<1e-11
    expected=w@table@w
    assert abs(expected-moment(F,q,k))<1e-10,(expected,moment(F,q,k))
    return expected.real

def site(q):
    # Symmetric walk on a triangle with two extra edges. Each site holds otherwise.
    all_edges=[(0,1),(1,2),(2,0),(1,0),(1,2)]
    t=q*q
    T=np.zeros((3*t,3*t),complex)
    for i,j in all_edges:
        R=lift(haar(q))
        a,b=slice(i*t,(i+1)*t),slice(j*t,(j+1)*t)
        T[b,a]+=.1*R; T[a,b]+=.1*dag(R)
    for i in range(3):
        n=sum(i in e for e in all_edges)
        a=slice(i*t,(i+1)*t)
        T[a,a]+=(1-n*.1)*np.eye(t)
    assert error(T-dag(T))<1e-11
    K=T[:t,:t]+T[:t,t:]@np.linalg.solve(np.eye(2*t)-T[t:,t:],T[t:,:t])
    F=T[:t,:t].copy()
    y=T[t:,:t].copy()
    for _ in range(250):
        F+=T[:t,t:]@y
        y=T[t:,t:]@y
    assert error(K-F)<1e-11
    r=haar(q).ravel()
    f=np.r_[r,np.linalg.solve(np.eye(2*t)-T[t:,t:],T[t:,:t]@r)]
    assert abs(np.vdot(f,f-T@f)-np.vdot(r,r-K@r))<1e-10
    L=(K+np.eye(t))/2
    assert error(L-dag(L))<1e-10 and np.linalg.eigvalsh(L).min()>-1e-12
    assert delta(L,q)>1e-7
    # Test local frame changes and first-return marginal invariance.
    H=lift(haar(q))
    assert abs(delta(H@L@dag(H),q)-delta(L,q))<1e-10
    return L

def examples():
    I=np.eye(4)
    v=np.eye(2).ravel()
    D=np.outer(v,v)/2
    print('a  mean steps  defect of lazy excursion  correct-letter probability after 100 excursions')
    for a in (.5,.1,.01,.001,.0001):
        K=(1-a)*I+a*a*np.linalg.inv(I-(1-a)*D)
        assert error(K-((1-a+a*a)*I+a*(1-a)*D))<1e-10
        L=(K+I)/2
        b=a*(1-a)/2
        assert abs(delta(L,2)-(4.5*b*b-3*b**3))<1e-10
        score=power(L,100)[0,0]
        assert abs(score-(1+(1-b)**100)/2)<1e-10
        print(a,2,'%.10g %.10f'%(delta(L,2),score))
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    V=[np.eye(2),X,Z,X@Z]
    assert error(sum(map(lift,V))/4-D)<1e-12
    # The three joint carriers subject to a common U have shift product C^2.
    assert abs(cycle_measurement(D,2,3)-1/16)<1e-12
    assert abs(np.mean([cycle_measurement(lift(U),2,3) for U in V])-1/4)<1e-12
    print('Same one-carrier marginal, independent versus shared routes: p3 reading 1/16 versus 1/4.')
def main():
    n=0
    for q in (2,3):
        for _ in range(8):
            F=site(q)
            G=sum(lift(haar(q)) for j in range(5))/5
            for H in (F,G):
                for k in ((2,3,4,5) if q==2 else (2,3,4)):
                    cycle_measurement(H,q,k)
                    n+=1
    print('16 excursions agreed with 250-term sums, energy minimizers and local frame changes.')
    print(n,'two-time cycle outcome tables agreed with partial-transpose moments.')
    examples()
if __name__=='__main__':main()
