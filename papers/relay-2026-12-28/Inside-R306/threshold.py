"""Erasure flag threshold. Integer bounds at the two decisive times."""
from game import np, F, Q, B, N, grid, adj, product, norm, eye, exact_effects
from math import isqrt


def root(x):
    assert x>0
    scale=10**13
    k=isqrt(x.numerator*scale**2//x.denominator)
    return F(k,scale),F(k+1,scale)


def score(l,h,i):
    return (1+root(l*h)[i]+root((1-l)*(1-h))[i])/2


def frame(E):
    r,k=E
    d,U=np.linalg.eigh((r.astype(float)+1j*k.astype(float))/float(Q))
    v=grid(U)
    D=np.rint(d*B).astype(np.int64).astype(object)
    assert min(D)>0 and max(D)<B and list(D)==sorted(D)
    a,b=product(adj(v),v)
    assert norm((a-B**2*eye,b))*10**24 < B**4
    a,b=product((v[0]*D,v[1]*D),adj(v))
    assert norm((Q*a-B**3*r,Q*b-B**3*k))*10**24 < B**6*Q**2
    l,h=F(int(D[0]),B),F(int(D[-1]),B)
    eps=F(5,10**12)
    lo,hi=score(l-eps,h+eps,0),score(l+eps,h-eps,1)
    gap=min(D[1]-D[0],D[-1]-D[-2])
    return lo,hi,tuple(x[:,[0,-1]] for x in v),F(int(gap),B)


def main():
    rows=exact_effects()
    for E in rows[:6]:
        r,k=E
        _,U=np.linalg.eigh((r.astype(float)+1j*k.astype(float))/float(Q))
        def value(j):
            x=grid(U[:,[j]])
            return F(int(product(adj(x),product(E,x))[0].item()),norm(x)*Q)
        assert value(0)<F('.011011')-F(1,10**14)
        assert value(-1)>F('.58')+F(1,10**14)
    assert score(F('.011011'),F('.58'),1)<F('.863')
    l7,h7,_,_=frame(rows[6])
    l8,h8,V,gap=frame(rows[7])
    assert gap>F('.00401')
    r,k=product(adj(V),product(rows[6],V))
    scale=B**2*Q
    assert np.array_equal(r,r.T) and np.array_equal(k,-k.T)
    def det(a):
        return F(int(a[0,0]*a[1,1]-a[0,1]**2-k[0,1]**2),scale**2)
    c,d=det(r),det(scale*np.eye(2,dtype=object)-r)
    e=F(2,10**8)
    f0=(1+root(c-e)[0]+root(d-e)[0])/2
    f1=(1+root(c+e)[1]+root(d+e)[1])/2
    assert F('.8743845')<l7<h7<F('.8743846')
    assert F('.9174048')<l8<h8<F('.9174049')
    assert F('.9948414')<f0<f1<F('.9948417')
    lower=(f0-h8)/(f0-l7)
    upper=(f1-l8)/(f1-h7)
    assert F('.64285')<lower<upper<F('.64287')
    assert (1-l8)/(1-F('.863'))<F('.61')
    print("First six fixed optima below .863. Both endpoint gaps at eight exceed .004.")
    print("v7 in (.8743845,.8743846), v8 in (.9174048,.9174049).")
    print("Seventh test on the eighth worst input in (.9948414,.9948417).")
    print("Critical public erasure-flag reveal probability in (.64285,.64287).")


if __name__=='__main__':
    main()
