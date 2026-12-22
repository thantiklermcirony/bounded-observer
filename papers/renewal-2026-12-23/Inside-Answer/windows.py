"""The meter's spectrum selects the readable moments. Exhaustive small worlds."""
import numpy as np
from itertools import combinations,product
from math import comb
from reader import addresses,words,word,check

def product_sign(z,A):return int(np.prod([z[i] for i in A]))
def possible(charges,cap,values):
    # All charge windows, including those near the endpoints.
    totals={c+b for c in charges for b in values}
    windows=[{i for i,k in enumerate(charges) if Q-k in values} for Q in totals]
    return [a for l in range(min(len(charges),2*cap)+1) for a in combinations(range(len(charges)),l)
            if any(set(a).issubset(w) for w in windows)]
def count(m,B,T):
    if T==0:return 1
    return 1+m+sum((m-r)*sum(comb(r-1,l) for l in range(min(r-1,2*T-2)+1))
                  for r in range(1,min(m-1,B)+1))

# Two rails accumulate their relative phases, then a Hadamard reads the product.
def compare(z,A):
    state=np.array([1,1],dtype=complex)/np.sqrt(2)
    for j in range(0,len(A),2):
        if j+1<len(A):
            state*=-1j*np.array([z[A[j]],z[A[j+1]]])
        else:
            state*=np.exp(-1j*z[A[j]]*np.pi/4*np.array([1,-1]))
            state[1]*=-1j
    return abs(state.sum()/np.sqrt(2))**2
def signs():
    m=6
    table=list(product((-1,1),repeat=m))
    seen=0
    print('Six charges. Independent moments including normalization.')
    print('width    T=0  T=1  T=2  T=3')
    for b in range(6):
        row=[]
        for T in range(4):
            sets=possible(range(m),T,range(b+1))
            gram=np.array([[product_sign(z,A) for z in table] for A in sets])
            check(gram@gram.T,len(table)*np.eye(len(sets)))
            assert len(sets)==count(m,b,T)
            row.append(len(sets))
        print('%5d    '%b+' '.join('%4d'%k for k in row))
    for z in table:
        for A in possible(range(m),3,range(6)):
            assert abs(compare(z,A)-(1+product_sign(z,A))/2)<1e-12
            seen+=1
    assert (0,5) in possible(range(m),1,[0,5]) and (0,5) not in possible(range(m),99,range(5))
    print(seen,'phase-accumulation checks')
    for A in [(0,5),(0,1,2),(0,1,2,3,4,5)]:
        v=np.array([product_sign(z,A) for z in table])
        for b in range(6):
            for t in range(4):
                allowed=possible(range(m),t,range(b+1))
                data=gram[[possible(range(m),3,range(m)).index(u) for u in allowed]]
                gap=np.max(abs(data[:,v==1].mean(axis=1)-data[:,v==-1].mean(axis=1)))
                check(gap,2 if b>=max(A)-min(A) and 2*t>=len(A) else 0)
        print('first separation',A,'width',max(A)-min(A),'contacts',(len(A)+1)//2)

def one():
    # Fixed total three. Hidden charge cell is explicit in the basis.
    # The last digit tags the spectator without consuming charge.
    basis=[(w,b,t) for w,b,t in product(words,range(2),range(3)) if sum(w)+b==3]
    n=len(basis)
    def unit(w,b,t):return np.eye(n)[basis.index((w,b,t))]
    x=unit((1,1,1),0,0)/np.sqrt(2)
    for s in range(3):
        w=[1,1,1];w[s]=0
        x+=unit(tuple(w),1,s)/np.sqrt(6)
    check(x@x,1)
    for time in (0,np.pi/4,np.pi/2,1.123):
        result=[]
        for delta in (1,-1):
            rho=np.zeros((n,n),dtype=complex)
            for e,sgn in product(addresses,(-1,1)):
                H=np.zeros((n,n))
                for b,t in product((0,1),range(3)):
                    p=unit(word(e,0,1-b),b,t)
                    q=unit(word(e,1,1-b),b,t)
                    H+=sgn*(delta if b==0 else 1)*(np.outer(p,q)+np.outer(q,p))
                y=(np.eye(n)+(np.cos(time)-1)*H@H-1j*np.sin(time)*H)@x
                rho+=np.outer(y,y.conj())/12
            check(np.trace(rho),1)
            result.append(rho)
        success=.5+np.sum(abs(np.linalg.eigvalsh(result[0]-result[1])))/4
        check(success,.5+np.sin(time)**2/(2*np.sqrt(3)))
        print('time %.6f single contact best %.9f'%(time,success))
if __name__=='__main__':signs();one()
