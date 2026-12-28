"""R322 equal complete sampled unitaries, distinct calibrated vacuum energies."""
from reserve import cell, fock, number, occupation
from fractions import Fraction as Q
from math import sqrt,pi
import numpy as np
assert __debug__


def evolve(h,t):
    e,u=np.linalg.eigh(h)
    return e,(u*np.exp(-1j*t*e))@u.T


def experiment(m):
    n=2*m*m-1
    q=Q(2*m,n)
    gap=Q(3,n)
    v2=Q(9,2)*q*q
    assert 1+2*q*q==(1+Q(2,n))**2
    assert v2==gap*(3+gap)
    assert (3+2*gap)**2==9+4*v2
    assert n%2==1 and (n+2)%2==1
    assert Q(n,3)*gap==1
    T=2*pi*n/3
    x=float(q)
    aa=np.eye(16)[1]
    V=occupation[2]
    errors=[]
    for l,r in [(x,x),(-x,-x),(x,-x),(-x,x)]:
        H=[fock(*cell(1.,1.,l,r,b,0.)) for b in (0.,sqrt(4.5))]
        for h in H:assert np.max(np.abs(number@h-h@number))<1.e-12
        (e,U),(f,W)=[evolve(h,T) for h in H]
        assert e[0]<e[1] and f[0]<f[1]
        errors.append(np.linalg.norm(U-W,2))
        if l==r:
            assert np.array_equal(H[0],H[1])
            assert abs(e[0]+1+2/n)<2.e-13
        else:
            assert abs(e[0]+1)<2e-13 and abs(f[0]+1+3/n)<2e-13
            assert abs(e[0]+1+2/n-2/n)<2.e-13
            assert abs(f[0]+1+2/n+1/n)<2.e-13
            P,Q1=[evolve(h,T/2)[1] for h in H]
            p0=np.linalg.norm(V@P@aa)**2
            p1=np.linalg.norm(V@Q1@aa)**2
            assert p0<1.e-22 and abs(p1-4*(n+1)/(n+2)**2)<4.e-12
            # One-particle, two-orbital preparation. No vacuum-sector phase reference.
            prob=Q(n+2,2*(n+1))
            assert (1-prob)-prob*Q(n,n+2)==0
            v=sqrt(prob)*aa+sqrt(1-prob)*np.eye(16)[2]
            assert np.linalg.norm(number@v-v)<2.e-14
            assert abs(np.vdot(P@aa,Q1@aa)+n/(n+2))<2.e-10
            assert abs(np.vdot(P@v,Q1@v))<2.e-10
            for dt in (-.04,.04):
                Ua,Ub=[evolve(h,T/2+dt)[1] for h in H]
                assert 1-abs(np.vdot(P@v,Ua@v))**2<.01
                assert abs(np.vdot(P@v,Ub@v))**2<.01
                A1,B1=[evolve(h,T+dt)[1] for h in H]
                assert np.linalg.norm(A1-B1,2)<=sqrt(v2)*abs(dt)+2e-9
            # Same clock, smaller squeeze. The a-r block acquires a minus sign.
            r2=Q(2*n+1,2*n*n)
            assert Q(9,2)*r2==gap/2*(3+gap/2) and 0<r2<q*q
            r=sqrt(r2)
            v0=(aa+np.eye(16)[2])/sqrt(2)
            X,Y=[evolve(fock(*cell(1.,1.,np.sign(l)*r,-np.sign(l)*r,b,0.)),T)[1]
                 for b in (0.,sqrt(4.5))]
            assert np.linalg.norm((X+Y)@aa)<2.e-10
            assert abs(np.vdot(X@v0,Y@v0))<2.e-10
            overlap=abs(aa@np.linalg.eigh(H[1])[1][:,0])
            assert abs(overlap**2-(n+1)/(n+2))<1e-12
            assert np.linalg.norm(P-Q1,2)>=2*overlap-1.e-12
            # A switch to the second law at the common flat input costs its gap shift.
            assert abs(aa@H[1]@aa-f[0]-3/n)<2.e-12
    assert max(errors)<1.e-9
    print('%2d %5d %.8f   %.8f  % .8f   %.8f'%(m,n,x,2/n,-1/n,p1))
print('m   n    squeeze      first       second      half-tick population')
for m in (2,3,4,8,16,32):experiment(m)
print('12 half-tick and 12 retuned one-particle orthogonality checks passed. Half-tick errors below 0.01 at both offsets.')
print('24 complete 16-state gate comparisons passed, including both edge orientations.')
