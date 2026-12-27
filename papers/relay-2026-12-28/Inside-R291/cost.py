"""R291. Charging both devices at chi = pi/15.

Each ordinary forward call to the unknown I versus R(-chi), and each
coherent XOR of the known projector Q on (cos chi, sin chi), costs one.
All other allowances are those of the bare problem. Start on zeros,
use permutations and computational measurements with classical feedback,
and require an exact decision in every trial. No supplied state, no
postselection. The budget is worst case. Freeze any classical random
seed successful for both hypotheses.

Results
-------
* Even with adaptive device choice, at least TEN total calls are needed.
* With at most two Q calls on every path, at least ELEVEN total calls
  are needed. The same lower bound holds for any fixed device schedule.
* A fixed schedule below the bare twelve needs (unknown,Q) = (10,1),
  (9,2) or (8,3). For (10,1) the entire rotated amplitude on the
  four identity labels is forced. Feasibility remains undecided.

The zero-angle path
-------------------
Regard both gates as functions of the angle. At angle zero they are
permutations, so the refined computation follows a single basis path e.
Record earlier measurements and discarded coordinates on spectator
wires. Write u,q for the path's two call counts and D=u+2q.
On any particular refined output path z, strip off powers of cosine.
Writing t=tan(chi), the amplitudes are real integer polynomials with
denominators (1+t^2)^(D_z/2) under rotation and (1+t^2)^q_z under
identity. This follows also from Q-XOR = (R tensor I) C (R^-1 tensor I)
where C is XOR controlled by signal zero. A known reader thus contributes
two signed pairing rotations to the polynomial, though it costs only one.

For the amplitude returning to e, its selected measurement path can be
unrolled coherently with measurements copied by permutations. On all
other outcome flags pad with the same device sequence on unused wires,
since frozen flags preclude a subsequent return to e. This is the bare
return polynomial construction of R290, now of length D for rotation
and 2q for identity. Undo cumulative basis permutations as there.
The bare lower bound rules out a zero return with length <=11 at
pi/15. Hence D>=12 on e in any exact protocol. In particular this
conclusion does not assume that e is typical at the actual angle.

Why nine total calls fail even with adaptive choices
----------------------------------------------------
If the total is <=9, path e has q>=3. Under identity at the actual
angle, each of the first three scheduled reader positions on e has a
substantial probability of still following that classical history.
Before reader number j this probability is at least

    cos^2((j-1) beta),     beta = acos(cos^2 chi),     j=1,2,3.

Indeed on a basis input the real overlap between the actual reader and
its zero-angle permutation is cos^2 chi. Telescope along the zero-angle
reference path using spherical angles and retaining the measured flags.
The basis component alone lower bounds the probability of its history.

Pad the decision tree to nine stages. For a hybrid bound, use identity
up to the differing stage and the rotation hypothesis thereafter.
If the probability of calling the unknown at that stage under the
identity prefix is p, the overlap between neighboring purified hybrids
is 1-(1-cos chi)p, since every common reader block cancels. The angle
is 2 asin(sqrt(p) sin(chi/2)) <= sqrt(p) chi by convexity. The three
reader positions therefore contribute at most 0, sin(beta) chi and
sin(2 beta) chi. The six other positions contribute at most 6 chi.
Their sum is below pi/2, contradicting orthogonal decision records.
For example sin beta <= sqrt(2) chi and sin(2 beta) <= 2 sin beta.

An obstruction using more than the primary return
--------------------------------------------------
Suppose the total is <=11, D_z<=12 and q_z<=4 on every path. We
will show that the path e itself must have ten unknowns and one Q.
This rules out total <=10 with at most two readers on every path.

We have D=12, q>=1, u<=10 on e. The identity return on e is nonzero
at the target by R290, so the rotated amplitude there must vanish.
As in R290 the minimal polynomial of tan(pi/15) is f(t)=F(t^2) with

    F(x)=1-28x+134x^2-92x^3+x^4.

The rotated numerator p_e starts with 1 and has no linear term. Hence
p_e=f(t)(1+b t^2+a t^3+d t^4) for integers a,b,d. The signed pairing
expansion gives |b-28|<=binom(12,2) and |d|<=1. Put x=t^2. Comparing
the squares at both signs of t gives

    F(x)^2 (1+b x+d x^2)^2 <= (1+x)^12.

The three rational points 1/2,6,20 leave only (b,d)=(0,0) or (-1,0).

Now take the entire vector of final refined amplitudes with terminal
measurement and classical path retained. Its derivative at t=0 under
rotation is r=A+B. Here A is the sum of the u signed basis perturbations
from the unknown along e. B is the derivative under identity from the
known readers. Every propagated first-order term is still a signed
basis vector because all subsequent zero-angle operations, even with
feedback, act deterministically and reversibly on the retained records.
In particular ||A||_1<=10. Unitarity or preservation of total norm gives

    ||r||^2 = 12 + 56 - 2b

from the second-order term of p_e(t)/(1+t^2)^6.

Let S be the coordinate support of B. It excludes e. Every coordinate
in S has a nonzero identity amplitude at pi/15. Its identity numerator
has a nonzero derivative, zero constant and degree <=8, so cannot be
divisible by f. Thus each rotated numerator on S must be divisible by
f. Their odd parts collectively have form f(t)t(V+xW) with integer
vectors V,W and V=r restricted to S. Sum their squared amplitudes
with that of e and average over both signs. Dropping the other squares
and using D_z<=12 gives

    ||V+xW||^2 <= ((1+x)^12/F(x)^2 - (1+b x)^2) / x.

At x=1/2 the right side is below 2 for b=0, below 3 for b=-1.
At x=6 it is below 12 for both. The triangle inequality forces
5.5 ||W|| < sqrt(3)+sqrt(12) < 5.5, so W=0 by integrality. Hence
||V||^2 <= 1 or 2 respectively. Outside S we therefore need a squared
integer norm between 67 and 70 from A. But with l1 norm <=10, either
one coordinate has magnitude >=9 and the square sum is >=81, or the
square sum is <=8^2+2^2=68. In the latter case only 68 itself occurs
in that interval, from exactly (8,2), using ten unknown calls.

The remaining (8,2) possibility needs q=1 and u=10. All ten unknown
perturbations were spent outside S. Thus V=B on S. One reader
contributes two distinct signed labels, so ||B||^2=2 and necessarily
b=-1. More explicitly, the two
conjugating rotations send a basis input to different first-order
labels because the intervening controlled XOR flips its pointer on
exactly one of the two signal values. They cannot merge in a reversible
zero-angle continuation with measurement records retained.

Forced output profile in the single-reader case
----------------------------------------------
With at most one Q on every path the identity has four leaves
(including spectators). In a suitable order its numerators are
(1,t,-t,t^2) with denominator 1+x. On these four leaves the rotation
numerators are forced to be

      F(x) (1-x, t, -t, 0).

Indeed all four vanish at the target and thus have factor F. We
already need at least (1-x)^2+2x=1+x^2 in squared quotient norm,
after averaging signs. At x=3 the remaining budget
(1+x)^12/F(x)^2 - 1 - x^2 is only 6/25. This excludes any unaccounted
odd t^3 coefficient on e or the last label, as well as any saving of
a call on either linear label since its squared weight would increase
by a factor >=4. The remaining possible even terms on the noncentral
labels are of form x(g+h x) for integers g,h. At both x=3 and x=4
the remaining budget is smaller than x^2, forcing g+h x=0 at both
values and hence g=h=0. These are necessary identities for all t,
not just at the target.

For a fixed schedule at least eight unknowns are needed by the ordinary
angle bound. The inequalities above then leave just the three eleven-call
possibilities stated at the start. Adaptive schedules can have different
call counts on different histories and are not covered by that last
enumeration. No optimum between 10 and 12 is asserted for them.
"""

from fractions import Fraction
from math import acos, comb, cos, pi, sin, sqrt


def F(x):
    return 1 - 28*x + 134*x**2 - 92*x**3 + x**4


def bound(x, b):
    return ((1+x)**12/F(x)**2 - (1+b*x)**2) / x


def parts(budget, cap):
    yield ()
    for i in range(1, min(budget, cap) + 1):
        for tail in parts(budget-i, i):
            yield (i,) + tail


def main():
    chi = pi/15
    beta = acos(cos(chi)**2)
    ratio = 6 + sin(beta) + sin(2*beta)
    assert ratio < 6 + 3*sqrt(2)*chi < 7.5
    print("Nine total, adaptive upper angle in units of chi %.8f < 7.5" % ratio)
    small, large, other = map(Fraction, ("1/2", 6, 20))
    degree = comb(12, 2)
    allowed = [(b, d) for b in range(28-degree, 29+degree) for d in (-1, 0, 1)
               if all((1+b*x+d*x*x)**2 * F(x)**2 <= (1+x)**12
                      for x in (small, large, other))]
    assert allowed == [(-1, 0), (0, 0)]
    assert (Fraction(11, 2))**2 > 27  # (sqrt(3) + sqrt(12))^2
    for b, _ in allowed:
        assert bound(small, b) < 2-b and bound(large, b) < 12
        norm = 68-2*b
        feasible = [p for p in parts(10, 10)
                    if 0 <= norm-sum(k*k for k in p) <= 1-b]
        assert feasible == [(8, 2)]
        print("b=%d, squared derivative %d, off-support options %s" % (b, norm, feasible))
        for p in feasible:
            u = sum(p)
            assert u == 10 and 12-u == 2
            assert (norm == sum(k*k for k in p) + 2) == (b == -1)
            # One Q reader contributes two noncancelling first-order terms.
            for source in range(4):
                xor = lambda j: j ^ int(j < 2)
                assert xor(source ^ 2) != (xor(source) ^ 2)
    for x in map(Fraction, (3, 4)):
        residual = (1+x)**12/F(x)**2 - 1 - x*x
        assert 0 <= residual < x*x
        if x == 3:
            assert residual == Fraction(6, 25)
    fixed = [(u, q) for u in range(8, 12) for q in range(12-u)
             if u + 2*q > 12 or q > 4 or (u, q) == (10, 1)]
    assert fixed == [(8, 3), (9, 2), (10, 1)]
    print("Fixed schedules below twelve left undecided", fixed)


if __name__ == "__main__":
    main()
