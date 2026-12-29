"""R392. Two nonmixing sectors on one tape, plus a stationary reset cheat."""
import numpy as np

def trajectory(n,sector,seed):
    # Same device starts with an equiprobable classical sector and states
    # maximally mixed within each. Condition the simulation on its first draw.
    # Commands 0 Z, 1 X, 2 unit wait. Wait rates 0 or pi/2.
    rng=np.random.default_rng(seed)
    s=rng.integers(3,size=n)
    r=rng.random(n)
    out=np.zeros(n,int)
    z=x=0
    mx=mz=0
    for k,u in enumerate(s):
        mz+=z
        mx+=x
        if u==2:
            if sector: z,x=x,-z
        else:
            a=1 if 2*r[k]<1+(z if u==0 else x) else -1
            z,x=(a,0) if u==0 else (0,a)
            out[k]=a
    target=-sector
    # Word Z, unit wait, X has conditional product -1 in the moving sector.
    hits=(s[:-2]==0)&(s[1:-1]==2)&(s[2:]==1)
    score=np.mean(out[:-2][hits]*out[2:][hits])
    same=(s[:-1]==s[1:])&(s[:-1]!=2)
    assert min(out[:-1][same]*out[1:][same])==1
    assert abs(score-target)<.05
    assert max(abs(mx),abs(mz))/n<.025
    print("Sector %d. %d overlapping word starts, mean %.5f, limiting mean %d."%
          (sector,hits.sum(),score,target))
    print("Average X Z components %.5f %.5f. No repeat failures."%(mx/n,mz/n))


def entropy(rho):
    return -sum(x*np.log2(x) for x in np.linalg.eigvalsh(rho) if x>1e-12)


def cheat():
    X,Z=np.array([[0,1],[1,0]]),np.diag([1,-1])
    labels=((X,X),(Z,Z))
    f=[(np.eye(4)+np.kron(*p))/4 for p in labels]
    r=sum(f)/2
    post=[]
    for S,_ in labels:
        s=np.zeros((4,4))
        for a in (-1,1):
            P=(np.eye(2)+a*S)/2
            prob=np.trace(r@np.kron(P,np.eye(2)))
            s+=prob*np.kron(P,P)
            assert abs(prob-.5)<1e-12
            assert np.trace(np.kron(P,P)@np.kron(P,np.eye(2)))==1
        post.append(s)
        assert abs(entropy(r)-entropy(s)-.5)<1e-12
    assert np.array_equal(sum(post)/2,r)
    assert all(abs(np.linalg.norm(x-r,ord='nuc')-.5)<1e-12 for x in post)
    print("Reset model. Random average fixed, individual trace-norm changes 0.5.")
    print("Before %.4f bits. After each unread command %.4f bits."%(entropy(r),entropy(post[0])))


if __name__=='__main__':
    for sector in (0,1):
        trajectory(180000,sector,392+sector)
    cheat()
