"""Exact checks for the centred square torus. Python standard library only."""
from collections import Counter

# Coordinates use grid spacing 2. The rays run counterclockwise from east.
RAYS = ((2, 0), (1, 1), (0, 2), (-1, 1),
        (-2, 0), (-1, -1), (0, -2), (1, -1))
SPOKES = RAYS[1::2]


def shift(v, step, n):
    return tuple((x+d) % (2*n) for x, d in zip(v, step))


def star(v, n):
    for step in (SPOKES if v[0] % 2 else RAYS):
        yield shift(v, step, n), step


def radius(v):
    # Exact coefficient pair a + b sqrt(2).
    return (-1, 1) if v[0] % 2 else (1, 0)


def label(v, w, step, n, mask):
    dx, dy = step
    if dy == 0:
        return 1 if dx > 0 else -1
    if dx == 0:
        return 0
    x, y = v if v[0] % 2 else w
    choice = (mask >> ((x//2)*n + y//2)) & 1
    if (dx*dy > 0) == choice:
        return 1 if dx > 0 else -1
    return 0


def check(n, mask):
    marks, angles, incidence = {}, Counter(), Counter()
    centres = [(2*i+1, 2*j+1) for i in range(n) for j in range(n)]
    corners = [(x-1, y-1) for x, y in centres]
    for v in centres+corners:
        cycle = []
        for w, step in star(v, n):
            dx, dy = step
            a, b = (sum(z) for z in zip(radius(v), radius(w)))
            # Square of the sum of radii equals squared geometric length.
            assert (a*a+2*b*b, 2*a*b) == (dx*dx+dy*dy, 0)
            mark = label(v, w, step, n, mask)
            assert (v,w) not in marks and (not mark or mark*dx > 0)
            marks[v,w] = mark
            cycle.append(mark)
        changes = [x for x,y in zip(cycle,cycle[1:]+cycle[:1]) if x != y]
        # 0 means S. The two T sectors have opposite local time directions.
        assert len(changes) == 4 and changes.count(0) == 2
        assert sorted(changes) == [-1,0,0,1]
        assert all(x*y != -1 for x,y in zip(cycle,cycle[1:]+cycle[:1]))
    assert len(marks) == 12*n*n
    assert all(marks[w,v] == -z for (v,w),z in marks.items())

    for u in centres:
        two_s = 0
        for d, e in zip(SPOKES, SPOKES[1:]+SPOKES[:1]):
            v, w = shift(u,d,n), shift(u,e,n)
            # Equal orthogonal radii from the centre give angles 2,1,1 in pi/4.
            assert sum(x*y for x,y in zip(d,e)) == 0
            assert sum(x*x for x in d) == sum(x*x for x in e) == 2
            angles.update({u:2, v:1, w:1})
            sides = ((u,v),(v,w),(w,u))
            incidence.update(sides)
            num_s = sum(marks[side] == 0 for side in sides)
            assert num_s in (1,2)
            two_s += num_s == 2
        assert two_s == 2
    assert incidence == Counter(marks.keys())  # once per directed edge
    assert all(angles[v] == 8 for v in centres+corners)

    def degree(v):
        return sum(marks[v,w] == 0 for w,_ in star(v,n))

    assert all(degree(v) == 2 for v in centres)
    degrees = Counter(map(degree, corners))
    assert set(degrees) <= set(range(2,7))
    assert sum(k*f for k,f in degrees.items()) == 4*n*n
    assert degrees[2] < n*n  # the all-degree-two spatial condition fails
    # Positive x is local. Every periodic horizontal row is a directed T loop.
    assert all(marks[v,shift(v,(2,0),n)] == 1 for v in corners)
    return degrees


def balls(v, n, limit):
    seen = front = {v}
    yield 1
    for _ in range(limit):
        front = {w for u in front for w,_ in star(u,n)} - seen
        seen = seen | front
        yield len(seen)


def main():
    n = 3
    total = 1 << (n*n)
    counts = Counter()
    for mask in range(total):
        counts.update(check(n, mask))
    print("3x3 torus, all", total, "independent diagonal patterns passed")
    print("per pattern: 18 vertices, 54 edges, 36 mixed faces, 18 two-S faces")
    print("every vertex: 4 cyclic changes, separate T+ and T- sectors, angle 8*pi/4")
    print("S degrees over all patterns: centres", {2:n*n*total}, "corners", dict(sorted(counts.items())))
    print("all-degree-two S condition: 0 patterns; strict global time fails on horizontal T loops")
    n, limit = 128, 30
    corner = list(balls((0,0), n, limit))
    centre = list(balls((1,1), n, limit))
    print("128x128 uncoloured graph, closed balls by breadth-first search")
    print("r  corner  centre  1+3r(r+1)  corner-minus-ref  centre-minus-ref")
    for r, (a,b) in enumerate(zip(corner,centre)):
        ref = 1+3*r*(r+1)
        assert a == 1+4*r*(r+1)
        assert b == a-4*(r>0)
        assert (a == ref) == (b == ref) == (r == 0)
        print(r,a,b,ref,a-ref,b-ref)


if __name__ == "__main__":
    main()
