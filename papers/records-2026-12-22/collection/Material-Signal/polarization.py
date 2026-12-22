"""Exact tests for the angular measurements. Crossed quantities omit sqrt(10)."""
from fractions import Fraction as Q
from math import factorial,comb,sqrt
import tidal as t
def weight(h,v,u,y):
    # y = x^2
    D=v*y+(h-v)*(1-y)/2
    F=u*y*y+(2*v-3*u)*y*(1-y)+(2*h-4*v+3*u)*(1-y)**2/8
    return (Q(5,2)*(h-2*D+F/2),5*(D-F),Q(15,2)*F)
ax=(1,Q(0),Q(0))
ref=(1,Q(1,3),Q(2,15))
tilt=(1,Q(1,10),Q(0))
cross=(0,Q(1,14),Q(2,49))
def coeff(setting,j):
    a,d,e=[weight(*setting,Q(i))[j] for i in [0,1,2]]
    f=(e-2*d+a)/2
    return a,d-a-f,f
def B(d):
    return sum((-1)**j*comb(16,j)*Q(4**16,factorial(15-d))*(2-Q(j,4))**(15-d) for j in range(8))
K=t.scale*B(2)/2
def test():
    assert B(0)==Q(2330931341,1702701000) and B(2)==-Q(224228,14175)
    assert K==Q(-56057,23224320)
    assert Q(26*6,5)*Q(5*100,4*314)**8<Q(2,100)
    for j,p in enumerate([Q(1),Q(1,4),Q(0)]):
        assert coeff(ax,j)==t.weights[j]
        assert coeff(ref,j)==(1,0,0)
        b=2*p-1
        assert coeff(tilt,j)==(1-b/2,3*b/2,0)
        assert coeff(cross,j)==(Q(15,98)*b,-Q(45,98)*b,0)
    print('Angular identities T, V, S for four probe pairs. Neumann sum < 1.02.')
    ls=(3,4,6,12)
    ws=[Q(i,25) for i in (-3,16,-36,48)]
    assert sum(ws)==1 and all(sum(w/l**k for w,l in zip(ws,ls))==0 for k in (2,3,4))
    for j in range(3):
        raw=[l*t.values(Q(l),l)[j] for l in ls]
        m0,m2,m4=t.weights[j]
        b1=sum((-1)**i*comb(16,i)*Q(4**16,factorial(15))*(Q(8-i,4))**17/(16*17) for i in range(8))
        for l,v in zip(ls,raw):
            assert v==K*(m0+m2+m4)+t.scale*((m2+6*m4)*B(0)/l**2+6*m4/l**3+12*m4*b1/l**4)
        assert sum(w*z for w,z in zip(ws,raw))==[Q(5,2)*K,0,0][j]
    print('Four exact arrival integrals per column recover axial endpoints 5/2,0,0.')
    vv=sum(w*w*l*l*(65+2*l*l) for w,l in zip(ws,ls))+Q(25,4)*747
    assert vv<451**2
    assert Q(34,10)*451 < Q(65,1000)*Q(5,2)*Q(95,100)*(-K)*65536*64
    print('Seven-setting test. Tensor fraction error < .065 under joint noise bounds.')
    print('B(0), B2(0), K',B(0),B(2),K)
    print('p    Jref*1e6    Jtilt3*1e6    Jtilt6*1e6    crossed mean A=8192')
    save=t.weights
    try:
        for p in [Q(0),Q(1,4),Q(1,2),Q(4,5),Q(1)]:
            def blend(setting):
                return tuple(p*x+(1-p)*y for x,y in zip(coeff(setting,0),coeff(setting,2)))
            a=blend(ax)
            m2,m4=[sum(x/Q(2*i+1+j) for i,x in enumerate(a)) for j in (2,4)]
            assert m2==(3+8*p)/21 and m4==(3+20*p)/63 and 6*m4==5*m2-Q(3,7)
            assert a[-1]/Q(5,16)==6-5*p
            t.weights=tuple(map(blend,[ref,tilt,cross,ax]))
            t.averaged.cache_clear()
            out=[]
            for L in (3,6):
                assert t.slope(L)[:3]==[0]*3
                r,s,x,_=[L*v for v in t.values(Q(L),L)]
                assert r==K and s==2*p*K+3*(2*p-1)*t.scale*B(0)/(2*L**2)
                assert 49*x==15*(r-s)
                if L==3:
                    z=8192*x/3
                    assert x/3==(2*p-1)*Q(78471870739,328069345443840)
                out.append(s)
                for i in range(2*L-4,2*L+5):
                    h=t.values(Q(i,2),L)
                    assert 49*h[2]==15*(h[0]-h[1])
            assert (4*out[1]-out[0])/(6*K)==p
            print('%4.2f %12.7f %14.7f %14.7f %14.8f'%(float(p),float(K)*1e6,float(out[0])*1e6,float(out[1])*1e6,float(z)*sqrt(10)))
    finally:
        t.weights=save
        t.averaged.cache_clear()
    assert save[1][2]/save[0][2]==-4
    for i in range(11):
        for j in range(11-i):
            a,v=Q(i,10),Q(j,10)
            s=1-a-v
            assert a-4*v+6*s==6-5*(a+v/4)-35*v/4
    print('vector passes as p=1/4. Axial slope -4 versus +19/4.')
    x=Q(68,100)
    assert 10*z*z>83*x*x and Q(398,1000)*(x-x**3/6)>Q(249,1000)
    assert (Q(125,16)+10)*4096**2+1<299000000
    def lower_exp(x):
        return sum(x**j/factorial(j) for j in range(25))
    assert Q(36,100000)*lower_exp(128*Q(249,1000)**2)>1
    print('pure endpoint sign success > .749, 64 trials majority error < .00036')
    var=16*36*137+37*9*83
    assert var==106551
    n=4096
    A=65536
    x=Q(34,10)
    assert 4/(x*Q(25,10)*lower_exp(x*x/2))<Q(2,1000)
    assert x*x*747 < (K*A/20)**2*n
    assert x*x*var < (6*Q(95,100)*K*A*Q(25,1000))**2*n
    print('4096 per setting, A=65536, error < .025 with probability > .998')
if __name__=='__main__':test()
