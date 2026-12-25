"""One-path returns. Invented examples with rational arithmetic only."""
from fractions import Fraction as F

def cosine(c,k):
    """cos(k*t) as a polynomial in cos(t)."""
    a,b=F(1),c
    for _ in range(abs(k)):
        a,b=b,2*c*b-a
    return a

def moments(s):
    """First three moments of 1-cos(gap angle)."""
    x,y,z=s
    return 1-x,(3-4*x+y)/2,(10-15*x+6*y-z)/4

def defect(s):
    a,b,c=moments(s)
    assert a>0 and a*c>=b*b
    return a*c-b*b

def return_list(labels,weights,c):
    assert len(labels)==len(weights) and sum(weights)==1
    return [sum(a*b*cosine(c,k*(x-y))
                for x,a in zip(labels,weights)
                for y,b in zip(labels,weights)) for k in (1,2,3)]

def one_word(c):
    half=F(1,2)
    left=return_list((-1,0),(half,half),c)
    right=return_list((0,1),(half,half),c)
    together=return_list((-1,0,1),(half/2,half,half/2),c)
    assert left==right and defect(left)==0<defect(together)
    u,v,_=moments(left)
    assert v/u==1-c and u*u/v==half
    print("Different outer labels never jointly visited on either short path.")
    print("Shared-path defect",defect(left)," independent-pair defect",defect(together))

def geometric_cos(c,z):
    """Average of cos(k*t) under mass (1-z)*z**k for k >= 0."""
    return (1-z)*(1-z*c)/(1-2*z*c+z*z)

def weak(c,z):
    print("Weak coupling. One initial control repeated a geometric number of times.")
    print("sin^2(angle)    mean outer weight    third-moment defect")
    prev=1
    for b in [10,100,1000,10000,1000000]:
        u=F(1,b)
        c2=1-2*u
        first=geometric_cos(c2,z)
        second=geometric_cos(2*c2*c2-1,z)
        eh=(1-first)/2
        eh2=(3-4*first+second)/8
        assert 0<eh2<eh<1
        s=[]
        for j in (1,2,3):
            x=cosine(c,j)
            y=cosine(c,2*j)
            s.append(x*x+2*x*(y-x)*eh+(y-x)**2*eh2)
        D=defect(s)
        assert 0<D<prev
        print('%12s    %17.10f    %19.12f'%(u,float(eh),float(D)))
        prev=D
    for k in range(80):
        h=(1-cosine(c2,k))/2
        weights=[h/2,(1-h)/2,(1-h)/2,h/2]
        assert return_list((-2,-1,1,2),weights,c)==[
            ((1-h)*cosine(c,j)+h*cosine(c,2*j))**2 for j in (1,2,3)]
    print("80 four-label single-word formulas agree.")

def slow():
    print("Two reflecting controls after 20 lazy steps.")
    print("gap     squared distance from limit    overlap deficit")
    for b in (10,100,1000,1000000):
        # The bisector is written in coordinates (z,x/sin(theta)).
        gamma=F(1,b)
        c=1-2*gamma
        s2=1-c*c
        u=(1+c,F(1))
        norm=(1+c)**2+s2
        for k in range(21):
            z,x=u
            nz=z*c+x*s2
            n2=z*z+s2*x*x
            assert n2/norm==(1-gamma)**(2*k)
            # The two reflections send a -> 2 n(n.a) - a.
            dot_z=2*z*z-n2
            dot_n=2*nz*nz-n2
            deficit=(n2-(dot_z+dot_n)/2)/(2*norm)
            assert deficit==gamma*(1-gamma)**(2*k)
            u=((z+c*nz)/2,nz/2)
        dist=n2/(2*norm)
        assert deficit==2*gamma*dist
        print('%-10s     %.10f                 %.10f'%(gamma,float(dist),float(deficit)))

if __name__=='__main__':
    c=F(24,25)
    one_word(c)
    weak(c,F(1,2))
    slow()
    print("PASS. Exact comparisons. Decimal columns rounded for display.")
