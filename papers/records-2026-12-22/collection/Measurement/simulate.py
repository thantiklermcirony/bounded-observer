"""Reproduce independent streams. No scattering formulas enter the sampler."""
from pathlib import Path
import json
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from worms import run
def plan():
    for M,T,F,xi,w,n,r,biases in [
        (377,188,2.6,47.07,14000,48000,6,[2.95,7.15,12.45]),
        (206,104,2.4,25.7,12000,48000,6,[2.93,7.00,11.95]),
        (112,56,2.2,13.95,12000,56000,6,[2.86,6.60,10.82]),
        (63,32,2.,7.89,14000,72000,6,[2.78,6.0,9.20]),
        (112,112,2.2,13.95,15000,56000,6,[2.86,6.60,10.82]),
        (206,208,2.4,25.7,14000,52000,6,[2.93,7.00,11.95])]:
        for Q,bias in zip((16,60,128),biases):
            yield M,T,F,xi,Q,bias,w,n,r
def tasks():
    for index,g in enumerate(plan()):
        M,T,F,xi,Q,bias,w,n,r=g
        for j in range(r):
            yield M,T,F,xi,Q,bias,w,n,j,4712519+index*47+j
def simulate(params):
    M,T,F,xi,Q,bias,w,n,j,seed=params
    arr,cost=run(M,T,F,bias/xi,seed,w,n,j%2,128)
    bins=[sorted(Counter(chunk.tolist()).items()) for chunk in arr.reshape(4,-1)]
    return [params,cost,bins]
def main():
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--threads",type=int,default=6)
    p.add_argument("--single",type=int)
    p.add_argument("--out",default="rerun.txt")
    a=p.parse_args()
    items=list(tasks())
    if a.single is not None:items=[items[a.single]]
    run(2,2,1.,.2,3,500,3,0,128)
    with Path(a.out).open("x",encoding="ascii",newline="\n") as f, ThreadPoolExecutor(a.threads) as pool:
        for row in pool.map(simulate,items):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],row[1],flush=True)
if __name__=="__main__":main()
