"""R281. A coherent test that every input passes when tested alone.
Use normalized reference-input probes on the three-dimensional subspace.
Statistical example assumes independent trials with a trusted joint projection.
"""
from steer import *
from scipy.stats import beta
L=np.eye(3,4)/2
T=np.array([[0,1,0,0],[1,0,1,0],[-1,0,1,0],[0,0,0,1]])/2
t=T[:,1:]
def score(maps,aa):
    # Unnormalized Choi trace, AB target weight and AA trace on three inputs.
    lam=sum(abs(np.vdot(t,f))**2 for f in maps)
    d=sum(np.linalg.norm(f-np.vdot(t,f)*t)**2 for f in maps)
    a=sum(np.vdot(u,u).real for u in aa)
    return lam,d,a
def margin(l,d,a):
    # Safe with a lower bound on l using the linear relaxation.
    return l-40*d-768*a-.25
def fixed(n,target,other,aa,alpha=.05):
    assert min(target,other,aa)>=0 and target+other+aa<=n
    err=alpha/3
    low=lambda i: 0 if i==0 else beta.ppf(err,i,n-i+1)
    up=lambda i: 1 if i==n else beta.isf(err,i+1,n-i)
    return margin(3*low(target),3*up(other),3*up(aa))
def main():
    rng=np.random.default_rng(28107)
    close(np.vdot(t,t),1)
    close(np.linalg.svd(t.T@H@t,compute_uv=False),[.25,.125,.125])
    close(np.linalg.norm(t,2),1/sqrt(2))
    for _ in range(1000):
        x=cn(rng,4);x/=np.linalg.norm(x)
        k=abs(det(T@x))
        X=np.linalg.norm(L@x)**2
        r=np.linalg.norm(T@x)**2
        assert 4*k*k<=X+1e-12 and X+r<=.75+1e-12
        assert k*k<=X*(1-X-r)+1e-12
    # AB images orthogonal to product normals, including the extremizer.
    minus=np.array([1.,-1.])/sqrt(2)
    plus=np.array([1.,1.])/sqrt(2)
    for j in range(501):
        n=np.kron(plus,minus) if not j else np.kron(cn(rng,2),cn(rng,2))
        n/=np.linalg.norm(n)
        f=(np.eye(4)-np.outer(n,n.conj()))@t
        close(np.linalg.det(f.T@H@f),0)
        ratio=abs(np.vdot(t,f))**2/np.vdot(f,f).real
        assert ratio<=7/8+1e-12
        if not j:close(ratio,7/8)
    # Gaussian success ensembles from explicit null frames. Include leakage.
    J=np.fliplr(np.diag([1,-1,1,-1,-1,1,-1,1])).astype(complex)
    W=(np.eye(8)+J)/2+1j*(np.eye(8)-J)/2
    for _ in range(500):
        maps=[];aa=[]
        for i in range(3):
            O=np.linalg.qr(rng.normal(size=(8,8)))[0]
            X=W@O@adj(W)[:,1:4]/sqrt(3)
            close(X.T@J@X,0)
            maps.append(X[2:6]);aa.append(X[1])
        l,d,a=score(maps,aa)
        assert l/8<=sqrt(l*d/2)+d/2+sqrt(3*a)+1e-12
        assert margin(l,d,a)<=1e-12
    # Ideal table, direct projection and a reconstructed Choi matrix.
    l,d,a=score([t],[np.zeros(3)])
    close([l,d,a],np.array([1.,0.,0.]))
    assert margin(l,d,a)>.74
    def state(x):
        f=t@x
        return np.outer(f,f.conj())
    E=np.eye(3,dtype=complex)
    J0=np.zeros((3,3,4,4),complex)
    for i in range(3):J0[i,i]=state(E[i])
    for i in range(3):
        for j in range(i+1,3):
            m=(J0[i,i]+J0[j,j])/2
            J0[i,j]=state((E[i]+E[j])/sqrt(2))-m+1j*(state((E[i]+1j*E[j])/sqrt(2))-m)
            J0[j,i]=adj(J0[i,j])
    ket=t.T.reshape(-1)
    close(J0.transpose(0,2,1,3).reshape(12,12),np.outer(ket,ket.conj()))
    print('1000 single-input completions allowed. Fixed operation excluded even with common attenuation.')
    print('501 product-normal tests. Largest allowed pure overlap ratio 7/8 in the zero-AA relaxation.')
    print('500 Gaussian ensembles within both leakage inequalities. Nine settings reconstructed the target.')
    print('Synthetic independent trials, target, other AB, AA, lower linear margin at 95 percent')
    for n,r,b,u in ((9000,3000,0,0),(30000,10000,0,0),(30000,10000,1,8),(90000,30000,14,0)):
        print(n,r,b,u,'%.7f'%fixed(n,r,b,u))
    assert fixed(9000,3000,0,0)<0 and fixed(30000,10000,0,0)>0
    assert fixed(30000,10000,1,8)<0
if __name__=='__main__':main()
