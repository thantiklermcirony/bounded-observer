"""Curvature slopes, rational interval tests, six radial DESI DR2 entries."""
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
from pathlib import Path
import hashlib
import sys

# DESI DR2 Results II and CobayaSampler/bao_data, see SixRates.md.
# Rows in order of increasing a. Index excludes the comment, starting at 0.
rows = [
    (11, '2.33', '8.631545674846294', '0.0102136194'),
    (10, '1.484', '12.81699964', '0.268336193'),
    (8, '1.321', '14.17602155', '0.0504233092'),
    (6, '0.934', '17.64149464', '0.0404183878'),
    (4, '0.706', '19.45534918', '0.111469198'),
    (2, '0.510', '21.86294686', '0.18392804')]
if len(sys.argv) > 1:
    def load(what, digest):
        name = 'desi_gaussian_bao_ALL_GCcomb_'+what+'.txt'
        src = (Path(sys.argv[1])/name).read_bytes()
        assert hashlib.sha256(src).hexdigest() == digest
        return [l.split() for l in src.decode().splitlines() if l.strip() and not l.startswith('#')]
    m = load('mean','9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585')
    c = load('cov','252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509')
    assert len(m) == len(c) == 13 and all(len(r)==13 for r in c)
    assert set(i for i,*_ in rows)=={i for i,r in enumerate(m) if r[2]=='DH_over_rs'}
    for i,z,d,v in rows:
        assert (Q(m[i][0]),Q(m[i][1]),Q(c[i][i])) == (Q(z),Q(d),Q(v))
        assert all(Q(c[i][j])==0 for j,*_ in rows if i!=j)

a = [1/(1+Q(z)) for _,z,_,_ in rows]
x = [t**4 for t in a]
d = [Q(d) for _,_,d,_ in rows]
var = [Q(v) for *_,v in rows]
scale = 10**15
def sig(v,ceil):
    l = isqrt(int(v*scale**2))
    assert Q(l,scale)**2 <= v < Q(l+1,scale)**2
    return Q(l+int(ceil),scale)
def X(K):
    return [u/r**2+K*t*t for t,u,r in zip(a,x,d)]
def slopes(v):
    return [12*(q-p)/(b-a) for p,q,a,b in zip(v,v[1:],x,x[1:])]
def chord(v,i,j,k):
    return ((x[k]-x[j])*v[i]+(x[j]-x[i])*v[k])/(x[k]-x[i])
def worst(K,r,sign,ceil):
    # Concavity of sign*X. Test all chords of the lower endpoints.
    low,high=[],[]
    for i in range(len(x)):
        e=r*sig(var[i],ceil)
        assert e<d[i]
        values = [sign*(x[i]/t**2+K*a[i]**2) for t in (d[i]-e,d[i]+e)]
        low.append(min(values))
        high.append(max(values))
    return max((chord(low,i,j,k)-high[j],(i,j,k))
               for i,j,k in combinations(range(len(x)),3))
def certificate(K,sign,lower):
    lo=Q(lower,10**6)
    hi=lo+Q(1,10**6)
    gap, triple=worst(K,lo,sign,True)
    assert gap>0 and worst(K,hi,sign,False)[0]<0
    print('%+.5f %s %.6f %.6f %s' %
          (float(K),'fall' if sign==1 else 'rise',float(lo),float(hi),
           '/'.join(rows[i][1] for i in triple)))
rates = slopes(X(0))
print('12 chord slopes, K r_d^2 = 0:', ' '.join('%.8f'%float(z) for z in rates))
assert rates[1]<rates[2]<rates[3] and rates[3]>rates[4]
print('K r_d^2, curvature trend with a, lower, upper, limiting redshifts')
for k,fall,rise in [(-1,316399,2025110),(0,307300,2071495),(1,298203,2117877)]:
    certificate(Q(k,10**5),1,fall)
    certificate(Q(k,10**5),-1,rise)
print('All 20 chord tests in each orientation used outward or inward error bounds.')
print('An interval compatibility check only. No inference of a detected pause.')
