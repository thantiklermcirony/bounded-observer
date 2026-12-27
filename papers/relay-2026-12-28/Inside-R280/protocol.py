"""R280. Pilot selects a witness. Only independent validation counts enter the test.
Numbers are illustrative simulations in the accepted four-particle stratum.
"""
from edge import *
from scipy.stats import beta
from math import log

def directions(R):
    d,U=np.linalg.eigh(pt(R))
    psi=U[:,0]
    A,s,Vh=np.linalg.svd(psi.reshape(2,2))
    V=Vh.T
    c,t=s
    basis=np.kron(A.conj(),V)
    W=pt(ket(psi))
    z=np.diag([c*c,0,0,t*t])
    close(W,basis@(z+c*t*(np.kron(X,X)+np.kron(Y,Y))/2)@dag(basis))
    scale=c*c+c*t
    prob=np.array([c*c,c*t/2,c*t/2])/scale
    score=np.array([[scale,0,0,scale*(t/c)**2],[scale,-scale,-scale,scale],[scale,-scale,-scale,scale]])
    E=[]
    for M in (Z,X,Y):
        D=np.linalg.eigh(M)[1][:,::-1]
        E.append(basis@np.kron(D,D))
    close(sum(p*e@np.diag(v)@dag(e) for p,e,v in zip(prob,E,score)),W)
    return np.array(E),prob,score,scale

def limit(N,Rhits,aa,bb,score,scale,alpha=.05):
    assert Rhits+aa+bb==N and min(Rhits,aa,bb)>=0 and N>0
    if Rhits==0:return None
    lo=beta.ppf(alpha/4,Rhits,N-Rhits+1)
    high=lambda k:1. if k==N else beta.isf(alpha/4,k+1,N-k)
    d=scale*sqrt(2*log(4/alpha)/Rhits)
    # margin positive rejects the mixture null
    return lo*max(0,-score/Rhits-d)-sqrt(high(aa)*high(bb))

def frequencies(R):
    # Basis-independent population of the AA,AB,BB sectors is essential.
    E,p,score,M=directions(R)
    F=np.array([np.diag(dag(e)@R@e).real for e in E])
    close(F.sum(axis=1),np.full(3,R.trace().real))
    close((F*p[:,None]*score).sum(),np.linalg.eigvalsh(pt(R))[0])
    return E,p,score,M

def pilot(R,N,rng):
    # Pauli tomography on a separate sample conditional on AB.
    rho=R/R.trace()
    T=np.zeros((4,4),complex)
    B=[I,X,Y,Z]
    for i,j in product(range(4),repeat=2):
        P=np.kron(B[i],B[j])
        mu=np.trace(P@rho).real
        z=2*rng.binomial(N,np.clip((1+mu)/2,0,1))/N-1
        T+=z*P/4
    return T

def draw(R,a,b,N,rng,setup):
    E,p,score,M=setup
    q=np.array([np.diag(dag(e)@R@e).real for e in E])*p[:,None]
    q=np.maximum(0,q)
    allq=np.r_[a,b,q.ravel()]
    close(allq.sum(),1.)
    counts=rng.multinomial(N,allq/allq.sum())
    aa,bb=counts[:2]
    z=counts[2:].reshape(3,4)
    t=z.sum()
    return (int(t),int(aa),int(bb)),limit(N,t,aa,bb,(z*score).sum(),M)

def main():
    rng=np.random.default_rng(28003)
    for _ in range(100):
        R=ch(rng,4,2)
        frequencies(R@dag(R))
    print("100 exact-expectation witness comparisons in floating point.")
    # State defined by a legal corner with two equal hidden columns.
    # AA:AB:BB=1:4:0 here. Tilt the ideal Bell ray and add a product component.
    W=np.column_stack(([sqrt(.375),0,0,sqrt(.375)],[0,.5,0,0]))
    W=np.kron(*[np.linalg.qr(ch(rng,2,2))[0] for _ in range(2)])@W
    R=.8*W@dag(W)
    choices=directions(pilot(R,250,rng))
    for N in [100,1000,10000]:
        h,z=draw(R,.2,0.,N,rng,choices)
        print(N,"accepted validation records, AB AA BB",h,"margin %.6f"%z)
    assert z>0
    # Boundary: u=v=1/2, M=I/2, a single Slater determinant.
    V=np.array([.5,0,0,.5])
    h,z=draw(ket(V),.25,.25,10000,rng,frequencies(ket(V)))
    print("Boundary control, AB AA BB",h,"margin %.6f"%z)
    assert z<0 and limit(50,0,49,1,0,1) is None

if __name__=='__main__':main()
