"""Measured scikit-rf stripline S21. Default replays derived records offline.
With --fetch, verify upstream bytes and recompute complete prescribed windows.
With --file PATH, use a previously downloaded unmodified Touchstone file.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
from statistics import median
from urllib.request import urlopen

if not __debug__:
    raise RuntimeError('Assertions must be enabled')
REF = '22d6dc7bda37d14e6f5157686d64b4610b462776'
URL = ('https://raw.githubusercontent.com/scikit-rf/scikit-rf/'+REF
       +'/doc/source/examples/qfactor/data/resonator_36mm.s2p')
DIGEST = '9fd37c4871cc79aa5aac9934a0c77eac739225c1e2825a393fd7603804ffd1d7'
BANDS = ((2000, 1960, F('72.475')), (4000, 3927, F('74.018')))
SCALE = 10**12
# Derived records at all equal strides in the two narrow windows.
# MHz start, MHz stride, floors at 1e-12 of real J, imaginary J, minimum
# infinity norm of the four complex chords. No measured samples embedded.
SAVED = [
    (1940, 10, 994362601437, 3081824826, 3646428306),
    (1950, 10, 1007371092270, -5275289498, 3588994866),
    (3880, 10, 1006956588201, 27379366790, 2967979902),
    (3890, 10, 999235396007, -16228360378, 3654733469),
    (3900, 10, 994089341472, 5368890554, 5149654747),
    (3910, 10, 1010382873610, -3074303596, 8726694377),
    (3920, 10, 992265953224, -673153130, 7107123430),
    (3930, 10, 1005078690916, 4783809881, 3757082353),
    (3940, 10, 1000594522712, -6466399230, 3271519644),
    (3950, 10, 993003101140, 5758670227, 2516484899),
    (3880, 20, 998908462371, -4124807785, 6622713372),
    (3890, 20, 1002387545333, -4921010826, 7590284388),
    (3900, 20, 1003445706254, -505667329, 10864205784),
    (3910, 20, 1001453818624, 1359198018, 6987367161),
    (3920, 20, 1001167462795, -4004710, 5788004543),
    (3880, 30, 1003796632129, -2208224623, 10350941709),
    (3890, 30, 1004861025081, -2706805499, 9503852061),
]


def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def ratio(rows, start, step):
    w,x,y,z = [rows[start+j*step] for j in range(4)]
    def diff(a,b):
        return (a[0]-b[0], a[1]-b[1])
    chords = (diff(x,w), diff(z,y), diff(z,w), diff(y,x))
    m = min(max(abs(r),abs(i)) for r,i in chords)
    assert m>0
    a,b = mul(*chords[:2]),mul(*chords[2:])
    den = b[0]**2+b[1]**2
    r,i = mul(a,(b[0],-b[1]))
    return (start,step,3*r*SCALE//den,3*i*SCALE//den,m*SCALE//1)


def sweep(raw):
    if sha256(raw).hexdigest()!=DIGEST:
        raise ValueError('Unexpected data digest')
    lines = [s.strip() for s in raw.decode('ascii').splitlines()]
    assert '# Hz S RI R 50.0' in lines
    rows = {}
    for s in lines:
        if not s or s[0] in '#!':
            continue
        nums = s.split()
        assert len(nums)==9
        # File-order S21 is the physical S43 of the original four-port VNA.
        rows[F(nums[0])/10**6] = (F(nums[3]), F(nums[4]))
    assert list(rows)==list(range(1000,5001,10))
    narrow,wide = [],[]
    for center,peak,q in BANDS:
        for dst,ref,radius in [(wide,center,250),(narrow,peak,F(peak)/q)]:
            fs = [int(f) for f in rows if abs(f-ref)<=radius]
            for stride in range(10, (fs[-1]-fs[0])//3+1, 10):
                for start in fs:
                    if start+3*stride<=fs[-1]:
                        dst.append(ratio(rows,start,stride))
    return narrow,wide


def excludes_real(row, eps):
    # Lower bound for |Im J| / |J| from interval endpoints. Four perturbed
    # chords change A conjugate(B) by at most the relative product bound.
    _,_,r,i,m = row
    ratio_lo = F(max(0,abs(i)-1), abs(r)+abs(i)+2)
    return m>0 and ratio_lo > (1+2*eps*SCALE/m)**4-1


def summarize(block, label):
    err = (F('1e-16'), F('1e-8'), F('1e-6'), F('1e-5'), F('1e-4'))
    for center,peak,q in BANDS:
        test = [r for r in block if abs(r[0]-center)<=250]
        assert test
        j = [complex(r[2]/SCALE,r[3]/SCALE) for r in test]
        counts = [sum(excludes_real(r,e) for r in test) for e in err]
        print('%s %d MHz: %d quartets, median |J-1| %.7f, median |Im J| %.7f, counts %s'
              %(label,center,len(test),median(abs(k-1) for k in j),
                median(abs(k.imag) for k in j),counts))
        assert counts[0]==len(test)

if __name__ == '__main__':
    args = ArgumentParser()
    mode = args.add_mutually_exclusive_group()
    mode.add_argument('--file',type=Path)
    mode.add_argument('--fetch',action='store_true')
    opts = args.parse_args()
    assert len(SAVED)==17
    print('Exclusion counts for complex absolute errors 1e-16, 1e-8, 1e-6, 1e-5, 1e-4.')
    summarize(SAVED,'Narrow')
    if opts.file or opts.fetch:
        if opts.file:
            raw = opts.file.read_bytes()
        else:
            with urlopen(URL,timeout=30) as stream:
                raw = stream.read()
        narrow,wide = sweep(raw)
        assert narrow==SAVED and len(wide)==816
        print('Raw digest and all 17 narrow summaries match.')
        summarize(wide,'Wide')
