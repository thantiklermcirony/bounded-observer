"""R280. Construct an actual determinant mixture from sector data."""
from edge import *

def optimum(X0):
    # Input columns independent, no repeated positive Takagi singular value
    # in this test. The paper proof also covers degeneracy.
    B=X0.T@sy@X0
    u,s,vh=np.linalg.svd(B)
    Q=vh.conj().T
    diag=np.diag(Q.T@B@Q)
    Q=Q@np.diag(np.exp(-.5j*np.angle(diag)))
    close(Q.T@B@Q,np.diag(s))
    f=np.zeros(4,complex)
    f[:len(s)]=s
    T=np.zeros((4,4),complex)
    T[:,:len(s)]=X0@Q
    a,b,c,d=f.real
    if a>=b+c+d:
        phases=np.array([1.,-1.,-1.,-1.])
    else:
        # The two pairs form opposite sides of a closed polygon.
        z=(max(a-b,c-d)+c+d)/2
        def pair(x,y):
            if y<1.e-13:return np.ones(2,complex)
            t=np.arccos(np.clip((x*x+z*z-y*y)/(2*x*z),-1,1))
            return np.array([np.exp(1j*t),(z-x*np.exp(1j*t))/y])
        phases=np.r_[pair(a,b),-pair(c,d)]
    H=np.array([[1,1],[1,-1]])/sqrt(2)
    V=T@np.diag(np.sqrt(phases.astype(complex)))@np.kron(H,H)
    close(V@dag(V),X0@dag(X0))
    close(sum(abs(np.linalg.det(y.reshape(2,2))) for y in V.T),half_concurrence(X0))
    return V

def complete(V,a,b):
    # Lift the four cross amplitudes to six two-particle coefficients.
    cost=sum(abs(np.linalg.det(y.reshape(2,2))) for y in V.T)
    assert cost<=sqrt(a*b)+1.e-9
    cols=[]
    for m in V.T:
        t=np.linalg.det(m.reshape(2,2))
        u,v=0.,0.
        if abs(t)>1.e-12:
            u=sqrt(abs(t)*sqrt(a/b))
            v=t/u
        for sign in [1,1j,-1,-1j]:
            # Random phase removes different local number coherences.
            w=np.r_[u,sign*m,sign**2*v]/2
            close(w[0]*w[5],w[1]*w[4]-w[2]*w[3])
            # Antisymmetric coefficient matrix has rank at most two.
            A=np.zeros((4,4),complex)
            A[np.triu_indices(4,1)]=w
            assert np.linalg.svd(A-A.T,compute_uv=False)[2]<1.e-8
            cols.append(w)
    B=np.column_stack(cols)
    D=B@dag(B)
    assert D[0,0].real<=a+1.e-9 and D[5,5].real<=b+1.e-9
    for j,q in [(0,a),(5,b)]:
        z=np.zeros(6)
        z[j]=sqrt(max(0.,q-D[j,j].real))
        cols.append(z)
    B=np.column_stack(cols)
    target=np.diag([a,0,0,0,0,b]).astype(complex)
    target[1:5,1:5]=V@dag(V)
    close(B@dag(B),target)
    return B

def run():
    rng=np.random.default_rng(28004)
    mixed=0
    for k in (1,2,3,4):
        for _ in range(100):
            X0=ch(rng,4,k)
            X0/=np.linalg.norm(X0)
            V=optimum(X0)
            q=half_concurrence(X0)
            if q<1.e-12:mixed+=1
            for t in (.25,1.,4.):
                complete(V,q*t,q/t)
                complete(V,q*t+.1,q/t+.07)
    print("400 spin-flip optima,",mixed,"with zero cost. 2400 explicit completions passed.")
    # A mixed example where a negative-eigenvalue test misses the sharp threshold.
    T=np.column_stack(([.5,0,0,.5],[0,sqrt(.5),0,0]))
    q=half_concurrence(T)
    g=neg(T@dag(T))
    assert g<.15<q
    print(f"Mixed example, unit cross trace. Negativity {g:.8f}, sharp cost {q:.8f}, leakage allowance 0.15000000.")
    # A single Slater with equal AA,BB,AB probabilities .25,.25,.5.
    U=np.array([[1,0],[0,1],[0,1],[-1,0]])/sqrt(2)
    V=minors(U)
    close(V,np.array([1,1,0,0,1,1])/2)
    print("Postselecting AB alone can give a Bell state on a single Slater.")
if __name__=='__main__':run()
