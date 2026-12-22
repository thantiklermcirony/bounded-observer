"""Exact-integer inequalities and interval continuation for Basin.md.
Only Python standard library. Printed bounds are checked before printing."""
from fractions import Fraction as Q
from math import factorial, isqrt

A, C, M = Q('.00080594'), Q('.00034124'), 10**11
L = A/M**2
S = 10**18
TURNS = 454106935316


def root(x):
    d=10**40
    u=isqrt((d*d*x.numerator)//x.denominator)
    return Q(u,d),Q(u+1,d)


def atan_recip(q):
    z=sum(Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(24))
    return z,z+Q(1,49*q**49)


def expo(x):
    """Outward interval for exp(x) for nonnegative rational x below 3."""
    assert 0 <= x <= 3
    s=sum(x**k/factorial(k) for k in range(48))
    return s,s+x**48/factorial(48)/(1-x/49)


def skip():
    a,b=atan_recip(5)
    c,d=atan_recip(239)
    pl,ph=16*a-4*d,16*b-4*c
    lo,hi=root(A+C)
    q=A/(A+C)
    t=sum(q**j/(2*j+1) for j in range(200))
    fl=2*M*t/(3*hi)
    fh=2*M*(t+q**200/(401*(1-q)))/(3*lo)
    assert Q('2853238023889.239574')<fl<fh<Q('2853238023889.239575')
    assert Q('23.397507')<fl-2*TURNS*ph<fh-2*TURNS*pl<Q('23.397508')
    print('2853238023889.239574 < F0 < 2853238023889.239575')
    print(f'23.397507 < F0 - 2*pi*{TURNS} < 23.397508')
    # Small-h phase estimate. Interval also covers C variations used in the text.
    top=Q('.03')
    cmin=Q('.998')
    assert 1-3*top**2>cmin**2
    tiny=Q('1e-16')
    csmall,clarge=C*(1-tiny),C*(1+tiny)
    lamterm=3*L/(2*(root(A+csmall)[0]/M-root(L)[1]))
    assert lamterm<Q('3e-12')
    drift=top*(Q(8,9)+(1-cmin+3*top)/(1+cmin))+lamterm
    assert drift<Q('.029') and drift+Q('1.5')*top<Q('.074')
    assert 2/(3*top*(1-L/top**2))+Q('.074') < Q('23.397507')
    assert 2/(3*Q('.028')) > Q('23.397508')+Q('.029')
    # F and Z both between 2/(3h) and 2/(3h)/(1-L/h^2).
    h=Q('.028')
    assert 2/(3*h)*(L/h**2)/(1-L/h**2)<Q('1e-15')
    assert Q('23.366')<Q('23.397507')-Q('.0001')-Q('.029')-Q('1e-15')
    assert Q('23.429')>Q('23.397508')+Q('.0001')+Q('.029')+Q('1e-15')
    # Redshift up to the skipped crossing.
    int_hr2=top**2*(Q(1,2)+Q(5,8)/cmin)
    err=(Q('1.5')*top+3*int_hr2/(1+cmin))/(1-Q('1.5')*top)
    assert err<Q('.05')
    exp_hi=expo(Q('.05'))[1]
    assert 28200000**3 < 4*M*M/(9*clarge*Q('23.429')**2*exp_hi)
    assert 29300000**3 > 4*M*M*exp_hi/(9*csmall*Q('23.366')**2)
    # The Chapter 28 corrected-energy comparison has ample slack at this precision.
    assert L/(3*csmall*10600**3*(1-Q('.00003'))/M**2)<Q('1e-11')
    assert top*Q('1.26')/(cmin-Q('1.5')*top)<Q('.04')
    assert Q('.63')-Q('.63')**3/6 > Q('.58')
    print('At the selected minimum: 23.366 < Z < 23.429 and 28200000 < y < 29300000.')
    # Nearby C changes F0 by more than pi plus two angle error allowances.
    shift=Q('4e-12')
    assert M*shift/(3*root(A+C*(1+shift))[1]*(1+shift))>ph+2*Q('.074')
    assert M*shift/(3*lo)<4
    assert M*Q('1e-16')/(3*root(A+C*(1-Q('1e-16')))[0]*(1-Q('1e-16')))<Q('.0001')
    assert 9*L*24**2<4*Q('1e-18')


def ceil(p,q):
    return -(-p//q)

def track(steps=4096):
    """Angles in steps of 1/steps. All floating-point prints are descriptive only."""
    zl,zh = 23366*S//1000,23429*S//1000
    nl,nh = 0,0
    assert S%(2*steps)==0
    pad=S//(2*steps)+S//10**10
    def trig(q):
        # Floor of scaled truncated sine and cosine at 1/q.
        return S*(120*q**4-20*q**2+1)//(120*q**5),S*(720*q**6-360*q**4+30*q**2-1)//(720*q**6)
    s,c=trig(2*steps)
    sn,cs=trig(steps)
    assert steps==4096 and 10*22*steps<S//10**10
    assert S < factorial(7)*steps**7
    begin=saw=False
    events=[]
    for j in range(22*steps):
        lower = zl-8*S//steps
        upper = zh
        assert lower>0 and upper < 24*S
        sl,sh=s-pad,s+pad
        cl,ch=c-pad,c+pad
        s2lo=max(0,abs(s)-pad)**2
        s2hi=(abs(s)+pad)**2
        c2lo=max(0,abs(c)-pad)**2
        c2hi=(abs(c)+pad)**2
        vals=(sl*cl,sl*ch,sh*cl,sh*ch)
        p,q=min(vals),max(vals)
        # 1 <= xi <= 1+1/S. Products sin*cos already carry scale S**2.
        prodlo=2*p*(S+int(p<0))//(S*(lower if p<0 else upper))
        prodhi=ceil(2*q*(S+int(q>0)),S*(lower if q>0 else upper))
        rootlo=isqrt(S*S-ceil(4*s2hi*S*S,3*lower**2))
        roothi=isqrt(S*S-4*s2lo*S*S//(3*upper**2))+1
        dlo,dhi=rootlo-prodhi,roothi-prodlo
        assert dlo>0
        rate=ceil(2*(S+1)*c2hi,S*dlo)
        assert rate<8*S
        # The acceleration criterion is cos^2(theta) < 1/3 + L/r^2.
        maybe=(3*c2lo*10**12 < (10**12+1)*S*S)
        certain=(3*c2hi<S*S)
        if maybe and not begin:
            begin=True
            saw=False
            duration=0
            start=(j,zl,zh,nl,nh)
        if begin and not maybe:
            assert saw
            events.append((start,end,duration))
            begin=False
        zl-=ceil(rate,steps)
        zh-=2*c2lo//(steps*dhi)
        nl+=2*S**3//(3*steps*upper*dhi)
        nh+=ceil(2*S*S*(S+1),3*steps*lower*dlo)
        if maybe: duration+=ceil(2*S*S*(S+1),3*steps*lower*dlo)
        s,c=(s*cs+c*sn)//S,(c*cs-s*sn)//S
        if certain and not saw:
            end=(j+1,zl,zh,nl,nh)
            saw=True
    assert not begin and len(events)==7
    print('Possible acceleration intervals in the final sweep')
    assert c < -9999*S//10000-S//10**10
    print(' angle at forward exit, Z range, N range, upper duration')
    return zl,zh,nl,nh,events

def report():
    zl,zh,nl,nh,events=track()
    def dec(x,s):
        return f"{(1000*x)//s/1000:.3f}"
    def box(u,v,k=S):
        return f'({dec(u,k)},{ceil(1000*v,k)/1000:.3f})'
    for start,end,dur in events:
        print(box(start[0],end[0],4096),box(end[1],start[2]),
              box(start[3],end[4]),f'< {ceil(1000*dur,S)/1000:.3f}')
        assert Q(dur,S)<Q('.416')
    # Last acceleration in this backwards sweep, hence first in forward time.
    start,end,_=events[-1]
    assert Q(end[1],S)>Q('2.612') and Q(start[2],S)<Q('2.720')
    assert Q(start[3],S)>Q('1.349') and Q(end[4],S)<Q('1.373')
    assert 28200000*expo(Q('1.349'))[0]>108000000
    assert 29300000*expo(Q('1.373'))[1]<116000000
    assert 2/(3*Q('2.720'))>Q('.245') and 2*(1+Q(1,S))/(3*Q('2.612'))<Q('.256')
    assert Q('.245')*M/116000000>211 and Q('.256')*M/108000000<238
    print('Earliest episode ends at 108000000 < y < 116000000, 211 < H/y < 238.')
    assert Q(zl,S)>Q('1.112') and Q(zh,S)<Q('1.254')
    assert Q(nl,S)>Q('2.002') and Q(nh,S)<Q('2.082')
    assert 28200000*expo(Q('2.002'))[0]>208000000
    assert 29300000*expo(Q('2.082'))[1]<236000000
    assert 4*Q('.9999')**2/(3*Q('1.254')**2)>Q('.92')**2
    assert 2*(1+Q(1,S))/(3*Q('1.112'))<Q('.60')
    assert 3-Q('.5')/(Q('1.732')*Q('.92')**2)>Q('1.95')
    assert (Q(246,208))**3*Q('.60')<1
    assert (Q(330,236))**39>(3/Q('.92')**2)**10
    print('At angle 22: 208000000 < y < 236000000 and |v|/m > 0.92.')
    print('First H/m = 1 backwards: 246000000 < y < 330000000.')


def hill():
    """Independent local hill estimates. Decimal constants are rational."""
    a,b=Q('.397'),Q('.459')
    # h and the comparison for a long stay in the top box.
    d=Q('.05')
    assert Q('.575')**2<(1-d*d)/3 and (1+d*d)/3+L<Q('.58')**2
    assert 1-2*d*d-d*d/Q('.575')>Q('.99')
    assert Q('2.17')*Q('.45')<Q('.99')
    assert Q('2.17')-Q('.45')<3*Q('.575')
    assert Q('.1')*Q('2.62')/(expo(Q('2.17')/Q('.58')/2)[0]**120-1)<Q('1e-98')
    # Forward departure velocity ratio u/sin(x).
    def characteristic(z):
        return z*z+z*root(3+9*L)[1]-1
    assert characteristic(Q('.4568'))<0
    assert Q('.4569')**2+Q('.4569')*Q('1.73205')>1
    assert Q('1.73205')**2<3
    forcing=Q(2,3)*d**3+Q('.457')*d*d*d/Q('1.15')
    err=forcing/Q('2.17')+Q('.073')/expo(Q('2.17')/Q('.58')/2)[0]**6
    assert (Q('.4568')*d-err)/d>a
    assert (Q('.4569')*d+err)/(d-d**3/6)<b
    assert 1-b*b-Q('1.732')*b<0
    assert (2*a*a-3*L)/(1+2*a*a)>Q('.23')
    assert 3*(Q('1.5')+Q('4.5')*L/Q('.23'))<Q('2.1214')**2
    assert 1-a*a-Q('2.1214')*a>0
    rmin2=3*a*a*(1+3*L)/(1+2*a*a)-3*L
    rmax2=3*b*b*(1+3*L)/(1+2*b*b)-3*L
    assert Q('.599')**2 < rmin2 < rmax2 < Q('.667')**2
    assert Q('.345')**2 < rmin2/3+L and rmax2/3+L < Q('.386')**2
    # Duration from d to exit. sin(x) > .83, cos(x) > .48.
    assert Q('.83')**2 < (1+3*L)/(1+2*b*b)
    assert Q('1.733')**2>3
    assert expo(Q('3.5')*Q('1.733')*b)[1]<Q('.83')/d
    # tan(x/2) = sqrt((1-cos x)/(1+cos x)) < .60.
    assert Q('.48')**2<Q('.23')+Q('.001')<(2*a*a-3*L)/(1+2*a*a)
    assert Q('.52')/Q('1.48')<Q('.6')**2
    assert expo(Q('4.7')*a/Q('.58')/2)[0]**2>Q('.60')/(d/2)
    print('Long hill departure: .599 < r_exit < .667 and 3.5 to 4.7 e-folds after x=.05.')
    print('60 e-folds within the top box: backward width in u at fixed x < 1e-98.')
    # y bounds for a hypothetical nearby C with the same present phase.
    h=Q('.386')
    r=Q('.667')
    c=Q('.744')
    assert c*c<1-r*r and Q('1.10')*r-(Q('1.10')*r)**3/6>r
    assert Q('1.10')*Q('1.415')*h<Q(2,3)
    assert Q('1.414')**2<2-3*L/Q('.345')**2
    assert 1-Q('.345')*Q('1.414')<Q('.514')
    dl,du=1-3*h*Q('.55'),1+3*h*Q('.55')
    err=Q('1.10')**3*Q(5,8)*h*h/(c*dl)
    assert err<Q('.459')
    rlo=dl*(1-err)/Q('.514')
    rhi=du/dl
    shift=Q('4e-12')
    assert Q('.599')**2*M*M/(3*C*(1+shift)*rhi)>91000000**3
    assert r*r*M*M/(3*C*rlo)<225000000**3
    assert Q('.345')*M/225000000>153 and Q('.386')*M/91000000<425
    print('Nearby tuned hill: 91000000 < y_exit < 225000000, 153 < H_exit/y_exit < 425.')


if __name__=='__main__':
    skip()
    report()
    hill()
