"""R280. Four-mode paired controls, with spectator pair already occupied."""
from complete import optimum
from edge import *

states=[(),(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(0,1,2,3)]
idx=[sum(1<<j for j in t) for t in states]
def creator(i):
    M=np.zeros((16,16),complex)
    for s in range(16):
        if (s>>i)&1==0:
            M[s+(1<<i),s]=(-1)**((s%2**i).bit_count())
    return M
ops=[creator(j) for j in range(4)]
ops+=list(map(dag,ops))
def gaussian(v):
    # Independent check: the span of the eight creation/annihilation
    # images has dimension four on a pure four-mode Gaussian vector.
    w,u,a,b,c,d,vv,z=v
    close(w*z,u*vv-(a*d-b*c))
    if np.linalg.norm(v)<1.e-10:return
    y=np.zeros(16,complex)
    y[idx]=v/np.linalg.norm(v)
    sv=np.linalg.svd(np.column_stack([op@y for op in ops]),compute_uv=False)
    close(sv,np.r_[np.ones(4),np.zeros(4)],3.e-7)

def coupled(T,a,b,c,d):
    V=optimum(T)
    P,Q=sqrt(a*b),sqrt(c*d)
    assert half_concurrence(T)<=P+Q+1e-10
    f=P/(P+Q) if P+Q else 0
    def split(t,s,r):
        if abs(t)<1e-12:return 0.,0.
        x=sqrt(abs(t)*sqrt(s/r))
        return x,t/x
    columns=[]
    for m in V.T:
        t=np.linalg.det(m.reshape(2,2))
        u,v=split(f*t,a,b)
        w,z=split(-(1-f)*t,c,d)
        y=np.r_[w,u,m,v,z]
        gaussian(y)
        columns.append(y)
    R=np.column_stack(columns)
    close(R[2:6]@dag(R[2:6]),T@dag(T))
    for i,p in [(0,c),(1,a),(6,b),(7,d)]:
        diff=p-np.linalg.norm(R[i])**2
        assert diff>=-1.e-9
        y=np.zeros(8,complex)
        y[i]=sqrt(max(0.,diff))
        gaussian(y)
        columns.append(y)
    return np.column_stack(columns)

def run():
    rng=np.random.default_rng(28006)
    tries=0
    for rank in (1,2,3,4):
        for _ in range(60):
            T=ch(rng,4,rank)
            T/=np.linalg.norm(T)
            k=half_concurrence(T)
            for t in (0,.25,.5,.75,1):
                p,q=k*t,k*(1-t)
                B=coupled(T,p*2,p/2,q/3,q*3)
                close(np.sum(abs(B)**2),1+p*2.5+q*(3+1/3))
                tries+=1
    print(tries,"boundary completions, including zero budgets, passed the annihilator test.")
    # Bell middle block with no AA or BB, made by a paired Gaussian.
    v=np.array([1,0,1,0,0,1,0,-1],complex)/2
    gaussian(v)
    R=ket(v[2:6])
    close(neg(R),.25)
    close(abs(v[0]*v[-1]),.25)
    print("Paired control, probabilities at 10,12,14,16,18: 1/4,0,1/2,0,1/4.")
    print("A false positive for the passive test, exactly on the paired boundary.")
    # Pure paired emitters from independent pair-creation exponentials, mixed.
    for j in range(200):
        B=ch(rng,8,6)
        B[0]=1.
        B[7]=B[1]*B[6]-B[2]*B[5]+B[3]*B[4]
        B/=np.linalg.norm(B)
        for v in B.T:gaussian(v)
        p=np.sum(abs(B)**2,axis=1)
        assert half_concurrence(B[2:6])<=sqrt(p[1]*p[6])+sqrt(p[0]*p[7])+1e-10
    print("200 random paired mixtures obey the sharp bound.")
if __name__=='__main__':run()
