"""Instrument sensitivity to bounded absolute errors in nominal probe records.
Area full scale 16, elapsed proper time full scale 1, external integrated
pressure work uncertain by 0.5%. All in model units. Conservative box
propagation with double arithmetic, no outward-rounding certification.
"""
import math,csv


def bound(r,bits):
    def read(k,scale):
        z=float(r[k])
        eps=scale/2**(bits+1)
        assert eps < z < scale-eps
        return z-eps,z+eps
    def radius(k):
        return tuple(math.sqrt(z/(4*math.pi)) for z in read(k,16))
    def ray(name):
        l,r1=radius('later_area_'+name)
        a,b=radius('earlier_area_'+name)
        ts=read('span_'+name,1)
        vals=[2*x/u for x in (l-b,r1-a) for u in ts]
        return min(vals),max(vals)
    ms=[rad*(1+dp*dm)/2 for rad in radius('own_area') for dp in ray('plus') for dm in ray('minus')]
    return min(ms),max(ms)


def interval(group,bits):
    masses={(r['event'],int(r['span'])):bound(r,bits) for r in group}
    assert len(masses)==4
    w=float(group[0]['work'])
    assert w>0
    residuals=[(4*(a-b)-(c-d))/(3*w*e)-1 for a in masses['late',1] for b in masses['early',1]
               for c in masses['late',2] for d in masses['early',2] for e in (.995,1.005)]
    return min(residuals),max(residuals)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    with open('probes.csv') as f:
        source=[r for r in csv.DictReader(f) if r['J']=='256' and r['label']=='0.75']
    assert len(source)==8
    areas=[float(r['own_area']) for r in source if r['event']=='late' and r['span']=='1']
    delta=abs(areas[0]-areas[1])
    first=next(k for k in range(1,49) if 16/2**k<delta)
    print("Single late area, matched initial states and labels. Separation, first disjoint depth",delta,first)
    assert first==10
    out=[]
    for bits in range(20,49):
        a,b=[interval([r for r in source if float(r['eta'])==x],bits) for x in (0,300)]
        assert a[0]<0<a[1]
        separate=b[1]<a[0]
        out.append(dict(bits=bits,base_low=a[0],base_high=a[1],other_low=b[0],other_high=b[1],disjoint=separate))
        print(bits,*(f"{v:.7g}" for v in a+b),separate)
    assert out[-1]['disjoint'] and not out[0]['disjoint']
    assert next(r['bits'] for r in out if r['disjoint'])==28
    with open('precision.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(out[0]))
        w.writeheader()
        w.writerows(out)
    print('PASS   Numerical sensitivity only. Integration bias and systematic errors excluded.')
