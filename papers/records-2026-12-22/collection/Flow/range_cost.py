"""What can a finite list of readings say about the range of a wave filter?"""
from basis import *
from transport import chi,dictionary
def matrices(p):
    return np.einsum('nijab,ab->nij',p,h/s)
def envelope(M,b,ids,r,steps=96):
    # Signed combination at a grid, with uniform derivative padding. No step quadrature.
    t=np.linspace(0,r,steps+1)[None,:]
    a=b[:,None]*t
    c=np.cos(a)-1
    v=np.sin(a)
    motion=[1,2,3]
    ker={i:v if i in motion else c for i in ids}
    sizes={i:np.minimum(1.,b*r) if i in motion else np.minimum(2.,.5*(b*r)**2) for i in ids}
    deriv={i:b if i in motion else b*np.minimum(1.,b*r) for i in ids}
    u=r/(2*steps)
    A=max(np.max(abs(M[:,0,i]@ker[i]))+u*(abs(M[:,0,i])@deriv[i]) for i in ids)
    D=max(np.max(abs((ker[i].T*M[:,i,j])@ker[j]))+
          u*(abs(M[:,i,j])@(sizes[i]*deriv[j]+deriv[i]*sizes[j])) for i in ids for j in ids if j>=i)
    return A,D
def needed(A,D,inc):
    return inc/(A+sqrt(A*A+D*inc))
def budget(n,p):
    b=frequencies(n)
    M=matrices(p)
    base=M[:,0,0].sum()
    goal=score(y)-1
    print('nominal J, goal J (data within one quoted error)')
    print('%.6f %.6f'%(base,goal))
    print('fields R/chi linear quadratic minimum_gain')
    for ids in [[0,4,5],[0,1,2],[0,1,2,4,5],list(range(7))]:
        for denom in [1.,2.,4.,8.,16.,32.,64.]:
            e,f=envelope(M,b,ids,chi/denom)
            print(''.join(map(str,ids)),'%g %.6g %.6g %.6g'%(1/denom,2*e,f,needed(e,f,goal-base)))
    print('Total coefficient cost in respective coordinates')
    from refit import readfit,refits
    for config,(_,a) in zip(refits,readfit()):
        print(config[0],'%.5f'%sum(abs(a)))
    coeff=dictionary()[1]
    print('nu2 %.5f nu10 %.5f'%(abs(coeff[:,:7]).sum(),abs(coeff).sum()))
if __name__=='__main__':
    bs,z,n,p=make()
    budget(n,p)
