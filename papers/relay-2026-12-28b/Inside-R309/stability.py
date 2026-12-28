"""Check the bounds in Stability.md. Numerical illustrations only."""
import numpy as np
from math import sqrt, pi, cos
from motion import check, rot, G, D, O, A, adj, size
from corners import dot, dephase


def norm(x):
    return sqrt(size(x))


def test(v,a):
    check(v@adj(v),D)
    fwd = [v@i@adj(v) for i in A]
    rev = [adj(v)@i@v for i in A]
    straight = np.array([dot(i,x) for i,x in zip(A,fwd)])
    turn = [1-b*b+dot(dephase(x,j),dephase(y,j))
            for i,(b,x,y) in enumerate(zip(straight,fwd,rev))
            for k,j in enumerate(A) if k!=i]
    assert min(turn)>-2e-14
    eps = max(abs(straight-a))
    delta = max(max(turn),0)
    e = 2*sqrt(delta)+2*eps
    r = 2*sqrt(2*delta)+2*eps
    z = 2*e/abs(a)+r
    d = 3*(z+r)
    lower = sqrt(max(0,(1-a-eps)/2))-d
    tol = 3e-12
    h = [(f-a*i)@i for i,f in zip(A,fwd)]
    twirl = v.copy()
    for i,j in ((0,1),(1,2),(2,0)):
        pair = A[i]@A[j]
        assert norm(h[i]-h[j]) <= z+tol
        assert norm(v@pair-pair@v) <= 2*(z+r)+tol
        twirl += pair@v@adj(pair)
    x,_,y = np.linalg.svd(twirl/4)
    u = x@y
    assert norm(v-u) <= d+tol
    m = norm((u-A[0]@u@A[0])/2)
    co = np.vdot(O,u)/4
    c = abs(co)
    assert m+tol>=lower
    for i in A:
        g = u@i@adj(u)+adj(u)@i@u
        check(norm(g-dot(g,i)*i),4*c*m)
    assert 4*c*m<=2*sqrt(delta)+4*d+tol
    if lower>0:
        w = (u-co*O)/sqrt(1-c*c)
        check(w@adj(w),D)
        for i in A:
            check((w+i@w@i)/2,np.trace(w)*D/4)
        bound = d+sqrt(2)*min(1,(2*sqrt(delta)+4*d)/(4*lower))
        assert norm(v-w)<=bound+tol
        return norm(v-w),bound


def main():
    rng = np.random.default_rng(30917)
    count = informative = 0
    for t in (pi/9,pi/6,pi/3,4*pi/9):
        for mag in (1e-6,1e-4,.001,.01,.05,.5,1):
            for _ in range(40):
                r = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
                y,x = np.linalg.eigh((r+adj(r))/2)
                noise = (x*np.exp(1j*y*mag))@adj(x)
                v = rot(G,t)@noise
                ans = test(v,cos(2*t))
                count += 1
                informative += int(ans is not None and ans[1]<1)
    print('Unitary perturbations checked',count,'bounds below one',informative)
    for mag in (1e-5,1e-4,1e-3):
        v = rot(G,pi/3)@rot(O,mag)
        ans = test(v,-.5)
        print('Twist %.5f  constructed distance %.8f  upper bound %.8f'%(mag,*ans))


if __name__=='__main__':
    main()
