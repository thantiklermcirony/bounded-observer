"""A common reader for several widths. All inputs below are synthetic."""
from fractions import Fraction as Q
from math import cos, sin, pi, sqrt, isqrt
import numpy as np

def profile(K, shift=0):
    """K minus one occupied clock levels, K occupied total energies."""
    a = {shift+j:sqrt(2/K)*sin((j+1)*pi/K) for j in range(K-1)}
    q = {n:(a.get(n,0)+a.get(n-1,0))**2/4 for n in range(shift,shift+K)}
    d = {}
    for n in sorted(q):
        d[n] = 2*q[n]-d.get(n-1,0)
    assert abs(d.pop(max(q))) < 2e-14
    assert min(d.values()) > 0 and abs(sum(q.values())-sum(d.values())) < 2e-14
    return a,q,d

def contact(K,L,h):
    a,p,d = profile(K)
    b,q,e = profile(L,h)
    both = sorted(set(p)&set(q))
    assert len(both)>=2
    # Remove the positive normalization factors on the two sine profiles.
    factor = 2*cos(pi/(2*K))*cos(pi/(2*L))/sqrt(K*L)
    alt = sum((-1)**i*sqrt(p[n]*q[n]) for i,n in enumerate(both))/factor
    t,u = pi/K, pi/L
    gap = (1/cos((t+u)/2)-1/cos((t-u)/2))/4
    N = len(both)
    if N==min(K,L):
        # The shorter profile is contained in the longer one.
        m,r = min(K,L),max(K,L)
        gamma = pi/r
        value = -(cos(abs(h)*gamma)+cos((abs(h)+m)*gamma))*gap
        resonant = K-2==2*h+L-2
    else:
        left,right=(t,u) if h>0 else (u,t)
        value = (cos(N*left)-(-1)**N*cos(N*right))*gap
        resonant = (K==L if N%2==0 else N*(K+L)==K*L)
    assert abs(alt-value)<1.e-12
    assert (abs(alt)<1.e-12)==resonant
    if h==0 and K<L:assert alt<0
    return resonant

# Independent Gram check. Recover an isometric extension by sectorwise SVD.
def extension(K,L,h,alpha):
    assert contact(K,L,h) or alpha==0
    cases = [profile(K), profile(L,h)]
    (_,p,d),(_,q,e) = cases
    cross = {}
    for n in sorted(set(p)&set(q)):
        cross[n] = 2*alpha*sqrt(p[n]*q[n])-cross.get(n-1,0.)
    assert abs(cross.pop(max(cross)))<1e-12
    assert all(abs(x)**2<=d[j]*e[j]+1e-13 for j,x in cross.items())
    # Two-dimensional clock degeneracies carried through to the output.
    def tag(k,j):
        if k==0:return np.array([1.,0.])
        return np.array([alpha,sqrt(1-alpha**2)])
    def residual(k,j):
        if k==0:return np.array([sqrt(d.get(j,0.)),0.])
        v=cross[j]/sqrt(d[j]) if j in cross else 0.
        return np.array([v,sqrt(max(0.,e.get(j,0.)-v*v))])
    for n in sorted(set(p)|set(q)):
        xs,ys=[],[]
        for k,(a,r,_) in enumerate(cases):
            for i in [0,1]:
                if n-i not in a:continue
                X=np.zeros((2,2,2))
                Y=np.zeros_like(X)
                X[0,i]=tag(k,n-i)
                for label,s in enumerate([1,-1]):
                    for z in [0,1]:
                        Y[label,z]=s**(i+z)*residual(k,n-z)/(2*sqrt(r[n]))
                xs.append(X.ravel())
                ys.append(Y.ravel())
        X,Y=np.array(xs).T,np.array(ys).T
        assert np.linalg.norm(X.T@X-Y.T@Y)<1e-11
        u,_,v=np.linalg.svd(Y@X.T)
        U=u@v
        assert np.linalg.norm(U@X-Y)<1.e-11
        assert np.linalg.norm(U.T@U-np.eye(8))<1.e-11
        for k,(a,r,_) in enumerate(cases):
            if n not in r:continue
            for label,s in enumerate([1,-1]):
                X,Y=np.zeros((2,2,2)),np.zeros((2,2))
                for i in (0,1):
                    if n-i in a:X[0,i]=s**i*a[n-i]*tag(k,n-i)/sqrt(2)
                    Y[i]=s**i*residual(k,n-i)/sqrt(2)
                out=(U@X.ravel()).reshape(2,2,2)
                assert np.linalg.norm(out[label]-Y)<1.e-11

# Fixed rational proposals. No optimizer is used or trusted here.
same = [8448770508409406155797233836,2928048997252877868783604975,
        4019555942385027173625252942,1515491534942485755787878696]
free = [8452527260297104906413234692,3110633883567416777761612444,
        5034749657781300672581658843,1484142464688749268725192265,
        8427507582323371465003602431,2833073752210616788477425792,
        3401207619430020061592389909,1484142464688749268725192265]
# Exact clock probabilities, aligned at zero, zero padded through level 4.
pop = [[Q(1,4),Q(1,2),Q(1,4),Q(0),Q(0)],
       [Q(1,12),Q(1,4),Q(1,3),Q(1,4),Q(1,12)]]

def radical(x):
    scale=10**40
    n=isqrt(x.numerator*scale**2//x.denominator)
    lo,hi=Q(n,scale),Q(n+1,scale)
    assert lo**2<=x<=hi**2
    return lo,hi

def certificate(proposal):
    t=[Q(x,10**28) for x in proposal]
    assert 0<min(t)<=max(t)<1
    sep=len(t)==8
    g=[[Q(0),Q(0)] for _ in t]
    f=[Q(0),Q(0)]
    for p in pop:
        for j in range(5):
            terms=[]
            if j==0:terms.append((None,1,p[j],Q(1)))
            else:terms.extend([(j-1,1,p[j],t[j-1]),
                               (j-1+4*sep,1,p[j-1],t[j-1+4*sep])])
            if j==4:terms.append((None,-1,p[j],Q(1)))
            else:terms.extend([(j,-1,p[j+1],1-t[j]),
                               (j+4*sep,-1,p[j],1-t[j+4*sep])])
            terms=[(i,s,p0,r) for i,s,p0,r in terms if p0]
            pair=[radical(p0*r) for i,s,p0,r in terms]
            for side in range(2):
                z=sum((x[side] for x in pair),Q(0))
                f[side]+=z*z/16
                for i,s,p0,r in terms:
                    if i is not None:
                        g[i][side if s>0 else 1-side]+=s*z*radical(p0/r)[side]/16
    assert all(a<=b for a,b in g)
    upper=f[1]+sum(max(Q(0),b*(1-x),-a*x) for x,(a,b) in zip(t,g))
    assert all(type(x) is Q for x in [*f,upper,*[v for u in g for v in u]])
    assert 0<f[0]<=upper<1 and upper-f[0]<Q(1,10**24)
    scale=10**15
    ll,uu=int(f[0]*scale),int(upper*scale)+1
    assert uu-ll==1
    print('Average joint optimum in units of 1e-15:',ll,uu)
    return f[0],upper

def direct(proposal,bracket):
    # Columns encode the physical signal basis and clock energy j=0,...,4.
    # Rows include a label. No conditioning on the clock chosen for the trial.
    t=[x/10**28 for x in proposal]
    t0=[1.,*t[:4]]
    t1=[*(t[4:] if len(t)==8 else t),0.]
    U=np.zeros((2,2,5,2,5))
    for i in range(2):
        for j in range(5):
            n=i+j
            f=(t0 if i==0 else t1)[j]
            for label,s in enumerate([1,-1]):
                for k in range(2):
                    if 0<=n-k<=4:U[label,k,n-k,i,j]=s**(i+k)*sqrt((f if k==0 else 1-f)/2)
    U=U.reshape(20,10)
    H=np.add.outer([0,1],range(5)).ravel()
    assert np.linalg.norm(U.T@U-np.eye(10))<1.e-13
    assert np.linalg.norm(np.tile(H,2)[:,None]*U-U*H)<1.e-13
    F=0.
    for p in pop:
        a=np.sqrt(np.array(p,float))
        for label,s in enumerate([1,-1]):
            signal=np.array([1,s])/sqrt(2)
            Y=(U@np.kron(signal,a)).reshape(2,2,5)[label]
            decision=np.linalg.norm(Y)**2
            if len(t)==4:assert abs(decision-(1+np.dot(a[1:],a[:-1]))/2)<1.e-13
            F+=np.linalg.norm(signal@Y)**2/4
    assert float(bracket[0])-1e-13<=F<=float(bracket[1])+1e-13

def activation():
    # One shared gate on a two-level signal, five-level ladder, spare and flag.
    # Isometry on the fixed blank sector. The dimensions of the free auxiliary
    # need not change when the choice of sine profile is hidden.
    V=np.zeros((2,2,5,2,2,5,2))
    for n in range(6):
        for i in [0,1]:
            if n-i not in range(5):continue
            for label,s in enumerate([1,-1]):
                for spare in [0,1]:
                    b=int(n==5)
                    V[label,spare,n-b,b,i,n-i,spare]=s**(i+spare)/sqrt(2)
    V=V.reshape(40,20)
    en=np.array([i+j+a for i in range(2) for j in range(5) for a in range(2)])
    assert np.linalg.norm(V.T@V-np.eye(20))<1.e-12
    assert np.linalg.norm(np.tile(en,2)[:,None]*V-V*en)<1.e-12
    for p in pop:
        a=np.sqrt(np.array(p,float))
        sign_optimum=(1+a[1:]@a[:-1])/2
        for label,s in enumerate([1,-1]):
            signal=np.array([1,s])/sqrt(2)
            state=np.kron(np.kron(signal,a),np.ones(2)/sqrt(2))
            output=(V@state).reshape(2,2,10)[label]
            assert abs(np.linalg.norm(signal@output)**2-sign_optimum)<1.e-12

def quantitative():
    for K in range(4,24,2):
        for L in range(K+2,26,2):
            _,p,_=profile(K)
            _,q,_=profile(L)
            w=np.array([sqrt(p[n]*q[n]) for n in p])
            a=(-1.)**np.arange(K)*w
            assert abs(sum(a))<=sqrt(2)*w[0]+1.e-13
            assert all(abs(sum(a[i:]))<=3*w[i]+1.e-13 for i in range(1,K-1))
    _,p,_=profile(4)
    _,q,_=profile(6)
    S=sum((-1)**i*sqrt(p[i]*q[i]) for i in p)
    assert S**2/(6*(sum(p.values())+sum(q.values())))>1.22e-5

def main():
    n=z=0
    for K in range(4,26,2):
        for L in range(4,26,2):
            for h in range(2-L,K-1):
                z+=contact(K,L,h)
                n+=1
    print('Shifted sine products:',n,'pairs checked,',z,'zero sums.')
    for data in [(4,6,0,0.),(4,6,-1,.9),(4,12,1,.5),(6,6,2,.5),(6,6,3,.5)]:
        extension(*data)
    assert not contact(4,10,1)
    print('Five sectorwise isometric extensions agree with both input-output prescriptions.')
    activation()
    quantitative()
    print('One-gap spare and quantitative alternating-sum constants checked.')
    x=certificate(same)
    y=certificate(free)
    assert x[1]<y[0] and y[1]<Q(89,100)
    direct(same,x)
    direct(free,y)
    print('Direct conserving readers agree with both rational certificates.')

if __name__=='__main__':main()
