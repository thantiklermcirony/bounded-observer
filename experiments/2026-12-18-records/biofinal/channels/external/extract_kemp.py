"""Extract untreated wild-type HEK current segments for the shorter, exploratory transfer check.
Python 3.10+. Pass --download or --source-dir holding the five upstream CSVs."""
from pathlib import Path
import argparse, csv, io, math, hashlib
from urllib.request import urlopen
root=Path(__file__).resolve().parent
pinned='473bf7ab19f68b35e3adc353ff6ef5856b941dc1'
url=f'https://raw.githubusercontent.com/CardiacModelling/R56Q-modelling/{pinned}/data/Inactivation/'
files=[{"i":1,"sha":"28d40850e25c7bcc0f27d4b831df85fdf0d2567e"},{"i":2,"sha":"300777dee8d9deae8f5b2753d12fe82ed72a84fe"},{"i":3,"sha":"6297dc885f1d6b1c904f8b13d59393bf7199417d"},{"i":4,"sha":"f0849d5ceda28b66ab29ed0c1ec0f86e37841301"},{"i":5,"sha":"6ef4473d018710bc50419836a7b2f8eca2b6ca53"}]
def extract(cell,source):
    rows=csv.reader(source)
    for j in range(800):
        total=0.
        for d in range(10):
            t,c=map(float,next(rows))
            if not all(map(math.isfinite,[t,c])) or abs(t-(2600+j+d/10))>1.e-7:
                raise ValueError('Unexpected source times or nonfinite reading')
            total+=c
        yield [cell,-110,f'{j}.45',f'{total/10000:.12g}',int(cell in [1,2,4])]
def recreate(source,rec):
    cell=rec['i']
    name=f'inactivation-WT-cell-{cell}.csv'
    if source is None:
        with urlopen(url+name,timeout=120) as conn: raw=conn.read()
    else: raw=(source/name).read_bytes()
    git_id=hashlib.sha1(('blob '+str(len(raw))+'\0').encode()+raw).hexdigest()
    if git_id!=rec['sha']:raise ValueError('Unrecognised Git blob '+name)
    lines=raw.decode('utf-8').splitlines()
    return extract(cell,lines[26001:34001])
def write(out,inputs):
    with out.open('w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['cell','voltage_mV','t_ms','current_nA','authors_selected'])
        for rows in inputs:writer.writerows(rows)
    return hashlib.sha256(out.read_bytes()).hexdigest()
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument('--download',action='store_true')
    group.add_argument('--source-dir',type=Path)
    p.add_argument('--out',type=Path,default=root/'kemp_recreated.csv')
    options=p.parse_args()
    digest=write(options.out,(recreate(options.source_dir,rec) for rec in files))
    print('CSV SHA-256',digest)
    if digest!=(root/'kemp.sha256').read_text().split()[0]:
        raise RuntimeError('Unexpected output digest')
