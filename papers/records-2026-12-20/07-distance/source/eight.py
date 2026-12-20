"""Scalar curvature jump with eight exact contrast coefficients.
Tests at finite scales and an independent quadratic-form certificate.
The lower bound is a separate proof in the paper.
"""
from nine import cases,contrasts,axes
from itertools import combinations
from math import sqrt
import numpy as np
import csv

a,b,c=axes
zero=np.zeros(3)
def query(u,v):
    return (u+v)/sqrt(2),(u-v)/sqrt(2)
pairs=[(a,zero),(b,zero),(c,zero),(a,b)]+[(u,c) for u in query(a,b)]+[query(a,c),query(b,c)]
weights=np.array([8,8,8,-6,-4,-4,-2,-2])

def fit(d):
    return weights@np.array([d(u,v) for u,v in pairs])

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    # Symmetric matrices in orthonormal Frobenius coordinates.
    def coord(M):
        return np.array([*np.diag(M),*(sqrt(2)*M[i,j] for i,j in combinations(range(3),2))])
    X=np.array([coord(np.outer(u,u)-np.outer(v,v)) for u,v in pairs])
    Q=(np.outer(coord(np.eye(3)),coord(np.eye(3)))-np.eye(6))/2
    assert np.linalg.norm((X.T*weights)@X/8-Q)<1e-14
    assert np.allclose(np.linalg.eigvalsh(Q),[-.5]*5+[1])
    rows=[]
    for k in range(2,7):
        t=2.**(-k)
        errors=[]
        for name,psi,K in cases():
            d1=fit(contrasts(psi,t))
            d2=fit(contrasts(psi,-t))
            combined=(d1+d2)/2
            e=abs(combined-sum(K))
            errors.append(e)
            rows.append([name,t,sum(K),d1,d2,combined,e])
        print(t,"peak error after reversal",max(errors))
    assert max(errors)<.001
    with open("eight.csv","w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["world","step","target","forward","reverse","combined","error"])
        w.writerows(rows)
    print("PASS  Eight contrasts. Operator identity and 130 finite-step tests.")
