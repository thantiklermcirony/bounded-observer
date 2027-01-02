"""Match the independent forward and adjoint response calculations."""
from adjoint import Q,CASES,here
import re
z=(here/'waves.txt').read_text(encoding='utf8').splitlines()
t=(here/'adjoint.txt').read_text(encoding='utf8').splitlines()
p=here.parent/'Draft-R596'
if not p.is_dir():p=here.parents[1]/'outputs'/'Draft-R596'
r=(p/'proper.txt').read_text(encoding='utf8').splitlines()
def intervals(row,scale):
    return [(Q(int(a),scale),Q(int(b),scale)) for a,b in re.findall(r'\[(-?\d+),(-?\d+)\]',row)]
for case in CASES:
    s=str(case)+' '
    k0,=[Q(u.split()[-1]) for u in z if u.startswith('Zero-mode fixed-shear cross-check '+s)]
    rb,=[u for u in r if u.startswith('Response '+s)]
    a,b=intervals(rb,10**16)[0]
    assert a-Q('6e-14')<=k0<=b+Q('6e-14')
    row,=[u for u in z if u.startswith(s+'2 ')]
    vals=[Q(i) for i in row.split()[2:6]]
    vals[0]*=-160000000
    at,=[u for u in t if u.startswith(s+'0 ')]
    sign=intervals(at,10**12)
    assert len(sign)==6
    for (a,b),v,e in zip(sign,vals,[Q('.0001'),Q('.00006'),Q('6e-11'),Q('6e-11')]):
        assert a-e<=v<=b+e
    assert sign[0][1]-sign[0][0]<Q('.02')
    assert sign[1][1]-sign[1][0]<Q('.005')
    assert all(b-a<Q('1e-8') for a,b in sign[2:])
    print('bias',case,'R596 zero mode and four spatial quantities agree to display tolerances')
print('6 homogeneous and 24 finite-wavenumber comparisons passed')
