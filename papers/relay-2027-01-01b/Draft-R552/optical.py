"""Diagnostic on public CUSAC optical scans. Explicit opt-in to network, or pass a local folder."""
import argparse
import csv
import io
from pathlib import Path
from hashlib import sha256
from urllib.request import Request,urlopen
from math import sqrt,log

url="https://www.cusac.org/testing-reality/documents/"
pins={
    "Single-slit---left-slit.csv":"1c3c8aa34f32b741001d97fe28e896c816301ad1a6e014311c7ee809f97f6ad3",
    "Single_slit---right-slit.csv":"5042d563b0d52f8492e23abdc800b15a87af69fd71056bfac833b4330341b7ea",
    "double-slit---calib_123-1.csv":"9066f2e375a84316478ac2caa000f13882263bb1c6f761ad4dcd028be7d4da3e"
}

def read(name,folder):
    if folder is None:
        with urlopen(Request(url+name,headers={"User-Agent":"Research data reader"}),timeout=25) as response:
            data=response.read(100000)
    else:
        data=(folder/name).read_bytes()
    if sha256(data).hexdigest()!=pins[name]:
        raise ValueError("Source bytes changed. Recheck version and units before analysis.")
    vals=list(csv.reader(io.StringIO(data.decode("utf8"))))
    assert "2 seconds" in vals[0][0]
    result={}
    for pos,y,rate in vals[2:]:
        t=int(float(pos))
        assert t==float(pos) and t not in result and 2*float(rate)==int(y)
        result[t]=int(y)
    print(name,len(result),pins[name][:12])
    return result

def interval(x,level):
    # Inverted Poisson tail bound. Return endpoints rounded outwards by bisection.
    def dev(mu): return x*log(x/mu)+mu-x
    low,high=0.,float(x)
    for _ in range(55):
        mid=(low+high)/2
        if dev(mid)>level: low=mid
        else: high=mid
    left=low
    low,high=float(x),3.*x
    assert dev(high)>level
    for _ in range(55):
        mid=(low+high)/2
        if dev(mid)>level: high=mid
        else: low=mid
    return left-1e-7,high+1e-7

def analyse(folder):
    L,R,Z=[read(n,folder) for n in pins]
    idx=sorted(set(L)&set(R)&set(Z))
    assert idx==list(range(17500,22501,100))
    print("Common printed positions:",len(idx))
    violations=[t for t in idx if (Z[t]-L[t]-R[t])**2>4*L[t]*R[t]]
    print("Point violations at equal scales:",len(violations),min(violations),max(violations))
    assert violations==list(range(20200,22401,100))
    lo=max((sqrt(L[t])-sqrt(R[t]))**2/Z[t] for t in idx)
    hi=min((sqrt(L[t])+sqrt(R[t]))**2/Z[t] for t in idx)
    print("Allowed multiplier on both-open scan at fixed positions: %.9f to %.9f"%(lo,hi))
    for t in (18800,20800):
        print("At",t,L[t],R[t],Z[t],"ratio %.9f"%(Z[t]/(L[t]+R[t])))
    n=sum(map(len,[L,R,Z]))
    level=log(2*n/.01)
    A,B,C=[{k:interval(x,level) for k,x in vals.items()} for vals in (L,R,Z)]
    # Scale-independent sign test conditional on a two-amplitude upper envelope.
    def bound(i,j,offset,noise):
        if noise:
            return (2*C[i+offset][1]/C[j+offset][0]*
                    max(A[j][1]/A[i][0],B[j][1]/B[i][0]))
        return 2*Z[i+offset]/Z[j+offset]*max(L[j]/L[i],R[j]/R[i])
    assert C[20800][0]>2*(A[20800][1]+B[20800][1])
    print("20800 worst equal-gain C minus 2(A+B): %.3f"%
          (C[20800][0]-2*(A[20800][1]+B[20800][1])))
    for noise in (False,True):
        opt={offset:min((bound(i,j,offset,noise),i,j) for i in idx for j in idx)
             for offset in range(0,1001,50)}
        m=max(opt,key=lambda k:opt[k][0])
        robust=min((max(min(bound(i,j,k,noise) for j in idx) for k in opt),i) for i in idx)
        print("Poisson envelope" if noise else "Point estimates")
        print("Fixed axis %.9f at %d via %d"%opt[0])
        print("Worst of %d offsets, delta %d: %.9f at %d via %d"%(len(opt),m,*opt[m]))
        print("One target across offsets: %.9f at %d"%robust)
        assert opt[m][0]<1
        if robust[0]<1:
            print("Conditional p/q upper bound %.9f"%(robust[0]/(2-robust[0])))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    group=ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--folder",type=Path)
    group.add_argument("--fetch",action="store_true")
    arg=ap.parse_args()
    analyse(arg.folder)
