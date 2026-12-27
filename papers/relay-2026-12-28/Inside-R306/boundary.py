"""Refined seven/eight overlap and the one-hidden-site comparison. See Boundary.md."""
from threshold import F,Q,grid,adj,product,norm,np,B,root,score,eye,exact_effects
from math import comb

def frame(E):
    r,k=E
    d,U=np.linalg.eigh((r.astype(float)+1j*k.astype(float))/float(Q))
    v=grid(U)
    D=np.rint(d*B).astype(np.int64).astype(object)
    assert min(D)>0 and max(D)<B and list(D)==sorted(D)
    a,b=product(adj(v),v)
    assert norm((a-B**2*eye,b))*10**27 < B**4
    a,b=product((v[0]*D,v[1]*D),adj(v))
    assert norm((Q*a-B**3*r,Q*b-B**3*k))*10**27 < B**6*Q**2
    l,h=F(int(D[0]),B),F(int(D[-1]),B)
    eps=F(2,10**13)
    lo,hi=score(l-eps,h+eps,0),score(l+eps,h-eps,1)
    gap=min(D[1]-D[0],D[-1]-D[-2])
    return lo,hi,tuple(x[:,[0,-1]] for x in v),F(int(gap),B)



def cross(E,V):
    r,k=product(adj(V),product(E,V))
    scale=B**2*Q
    assert np.array_equal(r,r.T) and np.array_equal(k,-k.T)
    def det(a):
        return F(int(a[0,0]*a[1,1]-a[0,1]**2-k[0,1]**2),scale**2)
    c,d=det(r),det(scale*np.eye(2,dtype=object)-r)
    e=F(8,10**10)
    return ((1+root(c-e)[0]+root(d-e)[0])/2,
            (1+root(c+e)[1]+root(d+e)[1])/2)


U=[F(x) for x in ('.501','.512','.647','.752','.817','.86036')]
V8=F('.9174048')


def earlier(rows):
    for E,u in zip(rows[:6],U):
        r,k=E
        _,W=np.linalg.eigh((r.astype(float)+1j*k.astype(float))/float(Q))
        def value(j):
            x=grid(W[:,[j]])
            return F(int(product(adj(x),product(E,x))[0].item()),norm(x)*Q)
        eps=F(1,10**14)
        assert score(value(0)+eps,value(-1)-eps,1)<u
    for t,u in enumerate(U,1):
        # For h/n <= 1/20, union bound on each extra charge.
        q=F(9,14)-F(7-t,20)
        assert 1-q*(1-u)<V8
    assert F(19,20)**9 < F(9,14)
    for n in range(14,20):
        m=(5*n-1)//14
        for t,u in enumerate(U,1):
            beta=F(m+7-t,n)
            overlap=F('.9981') if n==17 and t==6 else F(1)
            assert (1-beta)*u+beta*overlap<V8


def gain(s,a,b,D):
    return s*D-6400*s*s*a*a/((1-s)*b)


def main():
    rows=exact_effects()
    l7,h7,V7,g7=frame(rows[6])
    l8,h8,V,g8=frame(rows[7])
    print("Both extreme gaps exceed .004 at packets seven and eight.")
    assert min(g8,g7)>F('.00401')
    a,b=cross(rows[5],V7)
    assert b<F('.9981')
    earlier(rows)
    f0,f1=cross(rows[6],V)
    assert F('.994841505')<f0<f1<F('.99484151')
    assert F('.8743845526')<l7<h7<F('.8743845527')
    assert V8<l8<h8<F('.917404817')
    lo=(l8-h7)/(f1-h7)
    hi=(h8-l7)/(f0-l7)
    assert F('.35714221') < lo < hi < F('.35714223') < F(5,14)
    D=(5*f0+9*l7)/14-h8
    assert F('0.000000076')<D
    b=F(10,14)
    lift=gain(F(3,10**11),F(5,14),b,D)
    assert lift>F(12,10**19)
    penalty=2*comb(11,3)*F(1,500)**8
    assert lift-penalty>F(1,10**18)
    print("All six earlier times excluded in the stated no-gain range.")
    print("Required shared probability between 0.35714221 and 0.35714223.")
    print("Critical probability of reveal between 0.64285777 and 0.64285779.")
    print("5/14 is strictly above the shared threshold. Slope > 7.6e-8.")
    print("14 sites, 13 accessible, 5 occupied at time seven: gain > 1e-18 at 713 packets.")
    for m in (6,8):
        alpha=F(m,14)
        d=alpha*f0+(1-alpha)*l7-h8
        beta=F(15-m,14)
        s=d*beta/(25600*alpha**2)
        lift=gain(s,alpha,beta,d)
        print("m",m,"safe lift at 521 packets >", (lift-4*F(1,10**12))*10**12//1,"x 10^-12")


if __name__=='__main__':
    main()
