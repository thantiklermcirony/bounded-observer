"""Floating point diagnostics only. Full small tests and an unrounded large run."""
from direct import Physical, Lifted, pulse, overlap, check
from prepare import packet
from collections import defaultdict
import numpy as np


def project(w,s):
    y=w.reshape(20,-1,2,2,2,2)
    return ((y-s*y.swapaxes(2,3))/2).reshape(w.shape)


def small():
    n,d=18,8
    p=Physical(n,(d,d+1,d+3,d+5),False)
    f,g,_=pulse(n,.55)
    for s in (1,-1):
        w,_=p.launch(f,g,s,np.array([1,-1])/np.sqrt(2),pair=True)
        history=[]
        for t in range(181):
            if t%19==0:
                # Omit source and one detector.
                for ix in [0,1]:
                    state=w.reshape(20*n,2,2,2,2).transpose(
                        0,3,1+ix,2-ix,4).reshape(-1,4)
                    rho=state.T@state.conj()
                    check(rho,np.diag(np.diag(rho)))
            history.append(w)
            w=p.step(w)
        lower=[]
        seq=[]
        for t in range(72,109,4):
            guarded=project(history[t],s).reshape(20,n,2,2,2,2)
            mass=(abs(guarded[:,3:d-3,:,:,int(s<0),0])**2).sum()
            branch=history[t-2]
            for r in range(5):
                branch=project(branch,s)
                if r<4:
                    branch=p.step(branch)
            prob=np.vdot(branch,branch).real
            assert prob>=mass-1.e-11 and mass>1.e-8
            lower.append(mass)
            seq.append(prob)
        print("small ring %+d  10 five-read schedules  max protected %.6f  min surplus %.6f"
              %(s,max(lower),min(y-x for x,y in zip(lower,seq))))


def large(s):
    n=256
    N=10*n+37
    d=5*n
    active=(d,d+1,d+3)+tuple(range(d+5,d+37))
    g,j=(x[0]+1j*x[1] for x in packet(n,2*N,3*n,1<<37,True))
    branches=[Lifted(N,active,q,s,g[:,:N],j[:,:N],1.,True) for q in (1,-1)]
    for b in branches:
        b.prepare()
        z=np.linalg.norm(b.amplitudes())
        b.g/=z
        b.j/=z
        for _ in range(64*n):
            b.step()
        b.prepare()
    a,b=branches
    dens=np.stack([(abs(x.amplitudes())**2).sum(axis=(0,1))/2 for x in branches])
    check(dens.sum(axis=1),np.array([.5,.5]))
    cross=overlap(a,b).real
    mass=dens.sum(axis=0)
    singlet=(mass+cross)/2
    singlet[[d+1,N+d+1]]=0
    success=(singlet if s==1 else mass-singlet).sum()
    assert success>.998
    # Basis patterns change only on crossing active sites.
    result=defaultdict(float)
    edges=(0,)+tuple(x+1 for x in active)+(N,)
    for z0 in (0,N):
        for i,(u,v) in enumerate(zip(edges,edges[1:])):
            for q,branch in enumerate(branches):
                key=tuple(t*(-1 if ((k<i)!=(z0==N)) else 1)
                          for k,t in enumerate(branch.word) if k!=2)
                result[key]+=dens[q,z0+u:z0+v].sum()
    check(sum(result.values()),1.)
    print("large ring %+d  exchange %.9f  restored lead %.9f"%(s,success,mass[:d].sum()))
    return result


def best(p,q,subset):
    diff=defaultdict(float)
    for key in sorted(p.keys()|q.keys()):
        diff[tuple(key[i] for i in subset)]+=p[key]-q[key]
    return .5+.25*sum(abs(x) for x in diff.values())


if __name__=="__main__":
    small()
    p,q=large(1),large(-1)
    for label,subset in [("one cell",[0]),("one and mirror",list(range(1,34))),
                         ("all signs except source",list(range(34)))]:
        acc=best(p,q,subset)
        assert .5<=acc<=.501605755
        print("large ring, equal prior, %s  %.9f"%(label,acc))
