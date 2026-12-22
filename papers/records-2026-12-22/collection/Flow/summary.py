"""Confront three kinds of evidence using the frozen laws."""
from detail import *
from longer import values
from refit import fresh,refits
from survey import ks,columns,powers
import survey
from bias import fit as fitbias
U,Lc=np.loadtxt(here/'control.txt')[:,1:].T.reshape(2,3,-1)
def saved():
    m1=np.loadtxt(here/'detail.txt').reshape(len(names),-1,5)[:,:,2:].transpose(0,2,1)
    m2=np.loadtxt(here/'extra.txt').reshape(5,-1,5)[:,:,2:].transpose(0,2,1)
    return np.concatenate([m1,m2])
labels=names+[t[0] for t in refits]+['cos4','cos6']
def extra(n,p,nt,pt):
    def calculate(p,z):return np.einsum('nvi,nijab,nvj->vab',z,p,z,optimize=True)
    b=frequencies(n)
    fixed=calculate(p,fresh(b))
    plus=calculate(p,values(b)@np.eye(7)[[0,4,5]])+calculate(pt,values(frequencies(nt)))
    print('# index ell TT TE EE order:',' '.join(labels[-5:]))
    for i,r in enumerate(np.concatenate([fixed,plus])):
        np.savetxt(sys.stdout,np.column_stack([np.full(len(centres),i),centres,r.T]),fmt='%d %.6f %.9g %.9g %.9g')
def report():
    allmodel=saved()
    er=allmodel[names.index('early')]
    print('Distances in quoted errors. First 90 vs CAMB, next 99 vs CAMB, next 99 vs early, all 189 vs shifted data')
    print('name              D90 max90 D99 max99 De99 maxe99 Ddata maxdata')
    for name,a in zip(labels,allmodel):
        dif=(a-U)/Err
        alle=[dif[:,:30],dif[:,30:],((a-er)/Err)[:,30:],(a+Lc-U-Ydata)/Err]
        print('%10s'%name,' '.join('%.5f'%z for t in alle for z in (np.linalg.norm(t),abs(t).max())))
    print('Motion. Two fitted northern bias parameters with displacement=2, Q north, Q south, max fractional power offset vs CAMB')
    t=ks*SV
    allst=np.concatenate([states(t),fresh(t),values(t)@np.eye(7)[[0,4,5]]],axis=1)
    base=np.loadtxt(here.parent/'Imprint/plasma.txt',skiprows=12)[:,4]
    for i,name in enumerate(labels[:7]+labels[-5:]):
        m1=powers(allst[:,i,:])
        b,h,k,_,_,_=fitbias(m1/survey.test.UNIT,1,sig=2.)
        print('%10s'%name,' '.join('%.6g'%r for r in [*b,h,k,abs(m1[2]/base-1).max()]))
    for tag in ['split','fixed','mixed']:
        diff=abs((allmodel[labels.index(tag)]-U)/Err)
        assert diff[:,:30].max()<.4 and diff[:,30:].max()>20
    assert abs((er-allmodel[labels.index('nu10')])/Err).max()<.015
    assert abs((allmodel[labels.index('cos4')]-U)/Err).max()<.7
if __name__=='__main__':report()
