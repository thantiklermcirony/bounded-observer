"""Independent nonlinear replay. RK4 in scalar field displacement, Python standard library."""
from math import sqrt,exp
if not __debug__:raise RuntimeError("Assertions required")
d=.015
gamma=.0005
F0=1/3
M=1/1000
H=607/1920
kappa=1.5
def run(modes,xi,bg,law,mass2=0.,n=320,external=False):
    # K and gradient moments are computed from fields, not inferred from the identity.
    K0=sum(v for k,v in modes)
    p0=sqrt(247/9000+4*(H+1/12)*xi/3-K0/3)
    L=len(modes)
    state=[2.,sqrt(3),sqrt(3),H,1/12,1/12+xi,p0,0.]+[0.]*L+[sqrt(v) for k,v in modes]+[0.]*14
    residual=0.
    def rhs(x,z):
        nonlocal residual
        a,b,c,ha,hb,hc,m,t=z[:8]
        V=a*b*c
        th=ha+hb+hc
        F=F0*exp(-d*x)
        y2=1/(96*(V*F)**2)
        X=z[8:8+L]
        Vx=z[8+L:8+2*L]
        K=sum(v*v for v in Vx)
        W=sum((k*u/b)**2 for (k,w),u in zip(modes,X))
        Q=sum(u*u for u in X)
        U=sum(u*v for u,v in zip(X,Vx))
        chi=(1-x)**3
        eta=law[0]+law[1]*x+law[2]*x*x+gamma*chi
        etaprime=(law[1]+2*law[2]*x-3*gamma*(1-x)**2)/d
        D=eta*W/a**2
        P=m/(1+D)
        wedge=P*P*W/a**2
        assert P>0 and (1-eta*P*P/(a*a*F))>0
        # A fixed rest component and a variable-pressure component
        u1=.00075*(V/6)**(-bg)
        rho=(.00025+u1)/V
        p=bg*u1/V
        T=(1+D)*P**2+F*(K+W+y2+1/(96*a*a))+.2/a**2+mass2*Q
        if not external:
            residual=max(residual,abs(ha*hb+ha*hc+hb*hc-kappa*(T/2+rho)))
        g=(rho-p+mass2*Q)*.5
        rates=[-th*r+kappa*(v+g) for r,v in zip([ha,hb,hc],
              [(.2+F/96)/a**2,F*W,eta*wedge])]
        if external:rates=[.32+t,-.63*t,.5]  # do not impose Einstein
        dm=-th*m-.5*F*(y2+K-W-1/(96*a*a))+.5*etaprime*wedge
        acc=[(P-th)*v-((1-eta*P*P/(a*a*F))*(k/b)**2+mass2/F)*u
             for v,u,(k,w) in zip(Vx,X,modes)]
        # Independently accumulated moments. No unknown coefficient on the RHS of any read.
        A=[]; B=[]; Lm=[]
        for j in range(5):
            f=x**j*chi
            fp=((j*x**(j-1)*chi if j else 0.)-3*x**j*(1-x)**2)/d
            B.append(f*wedge*V/6)
            if j<4:
                A.append((f*F*(W-K)-fp*F*P*U-gamma*chi*f*wedge)*V/6)
                Lm.append(f*Q*V/6)
        obs=A+B+Lm+[V/6*gamma*chi**2*wedge]
        return [v*d/P for v in [a*ha,b*hb,c*hc]+rates+[dm,1.]+Vx+acc+obs]
    def step(z,c,v):return [q+c*j for q,j in zip(z,v)]
    for i in range(n):
        h=1/n; x=i/n
        k=rhs(x,state)
        l=rhs(x+h/2,step(state,h/2,k))
        m=rhs(x+h/2,step(state,h/2,l))
        p=rhs(x+h,step(state,h,m))
        state=[a+(b+2*c+2*e+g)*h/6 for a,b,c,e,g in zip(state,k,l,m,p)]
    A=state[-14:-10]; B=state[-10:-5]; Lm=state[-5:-1]
    return A,B,Lm,state[-1],state[7],residual

def solve(G,a):
    r=[list(row)+[v] for row,v in zip(G,a)]
    for i in range(len(a)):
        q=r[i][i]; assert abs(q)>1e-25
        r[i]=[v/q for v in r[i]]
        for j in range(len(a)):
            if i!=j:r[j]=[v-r[j][i]*w for v,w in zip(r[j],r[i])]
    return [row[-1] for row in r]

def trial():
    waves=[[(10,.01)],[(0,.01),(5,.005),(12,.005)],[(8,.008)]]
    errors=[]; constraints=[]; signals=[]
    for launch in waves:
        for xi in [-.00005,.00005]:
            for bg in [0.,.25,.8]:
                for eta in [0.,3.,12.]:
                    A,B,_,off,t,err=run(launch,xi,bg,[eta,0,0],n=260)
                    assert B[0]>2.33e-9 and 0<t<.137
                    assert abs(A[0]*32)<.3 and 8192*B[0]<.3
                    errors.append(abs(A[0]/B[0]-eta))
                    constraints.append(err); signals.append(B[0])
    print(len(errors),'launches. Coupling error %.3g, constraint error %.3g'%(max(errors),max(constraints)))
    assert max(errors)<1e-7 and max(constraints)<1e-8
    print('Actual denominator range %.5g to %.5g'%(min(signals),max(signals)))
    A,B,_,off,t,_=run(waves[0],0.,.25,[4.,0,0],n=640)
    print('Reading gains 32 and 8192. Phases %.9g %.9g'%(32*A[0],8192*B[0]))
    print('Corrected eta %.7f vs uncorrected %.7f'%(A[0]/B[0],(A[0]+off)/B[0]))
    assert off>0
    A,B,_,_,_,_=run(waves[0],0.,.25,[9.,0,0],n=500,external=True)
    assert abs(A[0]/B[0]-9)<1e-7
    print('Prescribed non-Einstein expansion, inferred eta %.7f'%(A[0]/B[0]))
    A,B,_,_,_,_=run([(0,.01)],0.,.25,[6.,0,0],n=500)
    assert B[0]==0 and abs(A[0])<1e-13
    print('Zero wave number: denominator vanishes, estimator refused.')

    law=[3.,4.,1.]
    for n in (400,800):
        A,B,_,_,_,_=run(waves[1],0.,.25,law,n=n)
        fit=solve([B[i:i+3] for i in range(3)],A[:3])
        assert A[1]/B[1]>A[0]/B[0]
        print('Quadratic,',n,'steps, two constant fits %.5f %.5f, recovered'% (A[0]/B[0],A[1]/B[1]),*('%.6f'%v for v in fit))
        assert max(abs(v-q) for v,q in zip(fit,law))<1e-4
    for n in (400,800):
        A,B,L,_,_,_=run(waves[0],0.,.25,[6.,0,0],.5,n)
        fit=solve([[B[i],-L[i]] for i in range(2)],A[:2])
        pred=fit[0]*B[2]-fit[1]*L[2]
        print('Omitted mass,',n,'steps, naive %.5f, recovered %.6f %.6f, held-out check'% (A[0]/B[0],*fit))
        assert abs(fit[0]-6)<1e-5 and abs(fit[1]-.5)<1e-5
        assert abs(pred-A[2])<1e-7*B[2] and abs(A[2]-A[0]/B[0]*B[2])>1e-3*B[2]
    print('PASS')
if __name__=='__main__':trial()
