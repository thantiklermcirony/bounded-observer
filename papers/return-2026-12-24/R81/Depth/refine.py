"""Optional search. The verifier does not depend on these numerical solutions."""
import json
import mpmath as mp

# Active sets estimated by adding violating local minima to the time grid.
start=[
([.18073758,.33160622,.25358123,.15604999,.07802499],[.25,.35983496,.625,.89016504,1],[.2499238,.3472756,.19993904,.1403806,.06248095]),
([.17740871,.30280451,.24034061,.15972997,.11971621],[.25,.42697281,.73084306,.97061702],[.399296,.259003,.22646,.11524]),
([.06812604,.28677206,.34924559,.10473160,.19112471],[.25,.54590662,1],[.722357,.021825,.255818]),
([.264682725,0,.204168799,.31652671,.214621766],[.25],[1]),
([.00249749,.4833536,.02133421,.35250174,.14031297],[.25,.87036239],[.984602318,.015397684]),
([.17660241,.00165998,.42343804,.32267012,.07562944],[.25,.93334655],[.99894043,.00105957]),
([.000045792,.399967358,.399971266,.171446982,.028568601],[.25,1],[.999969444,.00003055646]),
([70/256,112/256,56/256,16/256,2/256],[.25],[1])]

def poly(x):
    z=1-2*x
    y=mp.matrix([1,z,2*z**2-1,4*z**3-3*z,8*z**4-8*z**2+1])
    f=mp.matrix([0,1,2*z,4*z**2-1,8*z**3-4*z])
    dy=mp.matrix([0,-2,-8*z,6-24*z**2,32*z-64*z**3])
    df=mp.matrix([0,0,-4,-16*z,8-48*z**2])
    return y,f,dy,df

def refine(d):
    M,X,L=start[d-1]
    s=[j for j,a in enumerate(M) if a>0]
    interior=[i for i,x in enumerate(X) if .25<x<1]
    def unpack(u):
        m=[0]*5
        for j,a in zip(s,u):m[j]=a
        xs=list(map(mp.mpf,X))
        for j,a in zip(interior,u[len(s):]):xs[j]=a
        return m,xs,u[-len(X):]
    def equations(*u):
        m,xs,lam=unpack(u)
        mat=mp.diag(m)
        def proj(k):
            if k>=d:return mp.eye(5)
            B=mp.matrix([[j**l for l in range(k,d,2)] for j in range(5)])
            return mp.eye(5)-B*(B.T*mat*B)**-1*B.T*mat
        E,O=proj(0),proj(1)
        val,slope=[],[]
        grad=mp.matrix(5,1)
        for i,(x,w) in enumerate(zip(xs,lam)):
            a,b,da,db=poly(x)
            c,g=E*a,O*b
            y=4*x*(1-x)
            loss=mp.matrix([c[j]**2+y*g[j]**2 for j in range(5)])
            grad+=w*loss
            val.append(mp.fdot(m,loss))
            if i in interior:
                slope.append(mp.fdot(m,[2*c[j]*da[j]+2*y*g[j]*db[j]+4*(1-2*x)*g[j]**2 for j in range(5)]))
        return [sum(m)-1,sum(lam)-1]+[grad[j]-grad[s[0]] for j in s[1:]]+[v-val[0] for v in val[1:]]+slope
    init=tuple([M[j] for j in s]+[X[i] for i in interior]+L)
    z=mp.findroot(equations,init,tol=mp.mpf('1e-44'),maxsteps=30)
    m,x,w=unpack(list(z))
    digits=18
    def rat(v):return int(mp.nint(10**digits*v))
    return dict(weights=list(map(rat,m)),queries=list(map(rat,x)),mix=list(map(rat,w)))
if __name__=='__main__':
    mp.mp.dps=65
    print(json.dumps([refine(d) for d in range(1,9)],indent=1))
