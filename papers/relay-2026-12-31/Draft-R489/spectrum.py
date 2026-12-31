"""Cutoff certificate on unequal spectra. Synthetic inputs only."""
import numpy as np

rng=np.random.default_rng(489103)
norm=lambda x:np.linalg.norm(x,2)
cases=0
for n in range(2,22):
    for k in range(1,n):
        l=np.cumsum(rng.uniform(.7,1.3,n))
        s=rng.permutation([1]*k+[-1]*(n-k))
        u=rng.uniform(.4,1.2,n)
        for m in (-1,1):
            u[s==m]/=np.sqrt(2*np.sum(u[s==m]**2))
        v=s*u
        assert abs(v@u)<1e-12
        H=np.diag(l)
        D=np.outer(v,v)-np.outer(u,u)
        gap=l[:,None]-l
        np.fill_diagonal(gap,1)
        K=2*D/gap
        assert norm(H@K-K@H-2*D)<1e-12
        # Off-diagonal Cauchy block, with no small-value truncation.
        B=K[s==1][:,s==-1]
        W,z,T=np.linalg.svd(B,full_matrices=False)
        assert min(z)>1e-12
        J=np.zeros_like(K)
        J[np.ix_(s==1,s==-1)]=W@T
        J-=J.T.copy()
        X=J/gap
        S=z.sum()
        assert abs(np.linalg.svd(K,compute_uv=False).sum()/2-S)<2e-12
        assert norm(H@X-X@H-J)<1e-10
        assert abs(v@X@v-u@X@u-S)<2e-11
        assert norm(X.T-X)<1e-12
        start=S/(2*norm(X))
        assert 0<start<=1+1e-10
        for d in [start,start/3]:
            F=np.eye(n)*.5+(d/S)*X
            assert np.linalg.eigvalsh(F)[0]>=-1e-10
            assert np.linalg.eigvalsh(F)[-1]<=1+1e-10
            assert abs(norm(H@F-F@H)-d/S)<1e-10
            assert abs(v@F@v-u@F@u-d)<1e-10
        assert np.linalg.eigvalsh(.5*np.eye(n)+1.001*start*X/S)[0]<-1e-4
        cases+=1

print("Unequal spectra and every nonempty sign split through 21 occupied levels:",cases)
print("Polar certificate, threshold effect, contrast and infeasibility above the threshold passed.")
print("The last check concerns the polar candidate. Necessity uses the written proof.")
