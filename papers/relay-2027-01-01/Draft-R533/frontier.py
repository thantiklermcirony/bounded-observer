"""Exact finite strategies for the complete 4 x 4 threshold in Seed.md."""
from fractions import Fraction as F

V = [(1,-1,0),(-1,1,1),(1,-1,1),(0,0,1)]
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

P = [[F(dot(a,b)**2,dot(a,a)*dot(b,b)) for b in V] for a in V]
assert all(dot(a,(1,1,0))==0 for a in V)

selected = ['- 010 101 010','101 010 101 010','101 110 101 -','110 110 - 000',
            '110 110 001 001','111 - 001 001','111 111 111 000']
full = ['001 110 001 001','010 010 101 010','101 010 101 010','110 110 001 001',
        '111 100 100 100','111 111 111 000']

def verify(table, weights, rate, target):
    a = [0]*4
    out = [[0]*4 for i in V]
    assert len(table)==len(weights) and min(weights)>0
    for w,s in zip(weights,table):
        code=s.split()
        assert len(code)==4 and len(set(code)-{'-'})<=2
        for i,key in enumerate(code):
            if key=='-':
                continue
            a[i]+=w
            assert len(key)==3 and set(key)<={'0','1'}
            for j,x in enumerate([*map(int,key),1-int(key[0])]):
                out[i][j]+=w*x
    assert all(F(n,sum(weights))==rate for n in a)
    for i in range(4):
        for j in range(4):
            assert F(out[i][j],a[i])==target(P[i][j]),(i,j,out[i][j],target(P[i][j]))
    print('Accepted weights',a,'of',sum(weights),'bright counts',out)

verify(selected,[2,1,2,2,1,2,1],F(9,11),lambda x:x)
verify(full,[1,1,13,13,2,6],1,lambda x:x+F(1 if x<F(1,2) else -1,18))
verify(full,[1,1,7,7,2,4],1,lambda x:F(1,2)+F(9,11)*(x-F(1,2)))
for r in [F(9,11),F(5,6),F(9,10),F(1)]:
    w=(r-F(9,11))/(1-F(9,11))
    d=w/r/18
    v=((1-w)*F(9,11)+w*F(9,11))/r
    assert d==F(11,36)-1/(4*r) and v==F(9,11)/r
    print(f'Rate {r}: min max error {d}, max visibility {v}')
