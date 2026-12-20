"""Optional regeneration of derived curve means from a pinned archive."""
from pathlib import Path
from urllib.request import urlopen
from fractions import Fraction as Q
from collections import defaultdict
import io,csv,hashlib,tarfile,sys
ROOT=Path(__file__).resolve().parent
URL='https://cran.r-project.org/src/contrib/agridat_1.27.tar.gz'
ALT='https://cran.r-project.org/src/contrib/Archive/agridat/agridat_1.27.tar.gz'
def extract(blob):
    assert hashlib.sha256(blob).hexdigest()=='572e6dc3da36c08d70c10eed6e117b5b5fc42eaa2e3810e7bcdc591d3ebc6017'
    curves=defaultdict(list)
    with tarfile.open(fileobj=io.BytesIO(blob),mode='r:gz') as tar:
        def rows(ds):
            return list(csv.DictReader(io.StringIO(tar.extractfile('agridat/data/'+ds+'.txt').read().decode()),delimiter='\t'))
        lup=rows('verbyla.lupin')
        assert len(lup)==1420
        for r in lup:
            i=(f"lupin{r['year']}",r['site'],r['loc'],r['gen'],int(r['rate']))
            curves[i].append((r['rep'],Q(r['yield']) if r['yield']!='NA' else None))
        for r in rows('mcleod.barley'):
            i=('barley',r['site']+'_'+r['year'],r['site'],'-',int(r['rate']))
            curves[i].append(('-',Q(r['yield'])))
        for r in rows('petersen.sorghum.cowpea'):
            assert int(r['srows'])+int(r['crows'])==5
            i=('row_mix','Tanzania','Tanzania','-',int(r['srows']))
            curves[i].append((r['block'],Q(r['syield'])+Q(r['cyield'])))
    def avg(x):return str(sum(x)/len(x)) if x else ''
    with (ROOT/'cell_means.csv').open('w',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow('study site location variety rate rows_in_archive n_observed mean first_two last complete3'.split())
        for i,cells in sorted(curves.items()):
            vals=[v for _,v in cells if v is not None]
            train=hold=[];ok3=False
            if i[0]=='lupin92':
                assert len(cells)==3
                train=[v for k,v in cells if k!='R3' and v is not None]
                hold=[v for k,v in cells if k=='R3' and v is not None]
                ok3=len(vals)==3 and sorted(k for k,_ in cells)==['R1','R2','R3']
            assert vals
            w.writerow([*i,len(cells),len(vals),avg(vals),avg(train),avg(hold),int(ok3)])
if __name__=='__main__':
    if len(sys.argv)>1:blob=Path(sys.argv[1]).read_bytes()
    else:
        try:blob=urlopen(URL,timeout=90).read()
        except Exception:blob=urlopen(ALT,timeout=90).read()
    extract(blob)
