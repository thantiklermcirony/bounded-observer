"""R225. Simulated finite work / signal certificates in a tilted chart."""
import numpy as np

A=np.array([[1.2,.15,-.1],[.05,.83,.11],[.18,0.,1.04]])
c=np.array([.13,-.07,.06])
assert np.linalg.norm(np.linalg.solve(A,c))<1
G=A@A.T
e=np.eye(3)
pairs=[(0,1),(0,2),(1,2)]
dirs=list(e)+[e[i]+e[j] for i,j in pairs]
target=np.array([1.,-2.,.5])

def exact(d):
    return c@d+np.linalg.norm(A.T@d)

def run(m,delta,eps):
    # Simulate a cell location and one pulse vector per direction.
    # Ellipsoid truth used only here and for post-hoc coverage checks.
    dd=np.array([s*v for v in dirs for s in (1,-1)])
    s=np.array([1/exact(v) for v in dd])
    w=np.array([A.T@v/np.linalg.norm(A.T@v) for v in dd])
    z,wt=np.polynomial.legendre.leggauss(m+2)
    q=wt*(1+z)**(2*m)
    mean=(q@z)/sum(q)
    assert abs(mean-m/(m+1))<1e-12
    data=c+mean*w@A.T
    # A deterministic bounded perturbation, independent of inference.
    data+=eps*.9*np.cos(np.arange(data.size)).reshape(data.shape)
    M=1/(s[:6].min()-delta)
    assert M>0
    lower=(data@dd.T).max(axis=0)-eps*np.abs(dd).sum(axis=1)
    upper=(1+M*delta)/s
    assert np.all(lower>0) and np.all(lower<=upper)
    assert np.all(lower<=[exact(v) for v in dd]) and np.all(upper>=[exact(v) for v in dd])
    lo,hi=lower.reshape(-1,2),upper.reshape(-1,2)
    cenL=(lo[:3,0]-hi[:3,1])/2
    cenU=(hi[:3,0]-lo[:3,1])/2
    sqL=lo.mean(axis=1)**2
    sqU=hi.mean(axis=1)**2
    L,U=np.diag(sqL[:3]),np.diag(sqU[:3])
    for k,(i,j) in enumerate(pairs):
        L[i,j]=L[j,i]=(sqL[k+3]-sqU[i]-sqU[j])/2
        U[i,j]=U[j,i]=(sqU[k+3]-sqL[i]-sqL[j])/2
    assert np.all((L<=G)&(G<=U)) and np.all((cenL<=c)&(c<=cenU))
    def interval(weights,low,high):
        l=weights*low
        u=weights*high
        return np.minimum(l,u).sum(),np.maximum(l,u).sum()
    cl,cu=interval(target,cenL,cenU)
    ql,qu=interval(np.outer(target,target),L,U)
    a=cl+np.sqrt(max(0.,ql))
    b=cu+np.sqrt(qu)
    assert a<=exact(target)<=b
    print(f"{m:3d}   {(upper-lower).max():.7f}     {(cenU-cenL).max():.7f}    {(U-L).max():.7f}    [{a:.6f}, {b:.6f}]")
    return b-a

if __name__=="__main__":
    print("Synthetic cells L1 tolerance 0.00020, transfer component error 0.00010.")
    print(" m   max width H   max width c  max width G  predicted H(1,-2,0.5)")
    widths=[run(m,.0002,.0001) for m in (3,15,63,127)]
    assert np.all(np.diff(widths)<0)
    print(f"Held-out true value {exact(target):.8f}. All interval checks passed.")
