"""Direct effect span under primitive binary Lüders outcomes and commutator."""
import numpy as np

def frame(K,masks):
    n=len(K)
    filters=[]
    for m in masks:
        b=np.array([(j&m).bit_count()%2 for j in range(n)])
        filters.extend([np.outer(b,b),np.outer(1-b,1-b)])
    units=[np.eye(n)[[i]].T@np.eye(n)[[i]] for i in range(n)]
    B=[]
    def add(z):
        z=z.astype(complex)
        for _ in range(2):
            for q in B:z-=q*np.vdot(q,z).real
        norm=np.linalg.norm(z)
        if norm>1.e-8:
            assert norm>1.e-7
            B.append(z/norm)
    for z in units:add(z)
    for z in B:
        add(K@z-z@K)
        for f in filters:add(z*f)
    assert len(B)<=n*n
    return np.array(B)
def gibbs(H,b):
    e,v=np.linalg.eigh(H)
    w=np.exp(-b*(e-e.min())) if b>=0 else np.exp(-b*(e-e.max()))
    return (v*w)@v.conj().T/w.sum()
def data(B,R):
    return np.einsum('ijk,kj->i',B,R).real

def main():
    rng=np.random.default_rng(88)
    for n in range(2,9):
        r=(n-1).bit_length()
        filters=[m for m in range(1,1<<r) if m.bit_count()<=2]
        J=np.diag(np.ones(n-1),-1).astype(complex)
        K=J-J.T
        for typ in range(3 if n>2 else 2):
            f=K.copy()
            if typ==1:f[0,0]=1j
            if typ==2:f[0,-1]=f[-1,0]=1j
            g=np.exp(1j*rng.random(n)*6)
            f=g[:,None]*f*g[None,:].conjugate()+.3j*np.eye(n)
            B=frame(f,filters)
            assert len(B)==(n*n if typ else n*(n+1)//2)
            H=1j*f;R=gibbs(H,1.1)
            assert np.trace(R@H).real<np.trace(H).real/n-1.e-6
            reconstructed=np.einsum('i,ijk->jk',data(B,R),B)
            true=R if typ else g[:,None]*((g[:,None].conj()*R*g[None,:]).real)*g[None,:].conj()
            assert np.max(abs(reconstructed-true))<1.e-9
        print('labels',n,'real',n*(n+1)//2,'nonreal',n*n,'diagonal and cycle' if n>2 else 'diagonal')
    K=np.array([[0,-1],[1,0]],complex)
    B=frame(K,[1])
    for t in [0,.1,1,3.,10.,100.]:
        assert np.max(abs(data(B,gibbs(1j*K,t)-np.eye(2)/2)))<1.e-12
    print('two-level Gibbs equals mixed on all effects, six temperatures')
    A=np.diag(np.ones(2),-1).astype(complex)
    K=(A-A.T)/np.sqrt(2);H=1j*K;B=frame(K,[1,2,3])
    R=gibbs(H,1)
    for d in [0,.02]:
        S=R+d*H
        assert np.max(abs(data(B,R-S)))<1.e-12
        e,v=np.linalg.eigh(H)
        p=np.diag(v.conj().T@S@v).real
        assert p[0]>p[1]>p[2]>0
        defect=p[0]*p[2]-p[1]**2
        assert (abs(defect)<1.e-12)==(d==0)
        print('passive',' '.join('%.7f'%w for w in p),'defect %.7f'%abs(defect))
if __name__=='__main__':main()
