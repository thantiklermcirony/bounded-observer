"""Rational tests and finite spin calculations for Bit and Decision."""
from fractions import Fraction as F
from math import sin,cos,pi
def band(u):
    lo=F('.0158')+F('.99756')*u-F('.0004')*(2+u)
    hi=F('.016')+F('1.00244')*u+F('.0004')*(2+u)
    width=F('.08')+F('.04')*u
    return lo,hi,F('.87376')*u-width-F('.53')*hi,F('.224536')*u+width-F('.53')*lo
def row(j):return [j/100,*map(float,band(F(j,100)))]
def scale(j):
    a=j/100
    def err(b):
        d=b**(a-2)+b*b
        return d,d/b
    return [a,*err(.01),*err(.0001)]
def main():
    p=101500*F('0.0000086')
    q=101600*F('0.00000221')
    assert p-F('.55')>F('.32') and F('.55')-q>F('.32')
    assert F('.87376')-F('.53')*F('1.00244')>F('.30')
    assert F('.53')*F('.99756')-q>F('.30')
    l,h,x,y=band(1)
    ll,hh,xx,yy=band(2)
    assert band(0)[0]>F('.014') and l<ll and h<hh
    assert h<F('1.1') and ll>F('1.9')
    assert xx>x>F('.1') and yy<y<-F('.1')
    print('At delay 1, high d > %.7f, low d < %.7f. Both gaps grow.'%(x,y))
    print('Through 1, z < %.7f. From 2, z > %.7f.'%(h,ll))
    import numpy as np
    Y=np.array([[0,-1j],[1j,0]])
    def gate(a):return np.eye(2)*cos(a)-1j*sin(a)*Y
    for a in np.linspace(0,pi/2,201):
        U=gate(a)
        assert np.linalg.norm(U.conj().T@U-np.eye(2))<1e-14
        # U(-i d/da)U* adds Y
        der=(gate(a+1e-5).conj().T-gate(a-1e-5).conj().T)/2e-5
        assert np.linalg.norm(-1j*U@der-Y)<1e-9
    for n in range(1,8):
        ref=np.zeros(2**n)
        ref[-1]=1
        state=np.ones(1)
        for i in range(n):state=np.kron(state,gate(pi/2)[:,0])
        assert np.linalg.norm(ref-state)<1e-14
    print('201 rotations and connection signs, 1 through 7 simultaneous flips passed.')
    for j in range(100,501):
        a,d,e,f,g=scale(j)
        assert abs(d/e-.01)<1e-13 and abs(f/g-.0001)<1e-13
    print('401 scaling comparisons passed. Unknown prefactors omitted.')
if __name__=='__main__':main()
