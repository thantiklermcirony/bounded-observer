"""Parametric enclosure over 0 to 500 for the balanced gas input. No frequency sampling."""
from transfer import (np, Q,I,U,coefficients,CASES,split,compose,inflate,tiny,interval)
from math import comb

def inputs(data):
    # Original polynomial powers in f. Time steps as in transfer.
    D=len(next(iter(data[0].values())))
    mid=np.zeros((3,D,len(data),26,26))
    rad=np.zeros_like(mid)
    for j,g in enumerate(data):
        for (a,b,k),row in g.items():
            mid[k,:,j,a,b]=[(t.a+t.b)/(2*U) for t in row]
            rad[k,:,j,a,b]=[(t.b-t.a)/(2*U) for t in row]
    return mid,rad+2.**-50*(abs(mid)+rad)+tiny
def shifted(F,parts,c,r,z,tmax):
    X,R=F
    w=np.array([z]*5+[1]*5+[z,z,1,1]*3+[z,1,1,1],dtype=float)
    fac=w[:,None]/w[None,:]
    A=[];err=0
    for k in range(3):
        B=0;E=0
        for j in range(k,3):
            m=comb(j,k)*r**k*c**(j-k)
            B=B+m*X[j]
            E=E+m*(R[j]+2**-47*abs(X[j]))
        b,e=split(fac*B,fac*E*inflate+tiny,parts)
        err+=e+np.sum(abs(b[tmax:]),axis=0)
        A.append(np.ascontiguousarray(b[:tmax]))
    return np.stack(A),err*inflate+tiny,w

def blocks(B,E,degree,order):
    # Rows of the convolution are time coefficients and columns are frequency coefficients.
    # Use the Euclidean matrix contraction only for algebra, with absolute defect control.
    assert 8<=degree<=48 and 2<=order<=24
    P=[np.zeros((order+1,)+E.shape)]
    P[0][0]=np.eye(26)
    for k in range(degree):
        z=np.zeros_like(P[0])
        for j in range(min(k+1,B.shape[1])):
            src=P[k-j]
            for power in range(3):
                stop=min(order+1-power,2*(k-j)+1)
                if stop>0:z[power:power+stop]+=B[power,j]@src[:stop]
        P.append(z/(k+1))
    Y=np.sum(P,axis=0)
    A=np.sum(abs(B),axis=(0,1))
    S=np.sum(np.abs(P),axis=(0,1))
    R=(E+2**-42*A)@S
    tail=np.zeros_like(E)
    for j in range(B.shape[1]):
        tail+=np.sum(abs(P[degree-j]),axis=0)
        R+=np.sum(abs(B[:,j]),axis=0)@tail/(degree+1)
    # Frequency tail of the defect. Double counting is harmless here.
    for v in [1,2]:
        T=sum(np.sum(abs(p[-v:]),axis=0)/(j+1) for j,p in enumerate(P))
        R+=np.sum(abs(B[v]),axis=0)@T
    R=R*inflate+tiny
    D=(A+E)*inflate+tiny
    assert np.max(D.sum(axis=-1))<12
    W=np.broadcast_to(np.eye(26),E.shape)
    for j in range(15,0,-1):W=np.eye(26)+(D/32@W)/j
    W=(W+2.**-60)*inflate
    for _ in range(5):W=(W@W)*inflate+tiny
    return Y,(W@R+2**-45*S)*inflate+tiny
def join(Y,r,maxorder):
    while len(r)>1:
        n=len(r)//2;order=len(Y)-1
        A=Y[:,1:2*n:2];B=Y[:,:2*n:2]
        a=r[1:2*n:2];b=r[:2*n:2]
        ma=np.sum(abs(A),axis=0);mb=np.sum(abs(B),axis=0)
        size=ma@b+a@(mb+b)+2**-43*(ma@mb)
        keep=min(maxorder,2*order)
        P=np.zeros((keep+1,(len(r)+1)//2,26,26))
        for i in range(order+1):
            top=min(keep-i,order)
            P[i:i+top+1,:n]+=A[i]@B[:top+1]
            if top<order:size+=abs(A[i])@np.sum(abs(B[top+1:]),axis=0)
        if len(r)%2:P[:order+1,-1]=Y[:,-1]
        Y=P
        r=np.concatenate([size*inflate+tiny,r[2*n:]])
    assert np.isfinite(Y).all() and np.isfinite(r).all()
    return Y[:,0,-1],r[0,-1]
def tile(F,c,r,parts=2,d=23,o=8,z=128,tmax=8,maxorder=20,debug=False):
    B,E,w=shifted(F,parts,c,r,z,tmax)
    X,R=blocks(B,E,d,o)
    Y,y=join(X,R,maxorder)
    if debug:print('E,R,final, scaled',E.max(),R.max(),y.max(),y[9],c*y[23],c*y[9],w[22]*y[22])
    return Y*w,y*w

def interval_row(Y,y,c,r,lo,hi):
    a=(lo-c)/r;b=(hi-c)/r
    v=I(I(a).a,I(b).b)
    out=[]
    for j in range(25):
        A=Y[:,j];R=I(float(y[j])).b
        t=A[-1]
        s=I(float(t))
        for u in A[-2::-1]:s=s*v+I(float(u))
        out.append(s+I(-R,R))
    return out
def mag(a):return max(a.b,-a.a)
def away(a):return max(0,a.a,-a.b)
def product(beta,u,f):
    # Form f * constrained response, with no division by f at the origin.
    Q0=(u[5]+u[6])*Q(1,2)-u[9]
    a=u[9]*Q(4,27)
    b=Q0*Q(1,3)
    ans=[(u[0]-u[1]-Q0*Q(3,4))*f,
        (u[2]+u[3]+Q(3,4)*(u[7]-u[8]))*f+3*Q0,
        (Q(1,3)*(u[5]-u[6])+Q(2,9)*u[9])*f,
        Q(1,3)*(u[7]+u[8])*f]
    weights=[1]*4
    for k,sigma in enumerate([1,-1,1]):
        w=2*(1+sigma*beta) if k<2 else Q(45,64)
        if w:
            j=10+k*4;e=2 if k<2 else 1
            ans+=[(u[j]-w*sigma*b)*f,(u[j+1]+w*e*f*a)*f,
                  (u[j+2]+w*sigma*a*Q(1,e))*f,u[j+3]*f+w*b]
            weights+=[w]*4
    ans.extend([(u[22]+Q(69,64)*f*a)*f,u[23]*f+b])
    weights.extend([1,1])
    norm=sum(Q(mag(x)**2,w)/U**2 for x,w in zip(ans,weights))
    low=sum(Q(away(x)**2,w)/U**2 for x,w in zip(ans,weights))
    pressure=u[24]+u[9]*Q(25,432)
    return low*80000000,norm*80000000,Q(mag(pressure)*160000000,U)
def certify(beta,F,c,r=10,debug=False):
    z=8 if c<=10 else 32 if c<=90 else 64 if c<=190 else 128
    parts=1 if c<=250 else 2
    d=16 if c<=90 else 24
    Y,y=tile(F,c,r,parts=parts,d=d,z=z,debug=debug)
    floor=10**50;cap=0;phase=0;h=0;b=0;count=0
    queue=[(Q(i),Q(i+1)) for i in range(c-r,c+r)]
    while queue:
        lo,hi=queue.pop()
        u=interval_row(Y,y,c,r,lo,hi)
        f=I(I(lo).a,I(hi).b)
        lower,upper,K=product(beta,u,f)
        # Bound W^2(9-8cos)^2 via exact Taylor bounds from spectrum.
        from spectrum import trig_mid
        angle=Q('3.141593')*hi/1000
        assert hi==500 or angle<Q('1.570796')
        mult=9-8*Q(trig_mid(I(2*min(angle,Q('1.570796'))))[1].a,U) if hi<500 else 17
        x=Q('3.14159')*lo/1000
        W=Q(trig_mid(I(x))[0].b,U)/x if lo else 1
        peak=(Q(1756406,100000*3200000)*W*mult)**2
        h0=peak*upper/max(2,lo)**2
        b0=peak*K
        if lower<Q('.001') or h0>Q('.22') or b0>Q('.45') or K>150000000:
            if hi-lo < Q(1,64):
                print('refine failure',lo,hi,float(lower),float(h0),float(b0),int(K))
                raise ArithmeticError
            else:
                queue.extend([(lo,(lo+hi)/2),((lo+hi)/2,hi)])
                continue
        count+=1
        floor=min(floor,lower)
        cap=max(cap,upper/max(2,lo)**2)
        phase=max(phase,K);h=max(h,h0);b=max(b,b0)
    return (c,count,int(floor*10**6),int(cap)+1,int(phase)+1,int(h*10**6)+1,int(b*10**6)+1)

def cover(beta):
    F=inputs(coefficients(beta))
    result=[certify(beta,F,c) for c in range(10,500,20)]
    return result
def main():
    from concurrent.futures import ProcessPoolExecutor
    print('All 6 orbits. Intervals [c-10,c+10] including endpoints.')
    print('beta c pieces min_f2C_times_1e6 cap_scaled_C Lambda absH_micro absB_micro')
    with ProcessPoolExecutor(max_workers=3) as pool:
        for beta,rows in zip(CASES,pool.map(cover,CASES)):
            for z in rows:print(beta,*z)
            s=list(zip(*rows))
            print('summary',beta,sum(s[1]),min(s[2]),*(max(v) for v in s[3:]),flush=True)
if __name__=='__main__':main()
