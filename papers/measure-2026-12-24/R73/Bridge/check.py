"""Constants for the smooth-data implication. No asserted grid threshold for convergence."""
from flint import arb as A,ctx
ctx.prec=192
one=A(1)
def S(q,u):
    if q==1:return u.sin()
    if q==0:return u
    b=A(-q).sqrt()
    return (b*u).sinh()/b
def gain(q,d,high):
    w=one/256
    W=A('.004')
    if high:
        return (1+d+W).sqrt()*S(q,A('.15')+A('6.06')*(1+d+W/2).log()+A('3.43')*W)
    t=1+d+w/2
    return t.sqrt()*S(q,A('.15')+A('5.94')*t.log())
def main():
    # dA is the write-edge clock step. Use contrast divided by dA.
    assert A('1.14')*A('1.26')*A('6.3')**2/(2*4096**2)<A('1.8e-6')
    assert (A("1.129")/A("1.25393")).sqrt()<A(".951")
    m=2**20
    P=A(".001")
    eg=A('5e-7')
    eps=A('2e-8')
    er=A("1e-8")
    E1=er+eps+4*P*(eg+A('1.8e-6'))/A('.045')
    E2=er+eps
    def tail(p,e):
        return A(8*m).sqrt()/(m*(A.pi()*e/p).sin())**8
    failure=(2*tail(P,eps)+tail(one/16,eg))**2
    print('First and last error ceilings %.6g %.6g. Fourier probability bound %.6g.'%(float(E1),float(E2),float(failure)))
    assert failure<A('1e-14')
    M0=A('.149')*A('.7')/512
    M1=A('.152')*A('1.3')/512
    for q in (1,0,-1,-2):
        g,G,l,L=[gain(q,d,k) for d in (one/8,one/4) for k in (False,True)]
        lo1,hi1=M0/G,A('1.30')*M1/g
        lo2,hi2=M0/L,A('1.30')*M1/l
        assert lo1>A('.00012') and lo2>A('.00005')
        assert hi1<A('.0008') and hi2<A('.0008')
        a=g/L/A("1.008")*(1-E2/lo2)/(1+E1/lo1)
        b=G/l*A("1.042")*(1+E2/lo2)/(1-E1/lo1)
        print('q=%2d, turns bounded below %.6g %.6g. Ratio %.6f..%.6f.'%(q,float(lo1),float(lo2),float(a),float(b)))
        assert a>A(['.71','.52','.41','.33'][1-q]) and b<A(['.78','.60','.48','.40'][1-q])
    assert A('.06')/4+A('.01')/32+A('2.3e-6')<one/32
    print("All four Ray bands survive the combined allowances.")
main()
