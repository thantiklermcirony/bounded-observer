"""R229. Eight quantized wave amplitudes, 45 active tags, mean gravity.
Taylor enclosures use python-flint 0.9.0. No other programs are needed.
"""
from flint import arb as R, acb as C, arb_series as S, ctx
ctx.prec = 128
ctx.cap = 20
I = C(0,1)
mult = (2,3,3)
branches = (-3,-1,1,3)
pairs = ((1,0),(2,1),(3,2),(3,0))
tags = 15

def prep(angle,N,passive):
    M=2*N
    e=R(0) if passive else R(tags)/N
    z=R(1)/(2*M)
    v=-R('.18')*angle.cos()-R('.2')*R(3).sqrt()*angle.sin()
    w= R('.2')*angle.cos()-R('.18')/R(3).sqrt()*angle.sin()
    # Moments of initial displacements, then the same with packet widths.
    bare=[(R('1.36'), R('.0625')+v*v, R('.25')+R('.6')*v),
          (R('.48'), R(0), R(0)), (R('.48'),3*w*w,R('1.2')*w)]
    coeff=[(a+k*z,b+k*z,c) for k,(a,b,c) in zip(mult,bare)]
    rho=((1+R('.3')*(R(1)/2).root(3)+(R('2.32')+8*z)/2)/2
           +(R('.2149')+R('2.32')+R('1.44')+25*z)/2)
    y=list(map(R,[1,1,(3*rho).sqrt(),0,1,0,0,0,0,0] + ([1,0,0,1]+[0]*12)*3))
    power=[[R(1),e*s,(e*s)**2,(e*s)**3] for s in branches]
    weights=list(map(R,[1,3,3,1]))
    return y,(M,e,bare,coeff,power,[a/8 for a in weights])

def sq(u,v,B):
    return u*(u*B[0]+v*(2*B[2]))+v*v*B[1]

def cross(u,v,x,y,B):
    return u*(x*B[0]+y*B[2])+v*(x*B[2]+y*B[1])

def polys(c,h):
    a,b,d,r=c
    return a*h[0]+b*h[1]+d*h[2]+r*h[3]

def rhs(t,Y,data,alt,taper,diagnose=False):
    M,e,bare,coef,powers,weights=data
    e2=e*e
    ip,im,th,d,q,p=Y[:6]
    U=t*t*t
    J=1/U
    n=J/2
    if taper:
        s=16*t-23
        W=1-s*s*(3-2*s)
        Wp=96*s*(s-1)
    else:
        W,Wp=R(1),0
    phase=[0]*4
    # shift is the correlation of the wave square with the active occupation.
    shift=0
    kinetic=0
    a2=[]
    amps=[]
    for j,om in enumerate((0,(ip+2*im)/3,(4*ip+2*im)/3)):
        block=Y[10+j*16:26+j*16]
        a,b,c,l=[block[h::4] for h in range(4)]
        B=coef[j]
        xx=0
        loc=[]
        for power,wt in zip(powers,weights):
            x,y,z,r=[polys(h,power) for h in (a,b,c,l)]
            val=wt*sq(x,y,B)
            xx+=val
            shift+=val*power[1]
            kinetic+=wt*sq(z,r,B)
            loc.append((x,y))
        a2.append(xx)
        for k,(s,r) in enumerate(pairs):
            phase[k]+=cross(*loc[s],*loc[r],bare[j])
        k=U*(1+om)+R('.5')
        for i in range(4):
            # Multiply a cubic by the branch variable and reduce modulo
            # (x^2-e^2)(x^2-9e^2) to propagate all four solutions exactly.
            def times(h):
                if i==0: return -9*e2*e2*h[3]
                if i==2: return h[1]+10*e2*h[3]
                return h[i-1]
            amps.extend([c[i]*J,l[i]*J,-k*a[i]-W*times(a)/2,-k*b[i]-W*times(b)/2])
    kinetic*=J*J
    sp=ip*(a2[1]+4*a2[2])/3
    sm=im*(a2[1]+a2[2])/3
    X=sum(a2)
    tr=n*(1+(X+(W+t*Wp)*shift)/2)-kinetic+sp+2*sm+2*X
    ric=5*(1-q) if alt else -tr
    if diagnose:
        B=R('.3')*(R(1)/2).root(3)/(2*t**4)
        rho=n*(1+(X+W*shift)/2)+B+(kinetic+X+sp+2*sm)/2
        res=q*(th*th-d*d)/3+th*p-(ric*ric/20 if alt else 0)-rho
        return res,ip*im**2*U**2-1,shift
    out=[-2*ip*(th+2*d)/3,-2*im*(th-d)/3,-(ric+(4*th*th+2*d*d)/3)/2,
       (sp-sm-p*d)/q-th*d,p,(tr+ric)/3-th*p if alt else p*0]
    lapse=3/(th*t)
    return [z*lapse for z in out+[W*f for f in phase]+amps]
def coefficients(u,y,params,k):
    out=[S([v],k+1) for v in y]
    for j in range(k):
        dy=rhs(S([u,1],j+1),[S(v,j+1) for v in out],*params)
        for val,d in zip(out,dy):
            val[j+1]=d[j]/(j+1)
    return out

def box(u,y,step,params):
    T=R(0).union(step)
    X=y
    for _ in range(14):
        assert all(X[i]>0 for i in (0,1,2,4))
        bound=[a+T*b for a,b in zip(y,rhs(u+T,X,*params))]
        if all(b.contains_interior(v) for b,v in zip(X,bound)):
            return X
        X=[a.mid()+R(0,R('1.3')*a.rad()+R('1e-18')) for a in bound]
    raise ValueError((u,step))


def pack(Y,j):
    vals=Y[10+j*16:26+j*16]
    return [C(a,b) for a,b in zip(vals[::4],vals[1::4])], [C(a,b) for a,b in zip(vals[2::4],vals[3::4])]

def match(Y,j,powers,s,r):
    a,b=pack(Y,j)
    H=[(x+y)/2 for x,y in zip(powers[s],powers[r])]
    D=[(x-y)/2 for x,y in zip(powers[s],powers[r])]
    f,l,g,m=polys(a,H),polys(b,H),polys(a,D),polys(b,D)
    Gamma=1-2*(g.conjugate()*m).imag-I*(f.conjugate()*m-g.conjugate()*l).real
    return f,l,g,m,Gamma

def solve(alt,N,angle,steps=32,k=10,passive=False):
    Y,data=prep(angle,N,passive)
    step=R(1)/steps
    assert steps%16==0 and k+1 < ctx.cap
    for i in range(steps//2):
        t=1+step*i
        params=(data,alt,16*i>=7*steps)
        X=box(t,Y,step,params)
        for j in range(3):
            for s,r in pairs:
                assert match(X,j,data[4],s,r)[4].real>0
        poly=coefficients(t,Y,params,k-1)
        remainder=coefficients(t+R(0).union(step),X,params,k)
        Y=[]
        for f,b in zip(poly,remainder):
            val=b[k]
            for j in reversed(range(k)):val=f[j]+step*val
            Y.append(val)
        for v in rhs(t+step,Y,*params,diagnose=True)[:2]: assert v.contains(0)
        for j in range(3):
            a,b=pack(Y,j)
            for w in data[4]:
                assert (polys(a,w).conjugate()*polys(b,w)).imag.contains(1)
    return Y,data

def contrast(Y,data,alt,offset=R(0)):
    M,e,bare,coef,powers,weights=data
    assert e>0
    Q=[]
    for k,(s,r) in enumerate(pairs):
        factor=(branches[s]-branches[r])//2
        chi=(I*factor*(tags*(R('.9745')-Y[6+k]))).exp()
        for j in range(3):
            f,l,g,m,Gamma=match(Y,j,powers,s,r)
            positive=(l+m)/(f+g)
            negative=((l-m)/(f-g)).conjugate()
            Z,D=positive-negative,positive+negative
            gg=sq(g.real,g.imag,bare[j])
            mm=sq(m.real,m.imag,bare[j])
            gm=cross(g.real,g.imag,m.real,m.imag,bare[j])
            K=(Z*gg-(4*mm-4*D*gm+D*D*gg)/Z)/2
            chi *= (I*M*K).exp()/Gamma.sqrt()**mult[j]
        Q.append(chi)
    # Each of three separate offsets can lie anywhere in the same
    # centred interval. Three signed offsets lie in the tripled interval.
    score=(3*(I*offset).exp()*(Q[0]+2*Q[1]+Q[2])-(3*I*offset).exp()*(3*Q[1]+Q[3]))/8
    return (1+(-score.real if alt else score.real))/2,[abs(z) for z in Q]


# Independent proper-time, full-matrix floating check at the two nominal points.
import numpy as np
import itertools as it
from scipy.integrate import solve_ivp

def matrix_check(N,al,score_ref,coherence_ref,th_ref):
    M=2*N
    group=np.array([3,1,1,-1,1,-1,-1,-3])
    signs=np.array(list(it.product((1,-1),repeat=3)))
    assert (group==np.sum(signs,1)).all()
    eta=15*group/N
    initpos=np.array([1.,.6]+[.4]*6)
    initvel=np.array([.25,-.18]+[0]*3+[.2]*3)
    K=np.array([[0,0,0]]*2+[[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1]])
    i3=np.eye(3)
    def metric(h,B,q,p,F,D):
        H=np.linalg.inv(h)
        U=np.sqrt(np.linalg.det(h))
        n=.5/U
        t=U**(1/3)
        s=max(0,min(1,16*t-23))
        W=1-3*s*s+2*s**3
        Wd=96*s*(s-1)
        A=F.real*initpos+F.imag*initvel
        P=D.real*initpos+D.imag*initvel
        Asq=A*A+abs(F)**2/(2*M)
        Vsq=(P*P+abs(D)**2/(2*M))/U**2
        omega=((K@H)*K).sum(1)
        S=(K.T*Asq.mean(0))@K
        Bth=.3*n**(4/3)
        pot=np.mean(np.sum(Asq,1)*(1+eta*W))*n/2
        pres=Bth/3-n*t*Wd*np.mean(np.sum(Asq,1)*eta)/6
        rho=n+Bth+pot+(Vsq.mean(0).sum()+Asq.mean(0).sum()+np.trace(H@S))/2
        tr=n+Bth+pot-3*pres-Vsq.mean(0).sum()+2*Asq.mean(0).sum()+np.trace(H@S)
        if al:
            R=5*(1-q)
            f=R-.1*R*R
            pp=(tr+R)/3-np.trace(B)*p
        else:
            R=-tr;f=R;pp=0
        # q R_ij-fg_ij/2+g_ij box q - nabla_ij q = T_ij.
        dB=(H@S+(pres+.5*(Vsq.mean(0).sum()-np.trace(H@S)-Asq.mean(0).sum())-f/2+pp+np.trace(B)*p)*i3-B*p)/q-np.trace(B)*B
        return dB,D/U,-U*F*(1+omega[None,:]+n*(1+eta[:,None]*W)),pp,rho
    def un(y):
        h,B=y[:9].real.reshape(3,3),y[9:18].real.reshape(3,3)
        q,p=y[18:20].real
        F,D=y[20:].reshape(2,8,8)
        return h,B,q,p,F,D
    def rhs(t,y):
        h,B,q,p,F,D=un(y)
        DB,dF,dD,pp,rho=metric(h,B,q,p,F,D)
        return np.r_[(2*h@B).ravel(),DB.ravel(),p,pp,dF.ravel(),dD.ravel()]
    F=np.ones((8,8))
    D=1j*F
    rho=metric(i3,i3,1,0,F,D)[-1]
    y0=np.r_[i3.ravel(),np.sqrt(rho/3)*i3.ravel(),1,0,F.ravel(),D.ravel()]
    def stop(t,y):return np.linalg.det(un(y)[0])-1.5**6
    stop.terminal=True
    sol=solve_ivp(rhs,(0,1),y0,events=stop,method='DOP853',rtol=1e-12,atol=1e-13,max_step=.01)
    assert sol.status==1
    h,B,q,p,F,D=un(sol.y[:,-1])
    assert abs(np.trace(B)-float(th_ref))<2e-7
    A=F.real*initpos+F.imag*initvel
    P=D.real*initpos+D.imag*initvel
    # direct canonical Gaussian inner products with final displacements
    mat=np.zeros((8,8),complex)
    for i in range(8):
     for j in range(8):
        z=D[i]/F[i]
        b=(D[j]/F[j]).conj()
        G=-1j*(z-b)
        L=1j*((P[i]-z*A[i])-(P[j]-b*A[j]))
        c=.5j*(z*A[i]**2-P[i]*A[i]-b*A[j]**2+P[j]*A[j])
        mat[i,j]=np.prod(np.sqrt(2/(M*G))*np.exp(M*(c+L**2/(2*G)))*np.sqrt(M)/np.sqrt(F[i])/np.sqrt(F[j]).conj())/8
    X=np.array([[0,np.exp(-15j*.9745)],[np.exp(15j*.9745),0]])
    XX=[np.kron(np.kron(X if m==0 else np.eye(2),X if m==1 else np.eye(2)),X if m==2 else np.eye(2)) for m in range(3)]
    score=np.trace(mat@(sum(XX)-XX[0]@XX[1]@XX[2]))/2
    assert abs((1+(-1 if al else 1)*score)/2-float(score_ref))<2e-7
    assert abs(abs(mat[0,-1])*8-float(coherence_ref))<2e-7

def check():
    for N,count,guarantee in ((768,8,'0.97'),(3072,20,'0.99')):
        for alt in (False,True):
            print(("F" if alt else "E"), "N =",N)
            Y,data=solve(alt,N,R(0),steps=48,k=13)
            frozen,_=solve(alt,N,R(0),steps=48,k=13,passive=True)
            change=Y[2]-frozen[2]
            assert (change < 0 if alt else change > 0)
            assert abs(change)>R('1e-9')
            score,V=contrast(Y,data,alt)
            matrix_check(N,alt,score,V[3],Y[2])
            assert score.rad()<R('1e-9') and V[3].rad()<R('1e-9')
            assert V[3]<R('.9')
            print(' zero angle. P(correct) %.7f, furthest coherence %.7f'%(
                float(score),float(V[3])))
            assert change.rad()<abs(change)*R('.0002')
            print(' expansion shift vs passive %.2e'%float(change))
            for j in range(count):
                angle=(R(2*j+1-count)+R(0,1))/(5*count)
                y,case=solve(alt,N,angle)
                success,_=contrast(y,case,alt,R(0,R('0.01')))
                assert success > R(guarantee), (alt,j,success)
            print(' %d boxes, all rotations, independent analyzer offsets. P(correct) > %s'%(count,guarantee))

    print('Full spatial and tag density matrices agree at four nominal points.')

if __name__=='__main__':
    check()
