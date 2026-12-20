"""Score a submitted CSV with columns id,choice. Allowed choices pair and wait."""
from fractions import Fraction as F
from pathlib import Path
import csv,sys

def score(keys,submission):
    with keys.open(newline='') as f:truth={z['id']:z for z in csv.DictReader(f)}
    with submission.open(encoding='utf-8-sig',newline='') as f:
        choices={}
        for r in csv.DictReader(f):
            if r['id'] in choices or r['choice'] not in ('pair','wait'):raise ValueError('Invalid or duplicate choice')
            choices[r['id']]=r['choice']
    if set(choices)!=set(truth):raise ValueError('Missing or extra cases')
    correct=0
    gap=F(0)
    missed=F(0)
    zero=0
    for key,z in truth.items():
        gaps={c:abs(F(z[c+'_left'])-F(z[c+'_right'])) for c in ('pair','wait')}
        best=max(gaps.values())
        chosen=gaps[choices[key]]
        correct+=int(chosen==best)
        zero+=int(chosen==0<best)
        gap+=chosen
        missed+=best-chosen
    print('Best event chosen',correct,'of',len(choices))
    print('Mean gap in percentage points',round(float(100*gap/len(choices)),8))
    print('Mean missed gap in percentage points',round(float(100*missed/len(choices)),8))
    print('Uninformative choices with informative alternative',zero)

if __name__=='__main__':
    score(Path(__file__).resolve().parent/'experiments'/'answers.csv',Path(sys.argv[1]))
