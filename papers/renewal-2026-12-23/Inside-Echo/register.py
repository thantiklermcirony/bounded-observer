"""Check independent words, the role of pulses and the transfer to an initially random slot."""
from experiment import *
from itertools import product
def signals(m,make):
    H,A=make(m)
    f=law(H,A)
    gam=[f(j) for j in range(2*m)]
    slots=[-1j*a@b for a,b in zip(gam,gam[m:])]
    for z in slots:
        check(z@z,eye(len(z)))
        check(z,z.conj().T)
    return f,gam,slots
def history(rho,obs):
    if not obs:return [scalar(rho)]
    return sum((history(p,obs[1:]) for _,p in branches(obs[0],rho)),[])
def put(gam,w):
    m=len(gam)//2
    rho=eye(len(gam[0]))/len(gam[0])
    for j,s in enumerate(w):
        if s:
            rho=write(gam[j],gam[j+m],s,rho)
    return rho
def words():
    print('slots  test words  rank of Z list: full / rival   mean bit success: full / rival')
    for m in range(2,6):
        ranks=[]
        means=[]
        for make in [chain,rival]:
            f,g,z=signals(m,make)
            ranks.append(np.linalg.matrix_rank(np.stack(z).reshape(m,-1),tol=1e-8))
            scores=[]
            for w in product([1,-1],repeat=m):
                rho=put(g,w)
                for j,s in enumerate(w):
                    p=recall(g[j],g[j+m],s,rho)
                    if make==chain or j==m-1:check(p,1)
                    scores.append(p)
                if make==chain:check(scalar(rho@rho),1.)
            means.append(np.mean(scores))
            if make==rival:
                check(z,np.stack([z[0]]*m))
                check(means[-1],(1+1/m)/2)
        print('%4d %8d %16d %5d %19.6f %9.6f'%(m,2**m,*ranks,*means))
def holds():
    print('slots  bare five-read distributions    tagged source    unknown wait    middle-half minimum')
    for m in range(2,6):
        f,g,z=signals(m,chain)
        delays=[.04,.82,1.71,3.33,8.1]
        ps=[]
        qs=[]
        rho=put(g,[0]+[1]*(m-1))
        for s in (1,-1):
            rr=put(g,[0]+[s]*(m-1))
            ps.append(history(rr,[f(t) for t in delays]))
            qs.append(history(put(g,[s]*m),[f(t) for t in delays]))
            check(scalar(rr@rr),.5)
        check(*ps)
        check(*qs)
        check(ps[0],qs[0])
        for p,w in zip(ps[0],product([1,-1],repeat=len(delays))):
            check(p,.5*np.prod([(1+i*j*model(m,t-u))/2
              for i,j,u,t in zip(w,w[1:],delays,delays[1:])]))
        vals=[]
        for t in np.linspace(0,m,80,endpoint=False):
            a,b=f(t),f(t+m)
            v=recall(a,b,1,rho)
            p=(np.sinc(t)/np.sinc(t/m))**2
            check(v,1-p/2)
            check(model(m,t)**2+model(m,t+m)**2,p)
            check(recall(a,b,1,put(g,[1]*m)),1)
            vals.append(v)
        check(np.mean(vals),1-1/(2*m))
        assert min(vals[20:61])>=1-1/m**2-1e-10
        print('%4d     identical on 32 outcomes       rank 2       %.6f       %.6f'%(
            m,np.mean(vals),min(vals[20:61])))
def coherent():
    for m in (2,3,4):
        f,g,z=signals(m,chain)
        d=len(g[0])
        eyeD=eye(d)
        blank=(I+Z)/2
        E=eye(2*d)
        for s in (1,-1):
            A,B=g[1],g[1+m]
            measured=kron((eyeD+A)/2,I)+kron((eyeD-A)/2,X)
            ctrl=kron(pulse(B,s),blank)+kron(pulse(B,-s),I-blank)
            gate=ctrl@measured
            check(gate.conj().T@gate,E)
            check(act(gate,kron(eyeD/d,blank)),kron((eyeD+s*z[1])/d,I/2))
    print('One clean detector becomes random on writing one sign. Joint unitaries passed.')
if __name__=='__main__':
    words()
    holds()
    coherent()
