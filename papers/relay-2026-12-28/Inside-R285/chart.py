"""Exact thresholds for the interactive guide. All D=1..12."""
from fractions import Fraction as F
from band import table_row
from frontier import price,necessary

def samples():
    bands=[[0]*8]
    errors=[[0]*12]
    floor=[0]
    for d in range(1,13):
        bands.append(list(table_row(d)))
        targets=[F(1,b) for b in (20,100,1000,10000,100000,10**6,10**7,10**8,10**9,10**10,10**11,10**12)]
        first=[]
        for n,e in enumerate(price(d,2600),1):
            while len(first)<len(targets) and e<=targets[len(first)]:
                first.append(n)
            if len(first)==len(targets):break
        assert len(first)==len(targets)
        errors.append(first)
        floor.append(max(bands[-1][1],necessary(d,1,0)))
    return dict(bands=bands,errors=errors,floor=floor)
