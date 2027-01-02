"""Decide which model ranks higher from sums of packed integer histograms.

CPU research reference. Earlier public adaptive.py supplies the finite float32 key.
Prevalidate inputs and configuration across all ranks before any collective.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from adaptive import ordered

LIMIT = 1 << 63


def plan(parents, radix):
    """List groups of (flat child index, radix) fitting one signed int64 sum."""
    words, group, capacity = [], [], 1
    for j, parent in enumerate(parents):
        for label, count in enumerate(parent):
            if count == 0:
                continue
            base = int(count)+1
            if not 2 <= base <= LIMIT:
                raise ValueError('count outside signed int64')
            for k in range(radix-1):
                if capacity*base > LIMIT:
                    words.append(group)
                    group, capacity = [], 1
                group.append((2*(j*radix+k)+label,base))
                capacity *= base
    if group:
        words.append(group)
    return words


def pack(counts, words):
    out = []
    for group in words:
        v = 0
        for i, base in group:
            digit = int(counts[i])
            if not 0 <= digit < base:
                raise ValueError('invalid local count')
            v = v*base + digit
        out.append(v)
    return np.asarray(out,dtype=np.int64)


def unpack(raw, words, parents, radix):
    if len(raw) != len(words):
        raise ValueError('wrong reduction size')
    out = [0]*(len(parents)*2*radix)
    for v,group in zip(raw,words):
        v = int(v)
        for i, base in reversed(group):
            v, out[i] = divmod(v,base)
        if v:
            raise ArithmeticError('word out of range')
    for j, parent in enumerate(parents):
        for label, total in enumerate(parent):
            offset = 2*radix*j+label
            last = offset+2*(radix-1)
            out[last] = int(total)-sum(out[offset:last:2])
            if out[last] < 0:
                raise ArithmeticError('inconsistent totals')
    return out


def ap_block(t, f, p, n, final):
    """Bounds in positive-count units, with t positives and f negatives above."""
    if not p:
        return F(0), F(0)
    if final:
        u = F(p*(t+p),t+p+f+n)
        return u,u
    upper = F(p*(t+p), t+p+f)
    # Each j-th positive earns at least (t+j)/(t+j+f+n).
    # For large blocks use the chord of this concave function.
    def term(j):
        return F(t+j,t+j+f+n)
    if p <= 32:
        lower = sum(term(j) for j in range(1,p+1))
    else:
        lower = F(p,2)*(term(1)+term(p))
    return lower,upper


def bounds(labels, scores, reduce=lambda a:a, *, metric='ap', chunk=4,
           packed=True, budget=None):
    """Yield (lower, upper, depth, cumulative int64 words), including initial [0,1].

    Budget counts cumulative words per model per worker, including the two class totals when packed.
    All ranks must consume the same rounds. Requires fixed rows, exact int64 SUM,
    both classes and global size < 2**63. A rank may have zero rows.
    """
    if metric not in ('auc','ap') or chunk not in (1,2,4,8):
        raise ValueError('invalid metric or split')
    y = np.asarray(labels)
    key = ordered(scores)
    if y.shape != key.shape or y.dtype.kind not in 'biu' or not ((y==0)|(y==1)).all():
        raise ValueError('matching binary integer labels required')
    y = y.astype(np.int64)
    radix = 1 << chunk
    blocks = [(0,0,0,0)]  # (higher positives, higher negatives, negatives, positives)
    row = np.zeros(len(y),np.int64)
    used, fixed, lo, hi = 0,F(0),F(0),F(1)
    yield lo,hi,0,0
    if packed:
        if budget is not None and budget < 2:
            return
        totals = np.asarray(reduce(np.array([len(y)-int(y.sum()),int(y.sum())],dtype=np.int64)))
        if totals.dtype != np.int64 or totals.shape != (2,):
            raise ArithmeticError('bad global totals')
        n,p = map(int,totals)
        if min(n,p)<1 or n+p>=LIMIT:
            raise ValueError('need both classes and bounded global count')
        blocks = [(0,0,n,p)]
        used = 2
    for depth in range(chunk,33,chunk):
        parents = [(n,p) for t,f,n,p in blocks]
        layout = plan(parents,radix) if packed else None
        size = 2*len(blocks)*radix
        cost = len(layout) if layout is not None else size
        if budget is not None and used+cost>budget:
            return
        sub = (key >> (32-depth)) & (radix-1)
        bucket = row*radix+sub
        local = np.bincount(bucket*2+y, minlength=size).astype(np.int64)
        payload = local if layout is None else pack(local,layout)
        raw = np.asarray(reduce(payload))
        if raw.dtype != np.int64 or raw.shape != (cost,) or np.any(raw<0):
            raise ArithmeticError('expected nonnegative int64 SUM')
        used += cost
        counts = raw.tolist() if layout is None else unpack(raw,layout,parents,radix)
        if depth == chunk:
            N,P = sum(counts[::2]),sum(counts[1::2])
            if not P or not N or P+N >= LIMIT:
                raise ValueError('invalid global totals')
            den = P if metric=='ap' else 2*P*N
        new, lower, upper = [],F(0),F(0)
        dest = np.full(size//2,-1,dtype=np.int64)
        for i,(t,f,_,_) in enumerate(blocks):
            for k in reversed(range(radix)):
                j = i*radix+k
                n,p = counts[2*j:2*j+2]
                if metric=='ap':
                    a,b = ap_block(t,f,p,n,depth==32)
                else:
                    # Each positive counts all negatives strictly below the child.
                    a = 2*p*(N-f-n)
                    if depth == 32:
                        a += p*n
                        b = a
                    else:
                        b = a+2*p*n
                if a == b:
                    fixed += a
                else:
                    dest[j] = len(new)
                    new.append((t,f,n,p))
                    lower += a
                    upper += b
                t,f = t+p, f+n
        lo,hi = max(lo,(fixed+lower)/den),min(hi,(fixed+upper)/den)
        if lo>hi:
            raise ArithmeticError('inconsistent intervals')
        yield lo,hi,depth,used
        if lo==hi:
            return
        blocks = new
        ix = dest[bucket]
        keep = ix>=0
        row,y,key = ix[keep],y[keep],key[keep]


def compare(y,a,b,reduce=lambda x:x,**kw):
    streams = [bounds(y,x,reduce,**kw) for x in (a,b)]
    last = [next(s) for s in streams]
    while True:
        advanced = False
        for i,s in enumerate(streams):
            z = next(s,None)
            if z is not None:
                last[i],advanced = z,True
        (l,h,*_), (m,n,*_) = last
        if l>n: return 'A',last
        if m>h: return 'B',last
        if l==h==m==n: return 'tie',last
        if not advanced: return 'undecided',last
