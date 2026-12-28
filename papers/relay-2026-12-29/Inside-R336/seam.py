"""R336. Exact order search. Python 3.10+, standard library only."""
from collections import Counter
from itertools import permutations, product


def grid(n):
    def v(i,j):
        return (i%n)*n+j%n
    triangles = [(v(i,j),v(i+a,j+b),v(i+1,j+1))
                 for i,j in product(range(n),repeat=2) for a,b in ((1,0),(0,1))]
    edges = [(v(i,j),v(i+a,j+b))
             for i,j in product(range(n),repeat=2) for a,b in ((1,0),(0,1),(1,1))]
    return triangles,edges


def expected(n):
    return 3*n,4*n-2,4*n-4


def search(n):
    """All strict orders by subset DP. Every next vertex gets the next higher rank.

    A directed edge is charged when its tail arrives after its head.
    A face is charged when its second vertex arrives. Its whole order,
    and in particular its middle, are then uniquely determined.
    """
    faces,edges = grid(n)
    size = n*n
    out = [sum(1<<b for a,b in edges if a==v) for v in range(size)]
    pending = [[] for _ in range(size)]
    for f in faces:
        for v in f:
            others = sum(1<<w for w in f if w!=v)
            pending[v].append((others,1<<f[0],v==f[1]))
    def solve():
        dp = [(0,0,0)] + [None]*((1<<size)-1)
        for mask in range(1,1<<size):
            edge = rank = mid = 100*size
            options = mask
            while options:
                bit = options & -options
                options ^= bit
                v = bit.bit_length()-1
                prev = mask^bit
                e,r,m = dp[prev]
                e += (prev & out[v]).bit_count()
                for pair,low,central in pending[v]:
                    included = prev & pair
                    if included == 0 or included == pair:
                        continue
                    if not central:
                        m += 1
                        r += 1
                    elif included != low:
                        r += 1
                edge = min(edge,e)
                rank = min(rank,r)
                mid = min(mid,m)
            dp[mask] = edge,rank,mid
        return dp[-1]
    result = solve()
    assert result == expected(n)
    print("subset DP",n,"x",n,"states",2**size,"minima",*result)


def verify(n):
    """Test all six strict direction sectors in the original e,f coordinates."""
    labels = [(0,0),(1,0),(0,1)]
    # Barycentric sample of each order sector by assigning heights 0,1,2.
    vertices = list(product(range(n),repeat=2))
    def plus(x,y):
        return ((x[0]+y[0])%n,(x[1]+y[1])%n)
    def diff(x,y):
        return x[0]-y[0],x[1]-y[1]
    offsets = [(1,0),(0,1),(-1,1)]
    faces = (labels,[(1,1),(0,1),(1,0)])
    E = [(w,plus(w,d),d) for w in vertices for d in offsets]
    F = [([plus(w,d) for d in f],f) for w in vertices for f in faces]
    ranks = [Counter() for _ in F]
    shifts = vertices if n<=5 else [(0,0)]
    for order in permutations(labels):
        ex = order.index((1,0))-order.index((0,0))
        fy = order.index((0,1))-order.index((0,0))
        def projection(d):
            return ex*d[0]+fy*d[1]
        target = [tuple(sorted(range(3),key=lambda i:projection(f[i]))) for _,f in F]
        for u,v in permutations([diff(order[1],order[0]),diff(order[2],order[1])]):
            assert abs(u[0]*v[1]-u[1]*v[0]) == 1
            count_e = [0]*len(E)
            count_f = [0]*len(F)
            count_m = [0]*len(F)
            for x,y in shifts:
                h = {((i*u[0]+j*v[0])%n,(i*u[1]+j*v[1])%n): n*((i+x)%n)+(j+y)%n
                     for i,j in vertices}
                assert len(h) == len(set(h.values())) == n*n
                miss_e = miss_f = miss_m = 0
                for k,(a,b,d) in enumerate(E):
                    if (h[b]-h[a])*projection(d) <= 0:
                        miss_e += 1
                        count_e[k] += 1
                for k,(f,_) in enumerate(F):
                    rank = tuple(sorted(range(3),key=lambda i:h[f[i]]))
                    ranks[k][rank] += 1
                    if target[k]!=rank:
                        miss_f += 1
                        count_f[k] += 1
                    if target[k][1]!=rank[1]:
                        miss_m += 1
                        count_m[k] += 1
                assert (miss_e,miss_f,miss_m) == expected(n)
            if len(shifts)==n*n:
                assert set(count_e)=={n}
                assert set(count_f)=={2*n-1}
                assert set(count_m)=={2*n-2}
    if len(shifts)==n*n:
        assert all(len(c)==6 and set(c.values())=={2*n*n} for c in ranks)
    print("six directions, both choices of leading axis,",len(shifts),
          "translations per choice, n =",n,"counts",*expected(n))


if __name__ == "__main__":
    print("Count order: wrong edges, wrong full rankings, wrong middles.")
    for n in (3,4):
        search(n)
    for n in (3,4,5,6,7,8,9,12,16,31):
        verify(n)
    print("n = 3, 4, 5: equal error rates across individual edges and faces.")
    print("At equal sector weights with random axis choice, every face has six uniform ranks.")
