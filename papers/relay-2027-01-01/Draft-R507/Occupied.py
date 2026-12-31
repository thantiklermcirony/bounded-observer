"""The search receives only trace and pair answers. Matrices remain in the simulator."""
from fractions import Fraction as F
from Mixed import jordan, trace, seeds, diagonal, dephase


def oracle(states):
    # Store unnormalized Gaussian integer numerators and exact denominators.
    cache = {i:(x,trace(x)) for i,x in enumerate(states)}
    def value(w):
        if w not in cache:
            x,a = value(w[0])
            y,b = value(w[1])
            cache[w] = (jordan(x,y),2*a*b)
        return cache[w]
    def mean(w):
        x,n = value(w)
        return F(trace(x),n)
    return mean


def dot(v,w):
    return sum(a*b for a,b in zip(v,w))


def infer(number,mean):
    # Incremental inverse Gram update. Neither the carrier dimension nor the
    # tested sector size is supplied. Each term in a query is a finite tree.
    basis,inv = [],[]
    queries = 0
    def offer(w):
        nonlocal inv,queries
        queries += 1
        b = [mean((v,w)) for v in basis]
        c = [dot(row,b) for row in inv]
        delta = mean((w,w))-dot(b,c)
        assert delta>=0
        if not delta:
            return
        inv = [[u+x*y/delta for u,y in zip(row,c)]+[-x/delta]
               for row,x in zip(inv,c)] + [[-x/delta for x in c]+[1/delta]]
        basis.append(w)
    for i in range(number):
        offer(i)
    j = 0
    while j<len(basis):
        for i in range(j+1):
            offer((basis[i],basis[j]))
        j+=1
    b = [mean(v) for v in basis]
    c = [dot(row,b) for row in inv]
    k = dot(b,c)
    assert k.denominator==1
    return k.numerator,len(basis),len(basis)==k*k,queries


def pad(xs,extra,repeat):
    out = []
    for x in xs:
        n = len(x)
        size = n*repeat+extra
        out.append(tuple(tuple(x[i%n][j%n] if i//n==j//n<repeat else (0,0)
                               for i in range(size)) for j in range(size)))
    return out


print("model              carrier  occupied  Jordan rank  protected  trees offered")
for m in [2,3,4]:
    xs = seeds(m)
    for name,inputs,extra,copies,rank in [
        ("full",xs,0,1,m*m),
        ("unused levels",xs,3,1,m*m),
        ("duplicate blocks",xs,0,2,m*m),
        ("real",seeds(m,False),1,1,m*(m+1)//2),
        ("dephased",list(map(dephase,xs)),2,1,m)]:
        data = pad(inputs,extra,copies)
        k,r,protected,n = infer(len(data),oracle(data))
        assert (k,r,protected)==(m*copies,rank,rank==(m*copies)**2)
        print(f"{name:18} {len(data[0]):7} {k:9} {r:12} {str(protected):>10} {n:14}")

for q in [1_000,1_000_000]:
    x = diagonal([q,1])
    assert infer(1,oracle([x]))[:3]==(2,2,False)
assert infer(1,oracle([diagonal([1,0])]))[:3]==(1,1,True)
print("Tiny positive weight changes exact occupied dimension. Unused levels do not.")
