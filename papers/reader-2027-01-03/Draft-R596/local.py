"""A lower bound for any one-cell POVM. No optimization of a selected decoder."""
from bounds import data,size
from spectrum import phases,trig_mid,witness
from fluid import I,U,Q
def main():
    x,p=witness()
    T,K=data()
    assert all(size(t).b<504*U for t in T)
    assert all(k.a>51027*U and k.b<51041*U for k in K)
    v,m4,m6=[sum(u*(y/320)**d for u,y in zip(p,x)) for d in (2,4,6)]
    assert m4<3*v*v
    print('moments %.11g %.11g %.11g'%(v,m4,m6))
    for j,lo in [(1,32196),(5,33795)]:
        theta=(phases()[j]-phases()[2])*10**6
        num=sum(trig_mid(theta*y)[0]*(y/320)*w for y,w in zip(x,p))
        z=num*I(v).sqrt().inv()
        if z.b<0:z=-z
        print('abs overlap for index',j,z,'scale 10^32')
        assert z.a*100000>lo*U
    N=10**6
    s2=2*504+4*51041**2*v
    low=4*51027**2*v*v*Q(N-1,N)
    assert low>Q('61.5')**2
    c=s2/2+51041
    assert c**2*m4<3000**2
    assert c**2*m6/v<7000**2
    u=(Q('.321')-Q('.028'))**2+(Q('.337')-Q('.028'))**2
    t=(Q(25)/Q('61.5')+Q('.007'))**2
    assert t<u
    print('Odd-mode squared loss > %.9g and < %.9g if every nonlinear error <= 289/N'%(u,t))
    assert (Q('9.6')+Q('3e-12')*10**10)**2<93
    assert 93*3<289
    print('N >= 10^6. Some unassisted one-cell error > 289/N')
    print('10^6 <= N <= 10^20. Assisted worst error < 93/N')
    a=(Q('.32196')**2+Q('.33795')**2)*Q('61.5')**2
    assert a>820
    print('Asymptotic unassisted minimax coefficient > 820')
if __name__=='__main__':main()
