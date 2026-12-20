"""Independent exact rational Woburn check, from the publisher's ZIP. No dependencies."""
from fractions import Fraction as Q
import csv, io,itertools
from collections import defaultdict
from pathlib import Path
from statistics import mean
from zipfile import ZipFile
root=Path(__file__).resolve().parent
def csv_in(name):
    with (root/name).open() as f:return list(csv.DictReader(f))
def obtain():
    with ZipFile(root/'01-WH7618.zip') as z:
        rows=list(csv.DictReader(io.TextIOWrapper(z.open('01-WRN3-WH7618/crop_data.csv'),encoding='utf8')))
    m={'Lc3':('continuing',0),'Ln3':('continuing',1),'LLc_Lc3':('converted',0),'LLn_Ln3':('converted',1)}
    cells=defaultdict(dict)
    for v in rows:
        kind=v['rotation_factor_level']
        if kind not in m:continue
        group,i=m[kind]
        key=(int(v['year']),int(v['block']),group,v['previous_FYM_factor_level'].lower(),int(v['N_factor_level'][-1]))
        assert i not in cells[key]
        cells[key][i]=v
    assert len(cells)==400
    p={}
    for key,u in cells.items():
        assert set(u)=={0,1}
        for col in ['N_factor_code','N_fertilizer_amount','number_of_N_applications','cultivar']:
            assert u[0][col]==u[1][col]
        if all(u[i]['grain_yield']!='*' for i in range(2)):
            p[key]=tuple(Q(u[i]['grain_yield']) for i in range(2))
    assert len(p)==396
    return p
def run():
    p=obtain()
    train={k:v for k,v in p.items() if k[0]<=2000}
    assert len(train)==184
    results={}
    for k,(x,y) in sorted(p.items()):
        yr,bl,g,f,rank=k
        if yr<=2000:continue
        used=[data for (t,b,s,m,r),data in train.items() if b!=bl and m==f and r==rank]
        xhat,yhat=map(mean,zip(*used))
        mid=mean((x,y));gap=x-y;a=mean((xhat,yhat));b=xhat-yhat
        baseline=(abs(x-a)+abs(y-a))/2
        full=(abs(x-xhat)+abs(y-yhat))/2
        assert baseline==max(abs(mid-a),abs(gap)/2)
        assert full==max(abs(mid-a),abs(gap-b)/2)
        assert ((x-xhat)**2+(y-yhat)**2)/2==(mid-a)**2+((gap-b)/2)**2
        results[k]=dict(clover=x,grass=y,gap=gap,candidate_gap=b,candidate_mid=a,baseline_error=baseline,candidate_error=full,candidate_gaperr=abs(gap-b),baseline_gaperr=abs(gap),base_sq=((x-a)**2+(y-a)**2)/2,candidate_sq=((x-xhat)**2+(y-yhat)**2)/2,base_gap_sq=gap**2,candidate_gap_sq=(gap-b)**2,mid_sq=(mid-a)**2,mid_dominates=int(abs(mid-a)>=max(abs(gap),abs(gap-b))/2))
    assert len(results)==212
    for row in csv_in('predictions.csv'):
        k=(int(row['year']),int(row['block']),row['group'],row['fym'],int(row['level']))
        for field,v in results[k].items():
            if field in row:assert abs(float(v)-float(row[field]))<1e-11
    for group in ['continuing','converted']:
        idx=[k for k in results if k[2]==group]
        years=sorted({k[0] for k in idx})
        def average(field):return mean(mean(results[k][field] for k in idx if k[0]==year) for year in years)
        scores=next(v for v in csv_in('scores.csv') if (v['group'],v['subset'],v['rule'])==(group,'all','candidate'))
        for field,ref in [('candidate_error','mae'),('candidate_gaperr','gap_mae')]:
            assert abs(float(average(field))-float(scores[ref]))<1e-11
        wins=[results[k]['candidate_error']-results[k]['baseline_error'] for k in idx]
        print(group,len(idx),'wins / ties / losses',sum(x<0 for x in wins),wins.count(0),sum(x>0 for x in wins),'midpoint masks both gaps',sum(results[k]['mid_dominates'] for k in idx))
        print('MAE and gap gains',float(100*(1-average('candidate_error')/average('baseline_error'))),float(100*(1-average('candidate_gaperr')/average('baseline_gaperr'))))
        print('MSE and gap gains',float(100*(1-average('candidate_sq')/average('base_sq'))),float(100*(1-average('candidate_gap_sq')/average('base_gap_sq'))))
        print('Shared midpoint fraction of baseline squared error',float(average('mid_sq')/average('base_sq')))
        gd=[]
        for k in idx:
            if k[-1]!=0:continue
            h=(*k[:-1],3)
            if h not in results:continue
            gd.append((k[0],results[k]['gap'],results[h]['gap']))
        print('Common zero-high support',len(gd))
        for i in [1,2]:
            signed=mean(mean(a[i] for a in gd if a[0]==t) for t in years)
            absolute=mean(mean(abs(a[i]) for a in gd if a[0]==t) for t in years)
            print('rank',0 if i==1 else 3,'signed',float(signed),'absolute',float(absolute),'positive/negative',sum(a[i]>0 for a in gd),sum(a[i]<0 for a in gd))
    # Separable site check on all Broadbalk grain comparisons
    with (root/'broadbalk.wheat.txt').open() as f:
        b={(int(v['year']),v['plot']):Q(v['grain']) for v in csv.DictReader(f,delimiter='\t')}
    vals=[]
    for t in range(1889,1926):
        vals.append(b[t,('P17','P18')[t%2]]-b[t,'P10'])
    assert min(vals)>0
    print('Broadbalk N-only grain gaps',len(vals),float(mean(vals)),'minimum',float(min(vals)))
if __name__=='__main__':run()
