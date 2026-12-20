"""Six limiting velocities, three axes, and a charged wave.
All endpoint prices are computed by diagonalizing the input matrices.
A second sector with unit front is used in the two-axis control.
"""
import csv
import numpy as np
X,Y,Z=np.array([[0.,1.],[1.,0.]]),np.array([[0.,-1j],[1j,0.]]),np.diag([1.,-1.])
I=np.eye(4)
G=np.array([np.kron(X,P) for P in (X,Y,Z)])
T=np.kron(Z,np.eye(2))
axes=np.eye(3)
L=np.array([[1.1,.25,-.08],[0,.9,-.15],[0,0,1.25]])
u=np.array([.17,-.1,.08])
a=np.array([.24,.1,-.19])
b=.23


def dot(p,A):
    return np.einsum('...i,ijk->...jk',p,A)


def norm(H):
    return np.max(abs(np.linalg.eigvalsh(H)))


def model(W,shift,bias,m,t):
    Y=np.array([dot(W@n,G) for n in axes])
    A=Y+t[:,None,None]*I
    B=bias*I+dot(shift,Y)+m*T
    return A,B


def pair(values,points,v):
    # Lowest positive particle price and highest negative signed price.
    # Their difference is the minimum over ALL opposite-charge pairs.
    x=values-(points@v)[:,None]
    upper=x[values>=0].min()
    lower=x[values<0].max()
    return upper-lower,(upper+lower)/2


def main():
    C=L.T@L
    A,B=model(L,a,b,1.,u)
    rng=np.random.default_rng(2309)
    U,_=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
    A=U@A@U.conj().T
    B=U@B@U.conj().T
    # Recover drift, quadratic form, offsets and mass directly in a new basis.
    t=np.array([(x[0]+x[-1])/2 for x in np.linalg.eigvalsh(A)])
    W=A-t[:,None,None]*I
    recovered=np.einsum('ijk,lkj->il',W,W).real/4
    h=np.einsum('ijk,kj->i',W,B).real/4
    bias=np.trace(B).real/4
    shift=np.linalg.solve(recovered,h)
    M=B-bias*I-dot(shift,W)
    assert np.allclose(t,u) and np.allclose(recovered,C)
    assert abs(bias-b)<1e-13 and np.linalg.norm(shift-a)<1e-13
    assert norm(M@M-I)<1e-13
    assert norm(W@M+M@W)<1e-13
    for i,V in enumerate(W):
        for j,J in enumerate(W):
            assert norm(V@J+J@V-2*recovered[i,j]*I)<1.e-13
    print("Recovered drift",t,"energy shift",round(bias,10),"momentum shift",shift)
    # Independently infer the limiting velocities as derivatives of the
    # fastest projected eigenvalues at the axes. Hold out all diagonals.
    def speed(p):
        return np.linalg.eigvalsh(dot(p,A))[-1]
    def velocity(p):
        h=.0001
        return np.array([(speed(p+h*v)-speed(p-h*v))/(2*h) for v in axes])
    vp=np.array([velocity(v) for v in axes])
    vm=np.array([velocity(-v) for v in axes])
    drift=(vp+vm).mean(axis=0)/2
    width=np.diag(vp-vm)/2
    fitted=width[:,None]*(vp-vm)/2
    assert np.max(abs((vp+vm)/2-drift))<1e-9
    errors=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        for sign in [1,-1]:
            n=(axes[i]+sign*axes[j])/np.sqrt(2)
            predicted=drift@n+np.array([-1,1])*np.sqrt(n@fitted@n)
            actual=np.array([-speed(-n),speed(n)])
            errors.extend(abs(predicted-actual))
            if i==0 and j==1 and sign==1:
                print("First diagonal, axis prediction",predicted,"direct",actual)
    assert max(errors)<1e-8
    print("12 held-out projections, maximum absolute error %.6g"%max(errors))
    # The grid includes all 6 endpoints for each centre, plus off-axis samples.
    rows=[]
    for R in (2.,4.,8.,16.,32.,64.):
        centres=np.vstack([np.zeros(3),axes])
        vec=rng.normal(size=(30,3))
        pts=np.vstack([centres]+[centres+s*R*n for n in axes for s in [-1,1]]
                      +[R*vec/np.linalg.norm(vec,axis=1)[:,None]])
        vals=np.linalg.eigvalsh(B+dot(pts,A))
        assert vals.shape==(58,4)
        expect=np.sqrt(1+np.linalg.norm((pts+a)@L.T,axis=1)**2)
        assert np.max(abs(vals[:,0]-(pts@u+b-expect)))<1e-12
        assert np.max(abs(vals[:,3]-(pts@u+b+expect)))<1e-12
        for i,n in enumerate(axes):
            c=np.sqrt(C[i,i])
            for factor in [1.,.99]:
                vel=np.array([u+sign*factor*(C@n)/c for sign in [1,-1]])
                margins,mu=np.array([pair(vals,pts,v) for v in vel]).T
                assert min(margins)>0
                err=max(abs(mu-(b+(vel-u)@a)))
                eps=(1-factor)*c
                cap=eps*2*c
                slopes=A[i]-vel[:,i,None,None]*I
                D2=slopes[0]@slopes[1]
                dmin,dmax=np.linalg.eigvalsh(D2)[[0,-1]]
                assert dmax<=cap+1e-10
                for j,z in enumerate(centres):
                    Bz=B+dot(z,A)-(mu+vel@z)[:,None,None]*I
                    D0=Bz[0]@Bz[1]
                    D1=Bz[0]@slopes[1]+slopes[0]@Bz[1]
                    for s in [-1,1]:
                        prod=(Bz[0]+s*R*slopes[0])@(Bz[1]+s*R*slopes[1])
                        assert np.linalg.eigvalsh(prod)[0]>-1e-9
                        assert norm(prod-D0-s*R*D1-R**2*D2)<1e-9
                    H=norm(D0)
                    limit=H/R+R*cap
                    assert dmin>=-H/R**2-1e-10 and norm(D1)<=limit+1e-9
                    rows.append(['calibrated',R,i,factor,j,*margins,*mu,err,dmin,dmax,
                                 norm(D1),limit])
    # Add a block whose speed in the third direction is 0.8. Purely
    # in-plane observer velocities cannot rule it out, even off axis.
    V,D=model(np.diag([1.,1.,.8]),np.zeros(3),0.,1.,np.zeros(3))
    for R in (1.,2.,4.,8.,16.,32.):
        pts=np.vstack([R*axes,-R*axes])
        E=np.linalg.eigvalsh(D+dot(pts,V))
        for i,n in enumerate(axes):
            gaps,mu=np.array([pair(E,pts,w) for w in (n,-n)]).T
            if i<2:
                assert min(gaps)>0
            else:
                assert abs(gaps[0]-2*(np.hypot(1,.8*R)-R))<1e-12
                if R>=2: assert max(gaps)<0
                if R==2: print("First two axes pass, third-axis pair margin",gaps[0])
            rows.append(['two_axes',R,i,1.,0,*gaps,*mu]+['']*5)
    with open('axes.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['model','R','axis','factor','center','margin_plus','margin_minus',
                    'mu_plus','mu_minus','offset_error','quadratic_min','quadratic_max',
                    'linear_norm','linear_bound'])
        w.writerows(rows)
    print("PASS  144 polynomial cases and 18 directional controls.")


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    main()
