"""Classical 3D dilute-gas model. Synthetic event pairs, no measured data.
Solve ordinary energy and momentum conservation only. The energy current
is a separate output. A local finite graph includes both event directions.
"""
import csv
import numpy as np

C=np.array([[1.4,.16,-.22],[.16,.9,.08],[-.22,.08,1.15]])
M=np.diag([1.35,1/1.35,1.])
D=M@C@M
def dot(u,v):return np.einsum('...i,...i->...',u,v)
def state(p,m,C,d):
    cp=p@C.T
    z=np.sqrt(m*m+dot(p,cp))
    # E=f(z), f'>0 and f''≥0, f'(m)=1, so the rest Hessian is unchanged.
    E=z+d*(z-m)**2/z
    v=((1+d*(1-(m/z)**2))/z)[...,None]*cp
    return E,v,E[...,None]*v

def sample(rng,n):
    def unit():
        u=rng.normal(size=(n,3))
        return u/np.linalg.norm(u,axis=1)[:,None]
    p=unit()*rng.uniform(.3,3,size=(n,1))
    u=unit()
    return p,u

def event(p,u,projectile,target):
    E,v,J=state(p,*projectile)
    eps,v0,j0=state(0*p,*target)
    # Transfer along a direction with positive incident component,
    # bounded away from grazing. Find the *other* root by convexity.
    orient=v/np.linalg.norm(v,axis=1)[:,None]
    u=np.where((dot(v,u)<0)[:,None],-u,u)+.2*orient
    u/=np.linalg.norm(u,axis=1)[:,None]
    def move(a):
        q=a[:,None]*u
        return state(p-q,*projectile)[0]+state(q,*target)[0]-E-eps
    lo=np.zeros(len(p))
    hi=16+0*lo
    assert min(move(hi))>0
    for _ in range(60):
        z=(lo+hi)/2
        positive=move(z)>0
        lo=np.where(positive,lo,z)
        hi=np.where(positive,z,hi)
    q=hi[:,None]*u
    K,v3,j=state(p-q,*projectile)
    L,v4,k=state(q,*target)
    errE=abs(E+eps-K-L)
    errP=np.linalg.norm(p-(p-q+q),axis=1)
    assert min(hi)>.01 and max(errE)<1e-13 and max(errP)<1e-14
    beta=.9
    a=np.exp(-beta*E)*np.exp(-beta*eps)
    b=np.exp(-beta*K)*np.exp(-beta*L)
    rev=abs(a-b)/a
    assert max(rev)<1e-13
    dj=J+j0-j-k
    # Arbitrary normalized positive event weights, not a kinetic rate.
    weights=a/sum(a)
    norm=np.linalg.norm(dj,axis=1)
    matrix=(dj.T*weights)@dj
    assert abs(np.trace(matrix)-weights@(norm**2))<2e-13
    # For the fit, keep only kinetic readings and the three velocity components.
    offset=(E-projectile[0])[:,None]*v+(eps-target[0])[:,None]*v0-(
            (K-projectile[0])[:,None]*v3+(L-target[0])[:,None]*v4)
    columns=np.stack([v-v3,v0-v4],axis=2)
    return hi,errE,errP,rev,norm,weights,matrix,columns,offset

def run():
    rng=np.random.default_rng(30571)
    p,u=sample(rng,512)
    assert abs(np.linalg.det(D)/np.linalg.det(C)-1)<1.e-13
    rows=[]
    for tag,pa,tb in [
      ('common',(1.,C,0.),(1.4,C,0.)),
      ('other_cone',(1.,D,0.),(1.4,C,0.)),
      ('same_rest',(1.,C,.2),(1.4,C,.2)),
      ('weak_change',(1.,C,.002),(1.4,C,.002))]:
        hi,dE,dP,db,dj,w,B,S,z=event(p,u,pa,tb)
        mass,_,rank,sig=np.linalg.lstsq(S[:256].reshape(-1,2),-z[:256].ravel(),rcond=None)
        assert rank==2
        resid=np.linalg.norm(S@mass+z,axis=1)
        hold=np.sqrt(np.mean(resid[256:]**2))
        if tag=='common':
            assert max(abs(mass-[1,1.4]))<1.e-13 and hold<1.e-13
        elif tag=='weak_change':
            # The offset shift +2 d m hides all terms linear in d.
            # J_shift=[(1+d)^2 - d^2(m/z)^4] C p acts on each leg.
            shifted=np.linalg.norm((S@np.array([1.004,1.4056])+z)[256:])/16
            assert 0 < hold <= shifted < 2.e-6
            print('analytic shift, check RMS',shifted)
        else:assert hold>1.e-3
        print(tag,'inferred rest offsets',*mass,'held-out RMS',hold,'condition',sig[0]/sig[1])
        if tag=='common':assert max(dj)<1.e-13
        else: assert np.linalg.eigvalsh(B)[0]>1.e-10
        print(tag,'worst balance gap %.5g'%max(db),'current RMS %.8g'%np.sqrt(np.trace(B)),
              'peak %.6g'%max(dj),'lowest matrix eigenvalue %.5g'%np.linalg.eigvalsh(B)[0])
        for i in range(len(p)):
            rows.append([tag,i,*p[i],hi[i],dE[i],dP[i],db[i],dj[i],w[i],
                         'train' if i<256 else 'check',*S[i,:,0],*S[i,:,1],*z[i],*mass,resid[i]])
    with open('collisions.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['case','event','p1','p2','p3','transfer','energy_gap','momentum_gap',
                    'relative_balance_error','current_gap','weight','role',
                    'dv1a','dv1b','dv1c','dv2a','dv2b','dv2c','z1','z2','z3',
                    'fit_mass1','fit_mass2','fit_gap'])
        w.writerows(rows)
    print("PASS  2048 elastic collisions, including matched rest curvature and different cones.")
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
