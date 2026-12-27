"""A single decoder against every unannounced two-qubit Bell basis."""
from bell import *
def choose(p):
    # w and v are nonnegative response coordinates
    W=4*sqrt(p)/3
    if 16*p*(1-p)>=1+4*p:
        v=sqrt((1+4*p)/(36*(1-p)))
        return 2*v,v
    lo,hi=W/2,min(2/3,5*W/4)
    for j in range(65):
        v=(lo+hi)/2
        a,b=responses(p,W,v)
        if a>b:lo=v
        else:hi=v
    return W,(lo+hi)/2
def responses(p,w,v):
    aligned=1-(1-p)*(w*w+8/15+4*v*v/5)
    crossed=(1-p)*((w+v)**2/3+4/15-3*v*v/5)
    return aligned,crossed
def value(p):return (1+3*min(responses(p,*choose(p))))/4

e=source(1);f=source(0)
S=np.column_stack((e,f))
T=[]
for i,j,k in [(2,3,1),(3,1,2),(1,2,3)]:
    t=(1j/2*(pair(i,j)-pair(j,i))@f+axis(k)@f/3)*3/sqrt(2)
    T.append(np.column_stack((axis(k)@S,t)))
A=np.hstack([S]+T)
close(dag(A)@A,np.eye(11))
P2=np.eye(16)-A@dag(A)

def decoder(p,w,v):
    W=4*sqrt(p)/3
    u=min(1.,(w/W)**2) if W else 0.
    b=3*v*v/2
    z=np.array([sqrt(p),sqrt(1-p)])
    q=np.array([sqrt(1-p),-sqrt(p)])
    R0=outer(z)+(1-u)*outer(q)
    R1=outer(np.r_[sqrt(u/3)*q,sqrt(b)])
    R2=(2-3*b)/5
    Q=S@R0@dag(S)+sum(t@R1@dag(t) for t in T)+R2*P2
    check_effect(Q)
    return Q
def angular(Q,psi,U,V):
    prob=0.;cos2=0.
    for a in s[1:]:
        M=U@a@dag(U);N=V@a@dag(V)
        cos2+=(np.trace(M@N).real/2)**2/3
        prob+=score(Q,total(M.conj(),N)@psi)/3
    return prob,cos2
def run():
    rng=np.random.default_rng(27801)
    tested=0
    for p in [0.,.01,.08,.12,.25,.5,.65,.7,.75,.8,.95,.999,1.]:
        psi=source(p)
        w,v=choose(p)
        Q=decoder(p,w,v)
        expand_effect(Q)
        close(score(Q,psi),1)
        r,t=responses(p,w,v)
        close(angular(Q,psi,I,I),(r,1))
        close(angular(Q,psi,I,C),(t,0))
        for _ in range(40):
            U,V=rot(rng),rot(rng)
            a,d=angular(Q,psi,U,V)
            close(a,d*r+(1-d)*t)
            assert (1+3*a)/4>=value(p)-1.e-10
            tested+=1
        print(f'{p:.3f}   aligned {(1+3*r)/4:.8f}   crossed {(1+3*t)/4:.8f}   worst {value(p):.8f}')
        # search across all covariant strength parameters for a better point
        for _ in range(1000):
            w1=4*sqrt(p)*rng.random()/3
            v1=2*rng.random()/3
            assert min(responses(p,w1,v1))<=min(r,t)+1.e-10
    print(tested,'arbitrary orientations and 13000 alternate responses checked.')
if __name__=='__main__':run()
