"""Exact design arithmetic and independent tests of an autonomous Z-contact reader."""
from math import pi,sqrt,cos,sin
from fractions import Fraction as F
import numpy as np

eye=np.eye(2)
X=np.fliplr(eye)
Z=np.diag([1.,-1.])
Y=1j*X@Z
M=np.kron(eye,Y)
k=np.kron

def evolve(h,t):
    v,u=np.linalg.eigh(h)
    return (u*np.exp(-1j*t*v))@u.conj().T

def design():
    x=(19+sqrt(61))/16
    b=-5/8*sqrt(3/x)
    B=sqrt(189/(128*x))
    return sqrt(x),b,B,sqrt(11/8-B*B)

def fields(r,s,vals,phi=0.):
    f,b,B,c=vals
    a=sqrt(1-r*r)
    h=s*f*k(a*(cos(phi)*X+sin(phi)*Y)+r*Z,eye)
    return h + k(Z,b*eye+B*Z)+k(eye,c*X)

def read(r,s,vals,t=pi,phi=0.):
    u=evolve(fields(r,s,vals,phi),t)
    v=k(eye,np.array([[1],[1j]])/sqrt(2))
    w=u@v
    ok=w.conj().T@((np.eye(4)-s*M)/2)@w
    return np.linalg.eigvalsh(ok)[0].real

def invert(r,p,q,m,n):
    l1=(p*p+q*q)/2
    l2=(m*m+n*n)/2
    p1=(p*p-q*q)/2
    p2=(m*m-n*n)/2
    D=l1-l2
    if not D or not p1 or not p2 or not q or not n:return
    S=(p1*p1-p2*p2)/(4*D)
    y=(l1+l2)/2-S
    det=y*y-D*D/(4*r*r)
    if det<=0 or y<=0:return
    x=(y+sqrt(det))/2
    B2=(S*(l1-S)-p1*p1/4)/(x*(1-r*r))
    if not S>B2>0:return
    return sqrt(x),D/(4*r*sqrt(x)),sqrt(B2),sqrt(S-B2)

def tuned(r):
    # Nondegenerate seed. Require bounded fields in physical units.
    f,b,B,c=1.,.5,.8,.55
    S=B*B+c*c
    raw=[]
    for s in [1,-1]:
        L=1+S+b*b+2*s*r*b
        P=2*sqrt(S*(L-S)-B*B*(1-r*r))
        raw.extend([sqrt(L+P),sqrt(L-P)])
    for j in range(23):
        scale=2**j
        grid=[int(round((t*scale-i)/2)*2+i) for t,i in zip(raw,[0,1,1,1])]
        vals=invert(r,*grid)
        if vals and max(abs(u) for u in vals[1:])<1.1*vals[0]:
            return vals,grid
    raise ArithmeticError(r)

def exact():
    # Q[sqrt(61)], u+v sqrt(61). Only rational operations in these checks.
    def mul(w,z):
        return w[0]*z[0]+61*w[1]*z[1],w[0]*z[1]+w[1]*z[0]
    x=(F(19,16),F(1,16))
    bar=(x[0],-x[1])
    assert mul(x,bar)==(F(75,64),0)
    assert x[0]+bar[0]==F(19,8)
    assert mul(x,tuple(u*F(189,150) for u in bar))==(F(189,128),0)
    for s,L,R in [(1,F(5,2),F(9,4)),(-1,5,16)]:
        val=F(19,8)-s*F(5,4)
        assert val+F(11,8)==L
        assert 4*(val*F(11,8)-F(2,3)*F(189,128))==R
    print('Exact quadratic-field parameter identities verified')

def main():
    exact()
    r=1/sqrt(3)
    v=design()
    assert np.allclose(v,invert(r,2,1,3,1),atol=1e-13,rtol=0)
    print('Clock scale and dimensionless b B c',*('%.10f'%t for t in v))
    print('Physical read time %.9f'%(pi*v[0]))
    for s in (1,-1):
        H=fields(r,s,v)
        print('s=%+d spectrum'%s,*('%.6f'%l for l in np.linalg.eigvalsh(H)))
        for phi in np.linspace(0,2*pi,23):
            h=fields(r,s,v,phi)
            U=evolve(h,pi)
            assert np.linalg.norm(U.conj().T@M@U+s*M)<1.e-11
            assert np.linalg.norm(U@U-np.eye(4))<1.e-11
            assert np.linalg.norm(U-((h@h-2.5*np.eye(4))/1.5 if s==1 else -np.eye(4)))<1.e-11
    print('46 azimuth/sign checks, full pointer conjugation and twice-time return')
    for s,t in ((1,1),(1,-1),(-1,1),(-1,-1)):
        U=k(evolve(fields(r,s,v,.73),pi),evolve(fields(r,t,v,-.61),pi))
        parity=k(M,M)
        assert np.linalg.norm(U.conj().T@parity@U-s*t*parity)<1.e-11
        initial=(np.eye(16)+parity)/16
        final=U@initial@U.conj().T
        assert abs(np.trace(final@parity)-s*t)<1e-11
        assert abs(np.trace(final@k(M,np.eye(4))))<1e-11
    print('All four relative products verified, including real unbiased correlated inputs')
    for e in (0,.001,.01,.025,.05,.10,.25,.50,1.):
        lo=min(read(r,s,v,t=pi*(1+d*e)) for s in [1,-1] for d in [1,-1])
        print('Time offsets +/- %6.2f%%  minimum over signs, offsets and all target states %.9f'%(100*e,lo))
        assert lo >= 1-min(1.,(3*pi*e)**2)-2e-12
    for e in [.001,.01,.03,.1]:
        import itertools
        lo=min(read(r,s,tuple((1+z*e)*t for z,t in zip(q,v))) for s in [1,-1]
               for q in itertools.product([-1,1],repeat=4))
        print('All 16 field-error corners +/- %4.1f%%  worst %.9f'%(100*e,lo))
    bflip=(v[0],-v[1],v[2],v[3])
    assert max(read(r,s,bflip) for s in [1,-1])<2.e-12
    for s in [1,-1]:
        U=evolve(fields(r,s,bflip),pi)
        assert np.linalg.norm(U.conj().T@M@U-s*M)<1e-11
    print('Reversing b alone inverts every label')
    tests=0
    for r in [.01,.05,.1,.25,.5,1/sqrt(3),.8,.95,.99,.999]+list(np.linspace(.015,.985,75)):
        vals,grid=tuned(r)
        for s in (1,-1):
            h=fields(r,s,vals,.21)
            U=evolve(h,pi)
            assert np.linalg.norm(U.conj().T@M@U+s*M)<5.e-8,(r,grid)
            tests+=1
        if tests<=20:print('r %.6f'%r,'levels',*grid,'physical time %.6f'%(pi*vals[0]))
    print(tests,'nondegenerate calibrated sign cases at 85 axis settings')
    from math import ceil
    for e in (.15,.07,.03,.01,.003,.001,.0001):
        j=ceil(1/e)
        for r,levels in [(e,(4*j,2*j+1,4*j-1,2*j+1)),(sqrt(1-e*e),(5*j+1,3*j,2*j,2))]:
            vals=invert(r,*levels)
            assert min(vals)>0 and max(vals[1:])<vals[0]
            for s in (1,-1):
                U=evolve(fields(r,s,vals),pi)
                assert np.linalg.norm(U.conj().T@M@U+s*M)<2.e-7
            print('small component %.4g'%e,'longitudinal' if r==e else 'transverse',
                  'time x component %.6f'%(pi*vals[0]*e))
    for s in (1,-1):
        for y in (0.,.31,1.):
            for time in (.14,.61,1.43):
                target=(eye+y*Y)/2
                H=s*k(X,eye)+k(Z,Z)
                U=evolve(H,time)
                mean=np.trace(M@U@k(target,(eye+X)/2)@U.conj().T)
                assert abs(mean-s*y*sin(sqrt(2)*time)**2)<1e-12
    print('18 endpoint checks, including partial transverse preparation')
    print('No unknown sign is used to design a reader. Numerical model only.')

if __name__=='__main__':main()
