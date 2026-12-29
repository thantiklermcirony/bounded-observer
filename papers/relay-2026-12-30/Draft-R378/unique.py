"""Two votes versus three, and the optimal memory. NumPy."""
import numpy as np
from quantum import check, dag, vec, reverse, Z2, choi, channel, paired, p_m, real
from numpy.linalg import eigvalsh,norm


def example(d):
    i=np.eye(d)
    e=vec(i)
    v=np.kron(np.eye(d//2),Z2)
    j=reverse(v)
    u=np.eye(d*d)
    proj=np.outer(e,e)/d
    c0=(d*proj+u+j)/(d+2)
    z=choi(c0,d)
    expected=np.zeros(d*d)
    s=d*(d+1)//2
    expected[-s-1]=2/(d+2)
    expected[-s:]=2/(d+2)
    expected[-1]=d/(d+2)
    check(eigvalsh(z),expected)
    channel(c0,d)
    check(c0@j,c0)
    check(j@c0,c0)
    m=1j*np.kron(np.eye(d//2),np.diag([1,-1]))
    f=np.kron(np.eye(d//2),np.array([[0,1],[1,0]]))
    check(j@vec(f),-vec(f))
    check(j@vec(m),-vec(m))
    deriv=np.kron(m,i)-np.kron(i,m.T)
    alpha=1/(2*d*(d+2))
    c=c0+alpha*deriv
    channel(c,d)
    check(np.trace(c)/d**2,1/(d+2))
    check((c+j@dag(c)@j)/2,c0)
    h=j@c
    check((h+dag(h))/2,c0)
    assert eigvalsh((h+dag(h))/2)[0]>-1.e-10
    assert norm(h@vec(f))>.001
    t=1/(3*(d+1))
    eps=1/(16*d)
    skew=(np.outer(vec(f),e)-np.outer(e,vec(f)))/d
    a=(t*u+(1-t)*proj)/2+eps*skew
    k=a@j
    l=paired(k,j,d)
    check(l,dag(a)@j)
    assert eigvalsh(choi(k,d))[0]>0
    assert eigvalsh(choi(l,d))[0]>0
    check(p_m(k,c,d,2),.25)
    exceed=p_m(k,c,d,3)-.125
    expected=eps**2*t*norm(h@vec(f))**2/(2*d)
    assert abs(exceed-expected)<1.e-15
    assert exceed>1.e-12
    for n in (3,4,5,8):
        assert p_m(k,c,d,n)>2.**-n+1.e-13
        check(p_m(k,c0,d,n),2.**-n)
    print("d=%d paired perturbation, excess at 3 = %.6g, Choi rank %d"%(d,expected,s+1))


def tensor(d):
    # On rotated Choi coordinates require symmetry of slots 1,2 and
    # antisymmetry of slots 2,4 after lowering the last two indices.
    rng=np.random.default_rng(3790+d)
    v=np.kron(np.eye(d//2),Z2)
    D=rng.normal(size=(d,d,d,d))+1j*rng.normal(size=(d,d,d,d))
    def turn(a):
        return np.einsum("bk,dl,alck->abcd",v,v,a,optimize=True)
    def lower(a):
        return np.einsum("abcd,ce,df->abef",a,v,v,optimize=True)
    T=lower(D)
    check(lower(turn(D)),-T.swapaxes(1,3))
    check(lower(D.swapaxes(0,1)),T.swapaxes(0,1))
    def action(a):
        return -a.swapaxes(1,3).swapaxes(0,1)
    check(action(action(action(T))),-T)
    # Check that the rotated swap's negative eigenspace receives only
    # the exceptional identity component of the Choi matrix at optimum.
    e=vec(np.eye(d))
    mat=np.eye(d*d)
    c=(np.outer(e,e)+mat+reverse(v))/(d+2)
    z=choi(c,d)-np.outer(e,e)/(d+2)
    g=np.kron(np.eye(d),v.T)
    y=(g@z@dag(g)).reshape(d,d,d,d)
    check(y,y.swapaxes(0,1))
    check(y,y.swapaxes(2,3))


if __name__=="__main__":
    assert __debug__
    for d in (2,4,6,8,10):
        example(d)
        tensor(d)
    print("The perturbations preserve two-vote optimality and fail at 3, 4, 5, 8.")
    print("Tensor identities, Choi support and channel checks passed.")
