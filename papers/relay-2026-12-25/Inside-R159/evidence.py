"""R159. Six plotted mass combinations under four boundary phases.
All quoted probability interpretations are deliberately avoided. Run
    python -B evidence.py
or supply a local copy of the identified source PDF as the only argument
to verify the digitization first. Offline, Python 3.10+ standard library.
"""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, isqrt
from pathlib import Path
import hashlib
import re
import sys
import zlib

# Derived endpoints of Fig. 3 (ordinate (r0 E)^2 multiplied by 1000,
# rounded to nearest integer). Source arXiv:hep-lat/0405002v2 p. 8.
# Each row is one twist, ordered by the six series at zero twist.
BARS = (
    (2288, 2456, 2680, 2856, 3523, 3726, 3918, 4137, 4622, 4864, 5188, 5454),
    (2559, 2736, 2948, 3134, 3804, 4017, 4202, 4426, 4904, 5155, 5474, 5747),
    (3420, 3641, 3804, 4023, 4701, 4947, 5092, 5340, 5783, 6051, 6353, 6639),
    (4781, 5248, 5181, 5591, 6183, 6601, 6570, 6941, 7249, 7596, 7826, 8173),
)
DIGEST = 'fdae6a41c5bb1853df9e1c06de56d82628d3a8960be31d733fb41ed37791ba97'
M = [F(x,1000) for x in [1540,1664,1904,2007,2178,2307]]
T = list(combinations(range(6),3))
GUARD = F(1,100)

def audit(raw):
    # Parse only this specific, hash-checked vector PDF. No PDF execution.
    if hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError('Different PDF bytes. Check the source version and figure manually.')
    streams=[]
    for match in re.finditer(rb'stream\r?\n',raw):
        try:
            chunk=zlib.decompress(raw[match.end():])
        except zlib.error:
            continue
        if b'1449.51 2130.39 m' in chunk:
            streams.append(chunk.decode('latin1'))
    page,=streams
    chart=page[page.index('1449.51 2278.24 m'):]
    def y(t):
        return 2+7*(F(t)-F('2278.24'))/(F('3757.20')-F('2278.24'))
    ticks=re.findall(r'^1449.51 ([\d.]+) m\n1479.27 \1 l',chart,re.M)
    assert len(ticks)==8
    assert max(abs(y(t)-i-2) for i,t in enumerate(ticks))<F(1,1000)
    # Colour blocks identify the same series at all four settings.
    groups=re.findall(r'^([\d. ]+) RG\n(1547.29 [\d.]+ m\n.*?\nS)\n',chart,re.M|re.S)
    assert len(groups)==6
    assert len({colour for colour,_ in groups})==6
    bands=[]
    for colour,block in groups:
        pts=re.findall(r'^([\d.]+) ([\d.]+) m\n\1 ([\d.]+) l',block,re.M)
        assert len(pts)==4
        vals=[]
        for n,(x,a,b) in enumerate(pts):
            X=3*(F(x)-F('1547.29'))/(F('4480.18')-F('1547.29'))
            assert abs(X-F(75*n*n,256))<F(1,2000) and F(b)>F(a)
            vals.append((round(1000*y(a)),round(1000*y(b))))
        bands.append(vals)
    for n,points in enumerate(zip(*sorted(bands))):
        assert tuple(y for pair in points for y in pair)==BARS[n]
    print('Source audit passed. 48 endpoints from six vector series.')

def root(x):
    # Rational enclosure with width at most 10^-15.
    scale=10**15
    r=isqrt(x.numerator*scale**2//x.denominator)
    return F(r,scale),F(r+1,scale)

def energy(n,mode,m):
    if mode=='root':
        return root(m*m+F(75*n*n,256))
    # 18(1-cos(n/3)) via an alternating series on [0,1].
    x=F(n,3)
    lo=18*sum((-1)**(i+1)*x**(2*i)/factorial(2*i) for i in range(1,11))
    hi=lo+18*x**22/factorial(22)
    rate=F(133,1000)-F(31,1000)*m+mode*(m-M[0])*(M[-1]-m)
    assert rate>0
    return m+lo*rate,m+hi*rate

def intervals(row):
    return [(F(l,1000),F(h,1000)) for l,h in zip(row[::2],row[1::2])]

def fraction(bands,trip):
    (al,ah),(bl,bh),(cl,ch)=(bands[j] for j in trip)
    assert ah<bl and bh<cl
    # f=(b-a)/(c-a) decreases with a,c and increases with b.
    return (bl-ah)/(ch-ah),(bh-al)/(cl-al)

def main():
    names=['root','local up','local fixed','local down']
    modes=['root',-F(1,100),F(0),F(1,100)]
    boxes=list(map(intervals,BARS))
    all_f=[]
    print('Fig. 3, hep-lat/0405002v2. Digitized bars only. No confidence interpretation.')
    for name,mode in zip(names,modes):
        margin=F(1)
        values=[]
        for n,box in enumerate(boxes):
            bands=[energy(n,mode,m) for m in M]
            for (l,h),(a,b) in zip(box,bands):
                assert 0<a<=b
                margin=min(margin,a*a-l,h-b*b)
            values.append({trip:fraction(bands,trip) for trip in T})
        all_f.append(values)
        assert margin>GUARD
        up=sum(all(values[n+1][tr][1]<values[n][tr][0] for n in range(3)) for tr in T)
        down=sum(all(values[n+1][tr][0]>values[n][tr][1] for n in range(3)) for tr in T)
        assert (up,down)==((20,0) if mode=='root' or mode<0 else (0,20) if mode>0 else (0,0))
        if mode==0:
            for row in values:
                for (i,j,k),(l,h) in row.items():
                    assert l<=(M[j]-M[i])/(M[k]-M[i])<=h
        print('%-12s 24/24 inside. Margin >= %.5f. Ratios rising %2d, falling %2d.'%
              (name,(margin*100000//1)/100000,up,down))
    # Does a setting-dependent additive shift alone suffice?
    small=root(boxes[0][-1][0]-GUARD)[0]-root(boxes[0][0][1]+GUARD)[1]
    large=root(boxes[3][-1][1]+GUARD)[1]-root(boxes[3][0][0]-GUARD)[0]
    assert small>F(705,1000) and large<F(677,1000) and large/small<F(96,100)
    print('Expanded boxes. Outer energy gap at rest > 0.705, at n=3 < 0.677.')
    print('A common additive shift cannot fit. Affine gap multiplier at n=3 must be < 0.96.')
    # Compare all triples and three nonzero settings for the four fixed examples.
    score=[]
    for n in (1,2,3):
        for tr in T:
            bands=sorted([v[n][tr] for v in all_f])
            low=min(b[0]-a[1] for a,b in zip(bands,bands[1:]))/4
            high=min(b[1]-a[0] for a,b in zip(bands,bands[1:]))/4
            score.append((low,high,n,tr))
    top=sorted(score,reverse=True)
    l,h,n,tr=top[0]
    assert l>max(b for a,b,j,t in top[1:]) and (n,tr)==(2,(0,2,5))
    assert F('0.00099587')<l<=h<F('0.00099589')
    print('Largest four-way tolerance among 60 choices at n=2, series 1,3,6.')
    print('Inner gap / outer gap at that setting')
    for name,v in zip(names,all_f):
        print('%-12s %.9f'%(name,float(v[n][tr][0])))
    print('Per-energy tolerance threshold in outer-gap units in (0.00099587, 0.00099589).')
    print('PASS. Rational interval checks for digitized boxes and fixed models.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    if len(sys.argv)>1:audit(Path(sys.argv[1]).read_bytes())
    main()
