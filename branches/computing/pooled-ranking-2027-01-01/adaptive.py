"""Adaptive pooled ROC AUC intervals for unweighted finite native float32 scores.

The reducer must sum an int64 NumPy array elementwise on all workers.
Assume prevalidated inputs, equal configuration and global size <= 2**63 - 1.
Run standalone to compare with independent pair counting.
"""
from fractions import Fraction as F
import numpy as np


def ordered(x):
    x = np.asarray(x)
    if x.ndim != 1 or x.dtype != np.float32 or not np.isfinite(x).all():
        raise ValueError("Expected a finite native float32 vector")
    bits = x.view(np.uint32)
    mag = (bits & 0x7fffffff).astype(np.int64)
    return 0x7f7fffff + np.where(bits >> 31, -mag, mag)


def bounds(labels, scores, reduce=lambda a: a, *, chunk=4, max_words=131072):
    """Yield (lower, upper, bits examined, cumulative int64 words per rank).

    Fully consume, or stop on the same global condition at every worker.
    If the next array exceeds max_words the iterator ends at the last interval.
    """
    y = np.asarray(labels)
    keys = ordered(scores)
    if y.shape != keys.shape or y.dtype.kind not in 'biu' or not np.all((y==0)|(y==1)):
        raise ValueError("Expected matching integer or boolean binary labels")
    if type(chunk) is not int or not 1 <= chunk <= 8 or 32 % chunk:
        raise ValueError("Use 1, 2, 4 or 8 bits")
    radix = 1 << chunk
    if max_words < 2*radix:
        raise ValueError("Budget cannot hold the first split")
    y = y.astype(np.int64)
    parent = np.zeros(len(y), dtype=np.int64)
    groups, fixed, words, denom = 1, 0, 0, None
    for bits in range(chunk,33,chunk):
        size = 2*groups*radix
        if size > max_words:
            return
        sub = (keys >> (32-bits)) & (radix-1)
        code = 2*(radix*parent+sub)+y
        local = np.bincount(code, minlength=size).astype(np.int64)
        counts = np.asarray(reduce(local))
        if counts.dtype != np.int64 or counts.shape != (size,) or np.any(counts < 0):
            raise ArithmeticError("Bad int64 sum")
        words += size
        table = counts.reshape(groups,radix,2)
        if denom is None:
            N,P = (sum(map(int,counts[c::2])) for c in (0,1))
            if not P or not N or P+N > 2**63-1:
                raise ValueError("Need both global classes and bounded total")
            denom = 2*P*N
        # Cross-child pairs become final here. The remaining pairs lie in
        # mixed children. Sum all products as Python integers.
        mixed = np.zeros(groups*radix,dtype=bool)
        undecided = 0
        for idx,group in enumerate(table.tolist()):
            below = 0
            for digit,(n,p) in enumerate(group):
                fixed += 2*p*below
                below += n
                if bits == 32:
                    fixed += p*n
                elif p and n:
                    mixed[idx*radix+digit] = True
                    undecided += 2*p*n
        yield F(fixed,denom), F(fixed+undecided,denom), bits, words
        if not undecided:
            return
        groups = int(mixed.sum())
        child = code >> 1
        keep = mixed[child]
        parent = (np.cumsum(mixed, dtype=np.int64)-1)[child[keep]]
        y, keys = y[keep], keys[keep]


def compare(labels, a, b, reduce=lambda a: a, **kwargs):
    """Certify global ordering. Stop when separated or return 'undecided'."""
    streams = [iter(bounds(labels, s, reduce, **kwargs)) for s in (a,b)]
    last = [None,None]
    while True:
        changed = False
        for i in (0,1):
            step = next(streams[i],None)
            if step is not None:
                changed = True
                last[i] = step
        (lo,hi,*_), (l,h,*_) = last
        if lo > h: return 'A', last
        if l > hi: return 'B', last
        if lo == hi == l == h: return 'tie', last
        if not changed: return 'undecided', last


def oracle(y,x):
    p,n = x[y==1],x[y==0]
    return F(sum(2*int(i>j)+int(i==j) for i in p for j in n), 2*len(p)*len(n))


def test():
    if not __debug__: raise RuntimeError("Enable assertions")
    rng=np.random.default_rng(558)
    tiny=np.nextafter(np.float32(0), np.float32(1))
    edge=np.array([-np.finfo('f4').max,-1,-tiny,-0.,0.,tiny,1,np.finfo('f4').max],'f4')
    assert all((int(i>j)-int(i<j))==(int(u>v)-int(u<v))
               for i,u in zip(edge,ordered(edge)) for j,v in zip(edge,ordered(edge)))
    for trial in range(400):
        n=2+trial%64
        y=rng.integers(0,2,n)
        y[:2]=[1,0]
        models = [rng.choice(edge,n),rng.normal(size=n).astype('f4')]
        if trial%5==0: models[1]=models[0].copy()
        truth=[oracle(y,x) for x in models]
        for x,r in zip(models,truth):
            low,high=F(0),F(1)
            for a,b,_,_ in bounds(y,x,chunk=(1,2,4,8)[trial%4]):
                assert low<=a<=r<=b<=high
                low,high=a,b
            assert low==high==r
        answer,_=compare(y,*models)
        assert answer==('A' if truth[0]>truth[1] else 'B' if truth[0]<truth[1] else 'tie')
    print('400 comparisons, 800 nested intervals to exact pairwise scores, four radix choices')
    y = np.array([1,0,1,0])
    x = np.array([1,1,2,2],dtype='f4')
    assert compare(y,x,x,max_words=32)[0]=='undecided'
    z=np.array([1,1+2**-16],dtype='f4')
    assert compare(y[:2],z,z[::-1])[0]=='B'
    assert np.unique(z.astype('f2')).size==1
    print('Budget refusal, signed zero, subnormals, ties and a float16 collision passed')


if __name__=='__main__':
    test()
