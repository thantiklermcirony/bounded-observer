"""R106 Lab. Offline replay from published graph coordinates.
Optional --verify-pdf LOCAL_FILE requires pypdf 6.10.0.
"""
import argparse
import csv
import hashlib
from fractions import Fraction as F
from math import acos, ceil, cos, isqrt, log, pi, sin, sqrt
from pathlib import Path

TITLE = "x_pt,gg_pt,ge_pt,eg_pt,ee_pt"
DIGEST = "ba6ebd007b16236ea3ec2b51590b06f547b082eda873bc0aac89a33645932b28"
# Bienfait et al., PRX 10, 021055, Fig 4(d), 6th page of
# https://clelandlab.uchicago.edu/pdf/bienfait_eraser_PhysRevX_2020.pdf


def extract(page):
    # PDF vector strokes in page points, origin bottom left.
    stack=[]
    matrix=(1,0,0,1,0,0)
    colour=()
    points=[]
    def pt(x,y):
        a,b,c,d,e,f=matrix
        return a*x+c*y+e,b*x+d*y+f
    for number,(args,op) in enumerate(page.get_contents().operations):
        if op==b"q": stack.append((matrix,colour))
        if op==b"Q": matrix,colour=stack.pop()
        if op==b"cm":
            a,b,c,d,e,f=map(float,args)
            u,v,w,z=matrix[:4]
            matrix=u*a+w*b,v*a+z*b,u*c+w*d,v*c+z*d,*pt(e,f)
        if op==b"SCN": colour=tuple(float(t) for t in args)
        if op in (b"m",b"l",b"c",b"y",b"v"):
            points.append(pt(*map(float,args[-2:])))
        if op==b"re":
            x,y,dx,dy=map(float,args)
            points.extend([pt(x,y),pt(x+dx,y+dy)])
        if op in (b"S",b"s",b"f",b"n",b"B*") and points:
            if op in (b"S",b"s"):
                xx,yy=zip(*points)
                box=((min(xx)+max(xx))/2,(min(yy)+max(yy))/2,
                     max(xx)-min(xx),max(yy)-min(yy))
                yield number,colour,len(points),*box
            points=[]


def verify_pdf(path, stored):
    from pypdf import PdfReader
    assert hashlib.sha256(path.read_bytes()).hexdigest() == DIGEST
    p = PdfReader(path).pages[5]
    # Panel d. Markers before the model curves. Use circles, bars,
    # horizontal strokes of '+' and the first stroke in each 'x'.
    groups = [[], [], [], []]
    ticks = {}
    for i, col, n, x, y, w, h in extract(p):
        if i in (16120,16128,16136):
            ticks[i] = round(y,3)
        if 240 < i < 3600 and 378 < x < 555 and 587 < y < 620:
            red = round(col[0],3)
            if red == .133 and n == 5:
                groups[0].append((x,y))
            if red == .961 and n == 2:
                groups[1].append((x,y))
            if red == .184 and n == 2 and w > h:
                groups[2].append((x,y))
            if red == .835 and n == 2:
                groups[3].append((x,y))
    assert ticks == {16120:586.273,16128:621.233,16136:656.192}
    assert len(groups[3]) == 132
    groups[3] = groups[3][::2]
    assert all(len(g) == 66 for g in groups)
    for observed, row in zip(stored,zip(*groups)):
        assert max(x for x,y in row)-min(x for x,y in row)<.003
        regenerated = [row[0][0],*[y for x,y in row]]
        assert [f"{x:.4f}" for x in regenerated] == observed


def readings(source_pdf):
    with Path(__file__).with_name("figure4d.csv").open(encoding="ascii") as src:
        rows = list(csv.reader(src))
    assert rows.pop(0) == TITLE.split(",") and len(rows)==66
    if source_pdf:
        verify_pdf(source_pdf,rows)
    last = F(0)
    table = []
    largest = 0
    for row in rows:
        x,*height = map(F,row)
        assert x > last and len(height)==4
        last = x
        prob = [(y-F("586.273"))/F("69.919") for y in height]
        assert min(prob)>0
        largest = max(largest,abs(sum(prob)-1))
        table.append(tuple(t/sum(prob) for t in prob))
    assert largest < F("0.00004")
    print(f"66 plotted distributions. Largest pre-normalization error {float(largest):.8f}")
    return table


def tv(a,b):
    return sum(abs(u-v) for u,v in zip(a,b))/2


def mean(rows):
    return [sum(column)/len(rows) for column in zip(*rows)]


def parity(a):
    return a[0]+a[3]


def scores(a,b):
    # Equiprobable settings. A lower bound uses a fixed parity rule.
    x = abs((a[0]+a[1])-(b[0]+b[1]))
    y = abs((a[0]+a[2])-(b[0]+b[2]))
    return [(1+u)/2 for u in (x,y,parity(a)-parity(b),tv(a,b))]


def robust_gap(a,b,budget):
    q1,q2,par,both = scores(a,b)
    assert both == par
    diff = par-max(q1,q2)
    # For a single register the available deterministic rules are constants
    # and either polarity of one binary output.
    options = [(0,0,0,0),(1,1,1,1),(1,1,0,0),(1,0,1,0)]
    options += [tuple(1-x for x in f) for f in options[2:]]
    even = [1,0,0,1]
    def gap_for(rule):
        return sum((v-w)*(u-t) for v,w,u,t in zip(a,b,even,rule))/2
    best = min(options,key=gap_for)
    assert gap_for(best) == diff
    h = [x-y for x,y in zip(even,best)]
    i,j = h.index(1),h.index(-1)
    def shifted(amount):
        p,q = list(a),list(b)
        p[i] -= amount
        p[j] += amount
        q[i] += amount
        q[j] -= amount
        assert min(p+q)>=0 and tv(p,a)==tv(q,b)==amount
        r,s,t,_ = scores(p,q)
        return t-max(r,s)
    # Explicit feasible laws at the lower bound and at the break-even point.
    assert shifted(budget)==diff-2*budget>0 and shifted(diff/2)==0
    print("single Q1, single Q2, parity, optimal pair:",
          *(f"{float(z):.8f}" for z in (q1,q2,par,both)))
    print(f"parity gap {float(diff):.8f}, sharp TV threshold {float(diff/2):.8f}, "
          f"worst gap at TV {float(budget):g}: {float(diff-2*budget):.8f}")
    # Missing-trial model. Contaminate a fraction f of each class by
    # point masses in the adverse direction, preserving each class size.
    rho = diff/(1+diff)
    p,q = [[(1-rho)*x for x in r] for r in (a,b)]
    p[j] += rho
    q[i] += rho
    left,right,fixed,_ = scores(p,q)
    assert max(left,right)==fixed
    print(f"sharp separate replacement-mixture threshold {float(rho):.8f}")


def root_down(x):
    # Lower round square roots rigorously on the 10^-10 grid.
    return F(isqrt(x.numerator*10**20//x.denominator),10**10)


def direct_qubit_check(t,c,s):
    # Independent floating-point check of the two explicit isometries.
    t,c,s = [list(map(float,col)) for col in (t,c,s)]
    lengths = [sqrt(x*x-y*y-z*z) for x,y,z in zip(t,c,s)]
    angles = []
    for i,axis in [(0,0.),(2,pi)]:
        u,v = lengths[i:i+2]
        angles += [axis+acos((.09+u*u-v*v)/(.6*u)),
                   axis-acos((.09+v*v-u*u)/(.6*v))]
    for directions,expected in [([0.]*4,sum(lengths)),(angles,0.)]:
        diff = [[0j,0j],[0j,0j]]
        for x,y,z,l,theta in zip(t,c,s,lengths,directions):
            p,q = sqrt((x+l)/2),sqrt((x-l)/2)
            phase = complex(y,-z)/abs(complex(y,-z))
            r,h = cos(theta/2),sin(theta/2)
            a = [r*p-h*q,h*p+r*q]
            b = [phase*(r*q-h*p),phase*(h*q+r*p)]
            assert abs(sum(i*j for i,j in zip(a,b))-complex(y,-z))<1e-12
            for i in range(2):
                for j in range(2):
                    diff[i][j] += a[i]*a[j]-b[i]*b[j].conjugate()
        assert abs(diff[0][0]+diff[1][1])<1e-12
        assert abs(sqrt(sum(abs(x)**2 for x in diff[0]))-expected)<1e-12


def phase_only(data,budget):
    first,second = max(data,key=parity),min(data,key=parity)
    observed = parity(first)-parity(second)
    span = observed-2*budget
    assert span > 0
    upper = (1+root_down(1-span**2)+F(1,10**10))/2
    print(f"widest parity span, rows {data.index(first)+1} and {data.index(second)+1}: "
          f"{float(observed):.8f}. Hidden path success ceiling {float(upper):.9f} (rounded)")
    # Feasible instrument for all 66 settings. Coefficients from a rounded
    # one-period harmonic fit to the plotted order, no phase calibration.
    def coeff(*ints):
        return [F(n,10**7) for n in ints]
    t = coeff(2918306,2861250,2126332,2094112)
    c = coeff(562667,-576502,-594836,608671)
    s = coeff(95173,-72624,-44255,21706)
    assert sum(t)==1 and sum(c)==sum(s)==0
    h = F(4837,100000)
    cosine,sine = (1-h*h)/(1+h*h),2*h/(1+h*h)
    x,z = F(1),F(0)
    peak = F(0)
    for row in data:
        assert x*x+z*z == 1
        pred = [t[i]+c[i]*x+s[i]*z for i in range(4)]
        assert min(pred)>0 and sum(pred)==1
        peak=max(peak,tv(row,pred))
        x,z = x*cosine-z*sine, z*cosine+x*sine
    sq = [a*a-b*b-l*l for a,b,l in zip(t,c,s)]
    assert min(sq)>0 and peak < budget
    # For the same one-qubit E on both constructions, a branch difference
    # in each outcome sector is a traceless 2x2 matrix with eigenvalues
    # +/-sqrt(sq[i]). Align the four Bloch vectors for maximum bias.
    # For zero bias, form two opposite resultant vectors of length 0.3.
    lengths = [root_down(value) for value in sq]
    rounding = F(1,10**10)
    for u,v in (lengths[:2],lengths[2:]):
        assert abs(u-v)+rounding < F(3,10) < u+v
    print("one-qubit E: both pairs admit opposite resultants of length 0.3")
    direct_qubit_check(t,c,s)
    achieved = (1+sum(lengths))/2
    assert F(".985") < achieved < upper < F(".988")
    print(f"feasible model max TV {float(peak):.8f}. Hidden path success "
          f"{float(achieved):.9f} (rounded), or 0.5 with same visible law")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-pdf", type=Path)
    rows = readings(parser.parse_args().verify_pdf)
    budget = F(12,1000)  # chosen sensitivity test, NOT a confidence level
    for edges in (16,4):
        outer = mean(rows[:edges]+rows[-edges:])
        middle = mean(rows[edges:-edges] if edges==16 else rows[29:37])
        print("\nAll rows" if edges==16 else "\nNarrower sets, rows 1-4 and 63-66 vs 30-37")
        for name,law in [("outer",outer),("middle",middle)]:
            print(name,*(f"{float(q):.7f}" for q in law))
        robust_gap(outer,middle,budget)
    print("\nConditional phase-only test using all rows")
    phase_only(rows,budget)
    radius = float(budget-F(1,1000))
    for laws,pooled in [(2,32),(66,1)]:
        shots = ceil(log(14*laws/0.05)/(2*pooled*radius**2))
        print(f"Prospective only: {laws} laws, conservative 95% design {shots} shots per row")
    print("PASS")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()

