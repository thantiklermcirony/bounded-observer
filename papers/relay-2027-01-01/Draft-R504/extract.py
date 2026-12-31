"""Rebuild the small numerical extract from the authors' CC BY 4.0 archive.
See Delft.md for the DOI, attribution and scope. No source code is executed.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import io
import zipfile

ARCHIVE='0016ad7444625d4d496b871cc475c846203869eb504e0703a297bec7d163f1cf'


def extract(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=ARCHIVE:
        raise ValueError('Expected the 4TU version 3 archive identified in Delft.md.')
    dest=io.StringIO()
    out=csv.writer(dest,lineterminator='\n')
    out.writerow(['sample','axis','events','p00','p01','p10','p11'])
    with zipfile.ZipFile(path) as z:
        def rows(name):
            lines=z.read('data/'+name+'.csv').decode().splitlines()
            return list(csv.DictReader(line for line in lines if line and line[0]!='#'))
        for side in ['ab','bc']:
            rs=rows('xyz_'+side+'_data')
            for b in ['0','1']:
                suffix=' psi'+b
                for row in rs:
                    if row['correlator'] in ['XX','YY','ZZ']:
                        out.writerow([side.upper()+b,row['correlator'],int(float(row['events'+suffix]))]+
                                     [row['p'+str(i)+suffix] for i in range(4)])
        for b in ['00','01','10','11','all']:
            for row in rows('swapping_data_'+b):
                out.writerow(['AC'+b,row['correlator'],int(float(row['events']))]+
                              [row['p'+str(i)] for i in range(4)])
    return dest.getvalue()


def calibration(path):
    dest=io.StringIO()
    out=csv.writer(dest,lineterminator='\n')
    out.writerow(['link','node','F0','F1','u_F0','u_F1'])
    with zipfile.ZipFile(path) as z:
        for link,file,indices in [('AB','xyz_ab',(0,1)),('BC','xyz_bc',(1,2)),('AC','swapping',(0,2))]:
            rows=z.read('data/'+file+'_ssro_fidelities.csv').decode().splitlines()
            settings=list(csv.DictReader(s for s in rows if s and s[0]!='#'))
            for i in indices:
                row=settings[i]
                out.writerow([link,row[''],row['F0'],row['F1'],row['u_F0'],row['u_F1']])
    return dest.getvalue()


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('archive',type=Path)
    args=ap.parse_args()
    body=extract(args.archive)
    if body!=Path(__file__).with_name('delft.csv').read_text('utf8'):
        raise ValueError('Published extract differs')
    if calibration(args.archive)!=Path(__file__).with_name('settings.csv').read_text('utf8'):
        raise ValueError('Readout calibration extract differs')
    print('All 27 correlator rows and six readout settings match the version 3 source archive.')
