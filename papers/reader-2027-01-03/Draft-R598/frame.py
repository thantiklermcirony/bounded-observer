"""Finite spatial lower bounds, alias constraints and receiver ceilings. Integer/rational."""
from broad import I,Q,U,here,cuts,CASES,piLo,piHi
from spectrum import witness,NODES,HIGH
step=HIGH/3200000
def load():
    lines=(here/'broad.txt').read_text(encoding='utf-8').splitlines()[2:-2]
    rows=[(Q(t[0]),*map(int,t[1:])) for t in (l.split() for l in lines)]
    assert [row[:3] for row in rows]==[(b,l,h) for b in CASES for l,h in zip(cuts,cuts[1:])]
    return rows
def grid(rows):
    for _,l,r,low,high,c,_,up,phase in rows:
        arg=Q(max(l-18,18-r,0),14)
        assert 0<low<=high and c>81000000*(1-arg**2)
        assert up<3200000000 and phase<77000000
        if l==24:assert c>105000000
        if 6<=l<12:
            assert low>={6:750000,8:960000,10:1130000}[l]
            assert up<180000000 and phase<15000000
    z=2*piLo*14/1000
    eta=z*z/2-z**4/24
    assert eta>Q('0.003866')
    for g,d in [(36,15000),(37,290000),(40,930000),(45,1560000),(50,1870000),(60,2070000)]:
        f=[h*(g-h) for h in range(g+1)]
        S=sum(f); V=sum(y*y for y in f); T=sum(y*z for y,z in zip(f,f[1:]))
        assert Q(V-T,V)==Q(5,g*g+1)
        val=2*81000000*(V-Q(V-T)/eta)/S**2
        assert val>d,(g,float(val),d)
        print('Minimum spacing, S V T, proved floor, rounded-down value',g,S,V,T,d,int(val))
def alias(nodes,p):
    assert all(n*10000==HIGH*j for n,j in zip(nodes,NODES))
    assert set([1220,1229,6626,6622])<=set(NODES)
    assert step==Q('0.00000548876875')
    assert 1<Q(32-4,25)<2 and 32<2*25
    factor=1+4*(2*piHi*32/1000)**2
    assert factor<Q('1.162')
    lam=step**2*factor**2
    for count,pitch in [(1,4),(4,40)]:
        h=lam*3200000000*count/pitch
        b=lam*77000000*count/pitch
        print('Stride, H norm upper, B norm upper',pitch,'%.10f %.10f'%(h,b))
        assert h<Q('0.033') and b<Q('0.0008')
    assert lam*3200000000*Q(56004,1000000)<Q('.0075')
    v=sum(w*(n/320)**2 for w,n in zip(p,nodes))
    t=2*105000000
    u=t*(2*max(nodes)/320)**2
    assert u<2540000 and t*2*v>252000 and u/2>1260000
    print('Nominal and extreme cost numerators, maximum exponent numerator',int(2*t*v),int(u/2),int(u)+1)
    for n in (10**6,10**7,10**9,10**11):
        print('N, coherence failure lower ppm, sparse nominal and extremes',n,10**6*252000//(n+2540000),10**6*1260000//(n+2540000))
def root(v):return Q(I(v).sqrt().b,U)
def atten(d,gauss):
    if gauss:
        a=(1+I(d)*Q(1,65536)).inv()
        for _ in range(16):a=a*a
        return Q(a.b,U)
    return Q(I(1+2*d).sqrt().inv().b,U)
def ceiling(x,p,d,gauss):
    probs=[p[0]]+[v/2 for v in p[1:]]*2
    xx=[u/320 for u in x]+[-u/320 for u in x[1:]]
    upper=[root(v) for v in probs]
    assert sum(probs)==1 and len(xx)==31
    val=Q(1)
    for i,a in enumerate(xx):
        for j,b in enumerate(xx[:i]):
            val+=2*upper[i]*upper[j]*atten(d*(a-b)**2,gauss)
    return (val*10**6/6).__ceil__()
def main():
    rows=load()
    grid(rows)
    x,p=witness()
    alias(x,p)
    print('D, upper mean success per million for Gaussian and inverse-square-root envelope')
    for d in (15000,16500,33000,44000,140000,172000,215000,430000,538000,930000,1710000,1870000,2070000,2240000,1870000*5,2070000*9,1870000*25):
        a,b=(ceiling(x,p,d,v) for v in (True,False))
        print(d,a,b)
        assert 166666<a<=b
if __name__=='__main__':main()
