"""Exact rank-one variations and independent numerical gravitational medium checks."""
from itertools import product
import numpy as np
import sympy as s

def zero(x):
    assert s.factor(x)==0,x

def symbolic():
    r,t,z,p,u,v,w,q,l,h,B,H,J,g,j=s.symbols('r t z p u v w q l h B H J g j')
    U=s.Matrix([u,v])
    P=s.Matrix([p,q])
    M=s.eye(2)+r*(U*P.T+P*U.T)-r**2*l*U*U.T
    b=s.sqrt(s.expand(M.det()))
    zero(b.diff(r).subs(r,0)-U.dot(P))
    zero(b.diff(r,2).subs(r,0)+(l+P.dot(P))*U.dot(U))
    T,Q,V,V1,V2,W=s.symbols("T Q V V1 V2 W",positive=True)
    # Formula with general signs for V' and V'', ignoring positivity assumptions.
    L=-b*(V+V1*(2*r*w+r**2*l*W)+2*r**2*V2*w**2)
    u0=U.dot(P)
    target=l*(V*U.dot(U)-2*V1*W)+V*(p*v-q*u)**2+V*(u0-2*V1*w/V)**2-4*(V1**2+V*V2)/V*w**2
    zero(L.diff(r,2).subs(r,0)-target)
    F=s.sqrt(T*(T-Q))
    zero(F.diff(Q)**2+F*F.diff(Q,2))
    zero(2*(T-Q)*F.diff(Q,2)-F.diff(Q))
    print('Rank-one determinant expansion, signal Hessian and tension saturation passed')
    # Rotate signal axes to align Gamma with the first axis.
    A=H*l+B*(p*p+q*q)
    C=J*l+B*(p*p+q*q)
    block=s.Matrix([[A,0,B*p*g],[0,C,B*q*g],[B*p*g,B*q*g,l+B*g*g]])
    zero(block.det()-l*(A*C+B*g*g*(H*J*l+B*(H*p*p+J*q*q))))
    print('Full oblique determinant after orthogonal signal rotation passed')
    m,x=s.symbols("m x")
    zero(1-x*(1+B*(1-x)/(m+B*x))-m*(1-x)/(m+B*x))
    print('Spatial maximum at axial propagation passed')

def principal(omega,vec,L,a,T,Y):
    # Y[signal, index] lists derivatives as covectors (time, transverse, axial).
    g=Y[:,0]*omega-Y[:,1:]@vec
    Q=Y[:,0]@Y[:,0]-(Y[:,1:]**2).sum()
    h=np.sqrt(1-Q/T)
    B=L.prod()*T*h
    H=a*L**2+B
    p=vec[:2]
    ell=omega**2-vec@vec
    J=np.r_[p,g/(T*h*h)]
    D=np.r_[-p[1],p[0],0,0]
    return ell*np.diag(np.r_[H,[L.prod()/h]*2])+B*(np.outer(J,J)+np.outer(D,D))

def spectrum(vec,L,a,T,Y):
    P0,plus,minus=[principal(o,vec,L,a,T,Y) for o in (0,1,-1)]
    C=-P0
    A=(plus+minus)/2+C
    B=(plus-minus)/2
    assert np.linalg.eigvalsh(A)[0]>1e-7
    assert np.linalg.eigvalsh(C)[0]>1e-7
    Z=np.zeros_like(A)
    R=np.linalg.inv(np.linalg.cholesky(np.block([[A,Z],[Z,C]])))
    S=R@np.block([[-B,C],[C,Z]])@R.T
    values=np.linalg.eigvalsh(S)
    assert max(abs(values))<1+1e-11
    for sign in (-1,1):
        assert sum(abs(values-sign)<1e-8)>=2
    return values

def numerical():
    rng=np.random.default_rng(240229)
    # Differentiate the Lagrangian directly along rank-one variations.
    for i in range(72):
        L=rng.uniform(.55,1.9,2)
        a,T=rng.uniform(.8,1.3,2)
        k=rng.normal(size=4)
        k/=np.linalg.norm(k)
        Y=rng.normal(size=(2,4))*.07
        U=rng.normal(size=4)*.25
        X=np.zeros((2,4));X[:,1:3]=np.diag(L)
        eta=np.diag([1,-1,-1,-1])
        def lag(e):
            rods=X+e*np.outer(U[:2]*L,k)
            M=-rods@eta@rods.T
            waves=Y+e*np.outer(U[2:],k)
            return -a*np.trace(M)/2-np.sqrt(np.linalg.det(M)*T*(T-np.trace(waves@eta@waves.T)))
        h=.0015
        fd=(-lag(2*h)+16*lag(h)-30*lag(0)+16*lag(-h)-lag(-2*h))/(12*h*h)
        formula=U@principal(k[0],k[1:],L,a,T,Y)@U
        assert abs(fd-formula)<4e-8,(fd,formula)
    print(72,'direct five-point Hessian tests including off-axis backgrounds passed')
    trials=0
    for L,load,ratio in product([(1,1),(.15,2),(3,.25)],(0,.2,.75,.999),(.1,.5,.99)):
        L=np.array(L,dtype=float)
        a,T=1.35,.72
        for j in range(31):
            v=rng.normal(size=3);v/=np.linalg.norm(v)
            for k in [v,[1.,0.,0.],[0.,0.,1.]]:
                k=np.asarray(k)
                K=np.sqrt(T*load*np.array([ratio,1-ratio]))
                Y=np.array([[K[0],0,0,-K[0]],[K[1],0,0,K[1]]])
                roots=spectrum(k,L,a,T,Y)
                if L[0]==L[1]:
                    speed2=a/(a+T)
                    ss=speed2*(k[0]**2+k[1]**2)+k[2]**2
                    w=np.roots([1+load,-2*k[2]*load*(1-2*ratio),load*k[2]**2-ss])
                    expect=np.sort([-1,-1,1,1,-np.sqrt(ss),np.sqrt(ss),*w])
                    np.testing.assert_allclose(roots,expect,rtol=0,atol=1e-10)
                trials+=1

    for _ in range(320):
        k=rng.normal(size=3);k/=np.linalg.norm(k)
        spectrum(k,rng.uniform(.6,1.7,2),1.,1.,rng.normal(size=(2,4))*.04)
    print(trials,'balanced and unbalanced spectra, including repeated roots, passed')
    print('320 additional perturbed-background spectra passed')
    print('Balanced E/T    axial slow c^2    transverse slow c^2    shear c^2')
    for load in (0,.25,.5,.9,.99,.999):
        K=np.sqrt(load/2)
        Y=np.array([[K,0.,0.,-K],[K,0.,0.,K]])
        r=spectrum(np.array([0.,0.,1.]),np.ones(2),1.,1.,Y)
        v=spectrum(np.array([1.,0.,0.]),np.ones(2),1.,1.,Y)
        assert abs(r[4]**2-(1-load)/(1+load))<1e-12
        assert abs(v[4]**2-.5/(1+load))<1e-12
        print('%8.3f         %.8f        %.8f            %.8f'%(load,r[4]**2,v[4]**2,v[5]**2))

if __name__=='__main__':
    symbolic()
    numerical()
