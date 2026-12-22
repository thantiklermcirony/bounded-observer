"""Local conservation, tidal response and alternative-law controls. Exact arithmetic."""
from fractions import Fraction as F
from random import Random

rng = Random(981207)
def draw(lo=-10,hi=10):
    return F(rng.randint(lo,hi),11)

def run_trial(i):
    r,U,V,H,B,p,q,DQ,DJ = (draw(5,30),draw(11,20),draw(),draw(),draw(1),
                          draw(1),draw(1),draw(),draw())
    x = (U*U-V*V)/r**2
    alpha,beta,cosmo = (draw(1) if i%3 else F(0),
                        draw(1) if i%3==2 else F(0),draw())
    m = x+alpha*x**2+beta*x**3-cosmo/3
    mp = 1+2*alpha*x+3*beta*x**2
    h = 1/(2*mp)
    hp = -(alpha+3*beta*x)/mp**2
    f,fp = 3*h*m-x,3*(hp*m+h*mp)-1
    assert h>0 and 2*h*fp-2*(x+f)*hp==h
    Q,J = p+q,p-q
    b = r*h
    Ut,Vt = -r*f-b*Q,b*J
    DU,DV = H*V+b*J,H*U+r*f-b*(B+Q)
    Bt = -(H+2*U/r)*B
    Qt,Jt = -DJ-2*(H+U/r)*Q-2*V*J/r,-DQ-2*(H+U/r)*J-2*V*Q/r
    xt = 2*(U*Ut-V*Vt)/r**2-2*x*U/r
    Dx = 2*(U*DU-V*DV)/r**2-2*x*V/r
    Ft,DF = U*f+r*fp*xt,V*f+r*fp*Dx
    bt,Db = U*h+r*hp*xt,V*h+r*hp*Dx
    # d(r^3 m) and the closed matter current
    L0,L1 = U*Q+V*J,V*(B+Q)+U*J
    assert 3*r*r*U*m+r**3*mp*xt==-r*r*L0
    assert 3*r*r*V*m+r**3*mp*Dx==r*r*L1
    L1t = Vt*(B+Q)+V*(Bt+Qt)+Ut*J+U*Jt
    DL0 = DU*Q+U*DQ+DV*J+V*DJ
    assert L1t+(2*U/r+H)*L1+DL0+2*V*L0/r==0
    def tide(l,k):
        return -f+2*(x+f)*fp-2*h*fp*B-2*h*hp*((B+l+k)*(l+k)-(l-k)**2)
    def residual(g):
        Ht = g-H**2
        Ct = -DF-Db*Q-b*DQ-H*DU-Ht*V-H*Vt-bt*J-b*Jt
        Lt = Db*J+b*DJ-H*DV-Ht*U-H*Ut-Ft+bt*(B+Q)+b*(Bt+Qt)
        return Ct,Lt
    G = tide(p,q)
    assert residual(G)==(0,0)
    delta = G-tide(p,0)-tide(0,q)+tide(0,0)
    assert delta==-8*h*hp*p*q
    assert residual(G-delta)==(V*delta,U*delta)
    if not i%3:
        assert G==x-B/2 and 2*f==x-cosmo
    else:
        assert residual(G-delta)!=(0,0)
    # Diagonal trial-geometry condition with Y=0 and b(s)=-m'(s).
    assert (x*(mp-1)==0)==(i%3==0)
    return delta!=0

if __name__=="__main__":
    fails = sum(run_trial(i) for i in range(300))
    assert fails==200
    print("300 exact trials passed for mass, current and both constraint derivatives.")
    print("Removing the two-beam term fails both-constraint consistency in",fails,"of 300.")
    print("All 200 nonlinear slopes also fail the diagonal test at Y=0.")
    x,p,q,a = F(1,400),F(1,200),F(1,200),50
    delta = 4*a*p*q/(1+2*a*x)**3
    assert delta==F(8,3125)
    print("Quadratic example:",delta,"=",float(delta))

def sideways(a,x,u,v,y):
    m=x+a*x*x
    h=1/(2*(1+2*a*x))
    hp=-a/(1+2*a*x)**2
    f=3*h*m-x
    fp=3*hp*m+F(1,2)
    d=y+f
    k=1-2*(hp/h)*(y-x)
    s=(v-y+k*(u-x))/(2*d)
    Q=((u-x)/s-x-f)/h
    rho=d/h
    B=rho-Q
    assert min(B,Q,s,d)>0
    A=-f-h*Q
    G=-f+2*(x+f)*fp-2*h*fp*B-2*h*hp*rho*Q
    Y=h*(B+Q)-f
    # Forward Lorentz transformation, using independent tide G.
    assert ((1+s)*x-s*A,(1+s)*Y-s*G,Y)==(u,v,y)
    # Both mixed components share the same boost factor.
    if v!=y:
        assert Y!=G and u-(v-Y)*(x-A)/(Y-G)==x
    R=(1+s)*(B+Q)
    assert R==rho+((v-y)+k*(u-x))/(2*h)
    if a==0: assert R==u+v+y
    return s,Q,B,R

if __name__=="__main__":
    triple=F(19,4800),F(79,24000),F(1,400)
    print("Spatial curvature in each boosted frame:",*triple)
    for a in (0,50):
        rows=[sideways(a,F(i,200000),*triple) for i in range(400,501)]
        print("alpha",a,"different densities at 101 inputs",len(set(row[-1] for row in rows)))
        for ix in (0,100):
            print("x",F(ix+400,200000),"s Q B density",*rows[ix])
        assert len(set(row[-1] for row in rows))==(1 if a==0 else 101)
        assert rows[0][-1]-rows[-1][-1]==(F(11,240000) if a else 0)
