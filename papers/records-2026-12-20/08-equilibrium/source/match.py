"""Independent record reconstructions compared to the previous synthetic clocks.
Inputs are CSV tables and protocol constants. No spatial metric is imported.
"""
import numpy as np
import csv

def read(f):
    with open(f+'.csv') as fd:
        return list(csv.DictReader(fd))

def gram(q):
    # First six directions e1,e2,e3,e1+e2,e1+e3,e2+e3.
    a,b,c,d,e,f=np.moveaxis(q[...,:6],-1,0)
    u=(d-a-b)/2
    v=(e-a-c)/2
    w=(f-b-c)/2
    return np.stack([a,u,v,u,b,w,v,w,c],-1).reshape(q.shape[:-1]+(3,3))

def clock(row):
    t,x=[float(row[z]) for z in ('stay','step')]
    def side(sign):
        a,b=[float(row[z+'_'+sign]) for z in ('out','back')]
        return (t*t-(a+b)**2)*(t*t-(a-b)**2)/(4*t*t*x*x)
    return (side('plus')+side('minus'))/2

def reconstruct(p):
    b=2*np.sin(np.arcsin(p[...,0]-p[...,1])/3)
    a=.40**2
    d=.24**2
    with np.errstate(invalid='ignore',divide='ignore'):
        y=a/b[...,0]**2
        z=d/b[...,1]**2
        slope=(y-z)/(a-d)
        return gram((1-slope)/(y-a*slope))

def rel(g,h):
    return np.linalg.norm(g-h,axis=(-2,-1))/np.linalg.norm(h)

def run():
    clock_data=read('clock-data')
    bit_data=read('hemisphere')
    endpoints=read('lapse')
    rng=np.random.default_rng(9347)
    summary=[]
    for site in range(2):
        refs=[r for r in clock_data if int(r['target'])==site and float(r['step'])==1/1024]
        qc=np.array([clock(r) for r in refs])
        assert len(qc)==10
        g_clock=gram(qc)
        u=np.array([[float(r[s]) for s in ['ux','uy','uz']] for r in refs])
        for case in ['clear','medium']:
            mask=lambda r: int(r['site'])==site and r['world']==case
            bits=list(filter(mask,bit_data))
            assert len(bits)==len(qc)
            p=np.array([[[float(r['finite_'+h+'_'+s]) for s in ['plus','minus']]
                         for h in ['0.4','0.24']] for r in bits[:6]])
            g_bit=reconstruct(p)
            record=next(row for row in endpoints if mask(row) and float(row['tau'])==.5)
            g_endpoint=np.array([[float(record['g_'+str(min(i,j))+str(max(i,j))])
                                 for j in range(1,4)] for i in range(1,4)])
            pair=rel(g_bit,g_endpoint)
            discrepancy=rel(g_bit,g_clock)
            held=max(abs(np.einsum("ij,jk,ik->i",u[6:],g_bit,u[6:])-qc[6:]))
            assert pair<2.e-10
            # Direct held-out readings retain the finite trip-size bias
            # even when the inferred limiting metric is exact.
            if case=='clear': assert discrepancy<5.e-8 and held<2.e-7
            else: assert .26<discrepancy<.261 and held>.3
            print('site',site,case,'two records %.5g clock %.7g withheld %.5g'%(pair,discrepancy,held))
            for n in [10000,100000,1000000]:
                draws=rng.binomial(n,p,size=(1000,)+p.shape)/n
                fits=reconstruct(draws)
                valid=fits[np.all(np.isfinite(fits),axis=(1,2))]
                valid=valid[np.linalg.eigvalsh(valid)[:,0]>0]
                errors=rel(valid,g_bit)
                mid,high=np.quantile(errors,[.5,.95])
                fail=1000-len(valid)
                assert len(valid)>0 and (n<1000000 or mid<.15)
                print(n,'invalid',fail,'median %.6f p95 %.6f'%(mid,high))
                summary.append([site,case,pair,discrepancy,held,n,fail,mid,high])
    with open('match.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['site','world','bit_endpoint','bit_clock','heldout_max','n','invalid','median_valid','p95_valid'])
        w.writerows(summary)
    print('PASS  Earlier clock readings, one fixed sign bit, endpoint records and synthetic repetitions.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
