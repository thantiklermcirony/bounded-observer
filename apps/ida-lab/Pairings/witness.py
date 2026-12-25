"""Build the two artificial joint tables and verify each margin and score."""
import csv
from io import StringIO
from match import best, limits, histogram, read, F, lcm, GROUPS


def witnesses():
    data = read()
    buf = StringIO()
    w = csv.writer(buf,lineterminator='\n')
    w.writerow(['artificial_table','mentions_100','correct_100','mentions_50',
                'correct_50','weight_out_of_728','qualifies'])
    for run in ('E3','E4'):
        a, b = run+'-3',run+'-2'
        n = lcm(GROUPS[a],GROUPS[b])
        x,y = histogram(data,a,n),histogram(data,b,n)
        for k in range(1,5):
            def event(p,q):
                return p[0]<q[0] and p[1]>=max(k,q[1])
            lo,hi = limits(x,y,event)
            print(run,'minimum correct',k,'|',lo,'to',hi)
            if run!='E3' or k!=3:
                continue
            assert n==728 and lo==0 and hi==F(29,56)
            assert hi==F(sum(z for q,z in y.items() if q[0]>0),n)
            for name, high, wanted in [('lower',False,0),('upper',True,377)]:
                _, table = best(x,y,lambda p,q:event(p,q)==high)
                assert sum(z for (p,q),z in table.items() if event(p,q))==wanted
                for (p,q),z in sorted(table.items()):
                    if z:
                        w.writerow([name,*p,*q,z,int(event(p,q))])
    return buf.getvalue()


if __name__=='__main__':
    from pathlib import Path
    assert Path(__file__).with_name('pairs.csv').read_text(encoding='utf8')==witnesses()
    print('Both synthetic tables match the saved file.')
