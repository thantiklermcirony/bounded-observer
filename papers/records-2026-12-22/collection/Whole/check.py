"""Whole project inverse check. Python 3.12 and python-flint 0.9.0."""
from flint import arb as F,ctx
ctx.prec=128
A=F('.00080594')
C=F('.00033987793462')
B=F('.02237')*(F('147.76460497')/F('2997.92458'))**2
R=F('2.4729027417213614e-5')*(F('147.76460497')/F('2997.92458'))**2*(1+F(7)/8*(F(4)/11)**(F(4)/3)*F('3.044'))
M=C-B
Y=F(10)**6
m=F(10)**11
assert A>0 and M>0 and B>0 and R>0
def show(label,*v):
    print(label,*[x.str(10,radius=False) for x in v])
def background():
    h=(A+C*Y**3+R*Y**4).sqrt()/m
    d=1/(1-3*h*h).sqrt()
    s=F(3)/2*h*d
    assert h<F('.0032') and s<F('.0048')
    # e decreases from 3 M Y^3/2. y=a(today)/a.
    I=((A+M*Y**3)*Y.log()+B*Y**3/3+R*Y**4/4)/m**2
    L=F(3)/2*(h*d+2*I*d**3)/(1-s)
    grad=F(3)/2*(3*h*d+2*h*h*d**3)/(1-s)
    lo=(-L).exp()/(1+s)
    hi=L.exp()/(1-s)
    show('H_initial/m, s, I_bound, L_bound, slope_error_bound',h,s,I,L,grad)
    show('energy ratio bounds',lo,hi)
    show('H ratio bounds',lo.sqrt(),hi.sqrt())
    show('inferred y / y bounds',lo**(F(1)/3),hi**(F(1)/3))
    assert grad<F('.015') and L<F('.0049')
    assert lo>F('.9902') and hi<F('1.0098')
    assert lo.sqrt()>F('.995') and hi.sqrt()<F('1.005')
    assert lo**(F(1)/3)>F('.9967') and hi**(F(1)/3)<F('1.0033')
def excursion():
    # Partition log y. Enclose positive terms independently, with no interpolant.
    n=65536
    step=Y.log()/n
    lo=[F(0),F(0)]
    hi=[F(0),F(0)]
    def vals(t):
        y=t.exp()
        return A+C*y**3+R*y**4,F(3)/2*M*y**3,F(3)/2*C*y**3+2*R*y**4
    prev=vals(F(0))
    for i in range(n):
        nxt=vals((i+1)*step)
        for j in (0,1):
            lo[j]+=(prev[j+1]/nxt[0]).sqrt()
            hi[j]+=(nxt[j+1]/prev[0]).sqrt()
        prev=nxt
    for j,label in enumerate(('cold only','all material')):
        a=lo[j]*step/F.pi()
        b=hi[j]*step/F.pi()
        show('excursion / pi, '+label,a,b)
        assert a>F(('3.269','5.641')[j]) and b<F(('3.273','5.646')[j])

def forecast():
    # Forecast proper time to double a. True doubling lies in the modelled era.
    logy=Y.log()
    ell=F(2).log()
    bins=8192
    dt=ell/32
    a=logy/(2*bins)
    q=F(28)/(2*65536)
    quad=dt**2*(2*dt).exp()/6
    ideal_lo=F('.995')/F('1.0033')**2
    ideal_hi=F('1.005')/F('.9967')**2
    show('ideal forecast ratio bounds',ideal_lo,ideal_hi)
    assert ideal_lo>F('.988') and ideal_hi<F('1.012')
    lo=ideal_lo*(-2*a-q).exp()*(1-quad)
    hi=ideal_hi*(2*a+q).exp()*(1+quad)
    show('finite forecast ratio bounds',lo,hi)
    assert lo>F('.986') and hi<F('1.014')
    grids=[(-dt*(2*j+1)/2).exp() for j in range(32)]
    table=[]
    for k in range(bins):
        y=(logy*(2*k+1)/(2*bins)).exp()
        value=F(0)
        for f in grids:
            z=y*f
            value+=1/(A+(C+R*z)*z**3).sqrt()
        v=((dt*value).log()+24)*65536/28
        code=int(v.floor().unique_fmpz())
        assert code>=0 and code<65536 and code<v and v<code+1
        table.append(code)
    assert all(i>=j for i,j in zip(table,table[1:]))
    print('distinct forecast values',len(set(table)))
    print('codes checked, endpoints',len(table),table[0],table[-1])
    return table

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions must be enabled')
    show('A C B C_c R',A,C,B,M,R)
    background()
    excursion()
    forecast()
