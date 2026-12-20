"""Exact lattice and moment checks, plus a floating-point finite alias example.
Run python -B Passive.py in this directory. See Passive.md.
"""
from collections import defaultdict
from fractions import Fraction as Q
from math import pi, sin, cos, fsum
import Quiet

# Restrict an actually computed 3D impulse to the axial Fourier line
# by summing over the two transverse coordinates. The register checker
# returns twice D* R D, before the factor 1/4 for the first tick.
def axial(num,i,group):
    out=defaultdict(Q)
    for a in group:
        for (b,pos),v in num[a].items():
            if b in group:
                out[pos[i]]+=Q(v,8)
    return {k:v for k,v in out.items() if v}

def advance(old,now):
    # On an axial line 2C = (6 + X + X^-1)/4.
    out=defaultdict(Q)
    for k,v in now.items():
        out[k]+=Q(3,2)*v
        out[k-1]+=v/4
        out[k+1]+=v/4
    for k,v in old.items():
        out[k]-=v
    return {k:v for k,v in out.items() if v}

def reconstructed(end):
    num=Quiet.numerator()
    q=[Q(0)]*(end+1)
    for i in range(3):
        j,k=1+(i+1)%3,1+(i+2)%3
        A,B=(j,j),(k,k)
        base=axial(num,i,[A])
        assert base=={a:Q(b,8) for a,b in enumerate((1,-4,6,-4,1),-2)}
        assert axial(num,i,[B])==base and not axial(num,i,[A,B])
        old,now={},base
        for n in range(1,end+1):
            assert min(now)==-n-1 and max(now)==n+1
            assert all(sum(r**j*v for r,v in now.items())==0 for j in range(4))
            assert sum(r**4*v for r,v in now.items())==3*n
            q[n]-=sum(r**4*v for r,v in now.items())/24
            old,now=now,advance(old,now)
    assert all(q[n]==Q(-3*n,8) for n in range(1,end+1))
    return q

def filtered(ys):
    return 2*sum(ys[:-1])+ys[-1]

def fake(n):
    # The true excitation energies lie in (0,2*pi) in tick units.
    # Ground state, n excited levels, squared amplitudes w/2.
    samples=[(j+Q(1,2))*pi/n for j in range(n)]
    levels=[]
    for j,x in enumerate(samples):
        w=3/(16*n*sin(x/2)**2)
        levels.append((2*pi-x if j%2==0 else x,w))
    out=[fsum(w*sin(l*x) for x,w in levels) for l in range(1,n+1)]
    err=max(abs(out[l-1]+3*l/8) for l in range(1,n+1))
    # Stable relative tolerances allow for floating point sine reduction.
    assert err<2e-11*n
    assert abs(fsum(w for x,w in levels)-3*n/8)<2e-12*n
    cost=fsum(w*x for x,w in levels)
    assert 3*pi*n*n/(8*(2*n-1))<=3*pi*n/8<=cost<=3*pi*n/4+1e-10
    next_reading=fsum(w*sin((n+1)*x) for x,w in levels)
    assert abs(next_reading+3*(n-1)/8)<2e-11*n
    return cost

def phase():
    # Rational sin, cos from half-angle coordinates, both signs.
    cases=0
    for i in range(-30,31):
        a=Q(i,11)
        x,y=(1-a*a)/(1+a*a),2*a/(1+a*a)
        c,s=Q(1),Q(0)
        total=Q(0)
        for n in range(1,61):
            c,s=c*x-s*y,s*x+c*y
            h=total+s
            assert (1-x)*h==y*(1-c) and abs(h)<=2*n-1
            assert y<0 or h>=0
            total+=2*s
            cases+=1
    return cases

def main():
    ns=[1,2,4,8,12,16,32,64,128]
    q=reconstructed(max(ns))
    print("Three axis projections, moments 0 to 4, and inferred response through 128 ticks.")
    print("Rational frequency windows checked:",phase())
    print("ticks   trace    basic/pi   basic     stronger     fitted passive moment")
    for n in ns:
        h=filtered(q[1:n+1])
        assert h==Q(-3*n*n,8)
        floor=-h/(2*n-1)
        print("%5d %8s %11s %10.5f %10.5f %15.5f"%(n,q[n],floor,pi*float(floor),pi*float(-h/n),fake(n)))
    assert Q(3*13*13,8*25)*pi<8<Q(3*14*14,8*27)*pi
    assert 3*pi*6/8<8<3*pi*7/8
    print("Moment cap 8. First strict exclusion at tick 14 (basic) and 7 (stronger).")
    for n in range(1,129):
        for j in range(1,8192):
            x=pi*j/4096
            window=sin(x)*(1-cos(n*x))/(1-cos(x))
            assert pi*window+n*x>=-1e-10
    print("Strong window inequality checked numerically on 8191 phases for each of 128 lengths.")

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
