"""Check the near-degenerate competitor and the fourth-order directional law."""
from moments import mp,q,T,observe,forward,gap,extend,apply,dot
def reports24(v):
    return v[:22]+[sum(v[22:25]),sum(v[25:31])]
def compact(G):return mp.diag([q(x) for x in G]).tolist()
identity=compact([1,1,1])
I=mp.eye(3)
r=1/mp.sqrt(2)
O=mp.matrix([[1,0,0],[0,r,r],[0,r,-r]])
M=[[q(2),q(-1)],[q(-1),q(2)]]
def system(d,eta,closing):
    A=O*mp.matrix([[2,-1,0],[-1,2,d],[0,d,eta]])*O.T
    h=q(1) if closing else d
    R=[compact(['.5','.75','.75'])]*2 if closing else [compact([1+z+d*d,1,1]) for z in (d,-d)]
    return A.tolist(),[[q(0)]*3,[h,0,0],[-h,0,0]],[identity]+R

def diagnosis():
    zero=q(0)
    for closing in [False,True]:
        G=compact(['3.5','.75','.75']) if closing else identity
        ref=observe(M,[[zero]*3]*2,[identity,G])
        vals=[]
        for power in (2,4,6,8):
            t=q(10)**(-power)
            model=system(zero,t,True) if closing else system(t,q(2),False)
            v=observe(*model)
            vals.append(gap(reports24(v),reports24(ref)))
            print('soft mode' if closing else 'reflection', '1e-%d'%power,
                  'max 24',mp.nstr(vals[-1],6),'max 31',mp.nstr(gap(v,ref),6))
        for a,b in zip(vals,vals[1:]):
            assert abs(a/b/(100 if closing else 10000)-1)<q('.02')
    exact=observe(*system(zero,zero,True))
    assert gap(reports24(exact),reports24(ref))<q('1e-57')
    assert gap(exact,ref)>q('1e-26')
    print('Zero-mass limit cancels the 24 reports but fails separate fourth moments.')
    # Test the off-diagonal example of moments.py on arbitrary unit directions.
    base=(mp.matrix([['2','-.8'],['-.8','2.3']]).tolist(),
          mp.matrix([['.1','.07','-.02'],['-.15','.1','.09']]).tolist(),
          [(mp.matrix([[10,1,0],[1,12,1],[0,1,9]])/10).tolist(),
           (mp.matrix([[25,2,1],[2,18,-1],[1,-1,22]])/10).tolist()])
    extra=extend(base,'shape')
    def fourth(model,n):
        mat,drift,shape=model
        a=[dot(n,d) for d in drift]
        b=[dot(n,apply(H,n))-v*v for H,v in zip(shape,a)]
        return forward(mat,a,b)[4][0]
    peak=observe(*extra)[28]-observe(*base)[28]
    for a in range(0,181,10):
        theta=mp.pi*a/180
        n=[mp.cos(theta),mp.sin(theta),zero]
        actual=fourth(extra,n)-fourth(base,n)
        assert abs(actual-peak*mp.sin(2*theta)**2/4)<q('1e-55')
    print('19 directional comparisons passed. Unit direction maximum',mp.nstr(peak/4,16))
    print('Combined fourth report',mp.nstr(peak,16))
    return peak

if __name__=='__main__':diagnosis()
