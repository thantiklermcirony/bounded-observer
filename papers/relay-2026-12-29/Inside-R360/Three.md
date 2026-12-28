# When a third question changes the price

**R360 · Review draft · Written proof with exact scalar checks**

Take three possible binary questions per side after the last contact. The signs each have zero mean and the correlation matrix is $C=q I_3$. The devices must meet the [late protocol](Late.md), including payment for shared preparation. Any two rows can be realized at $\theta_0=\tfrac12\arcsin q$. Can a single preparation answer all three at that price?

**At $q=7/10$, every finite apparatus needs more than $\arccos(12/13)$ radians.** The two-row price is about 0.38770. The excluded interval reaches 0.39479, independently of how many auxiliary levels are available. The exact three-row minimum remains open.

The stronger [projection argument](Plane.md) and [three-level construction](Qutrit.md) narrow this interval substantially. The simpler argument below also gives an explicit test for matrices near the target.

## 1. A quantitative restriction on the third direction

Assume $\theta\le\arccos c_0$ with $c_0=12/13$, $t_0=5/13$, $k_0=2c_0t_0=120/169$ and $g=c_0^2-t_0^2$. Use the pure dilation, involutions and common Schmidt basis of [Late](Late.md). Write $s_0=c\ge c_0$, $s_1=b$ and $s_i$ in decreasing order. Put $t^2=1-c^2$. Either side may have extra unused levels.

For each local observable $A$, its real Gram vector has squared length $F=\mathrm{tr}(RARA)$, $R=\mathrm{diag}(s_i)$. The other side's corresponding vector has squared length at most $k_0$. The diagonal correlation forces

$$q^2/k_0\le F\le k_0.$$

Write $a=|A_{00}|$. Since $c^2>1/2$ and the mean is zero, $a<1$. Normalize the part of $A|0\rangle$ perpendicular to $|0\rangle$ to a vector $u$. Put $r^2=\sum_{i>0}s_i^2|u_i|^2$. Then $0\le r\le b\le t$. The compression of $A$ to the residual space sends $u$ to $-A_{00}u$ by $A^2=I$. On the orthogonal complement its norm is at most one. Taking the weighted trace gives

$$a(c^2-r^2)\le t^2-r^2.$$

On the other hand

$$1-F=\tfrac12\sum_{ij}(s_i-s_j)^2|A_{ij}|^2
\ge (1-a^2)(c-r)^2.$$

Keep only terms touching index zero and use $\sum_{i>0}s_i|u_i|^2\le r$. Since $a^2\le a$, the two inequalities give

$$(c^2-t^2)(c-r)\le (1-F)(c+r).$$

This scalar implication is checked in [Late.lean](Late.lean). Set $`L=1-q^2/k_0<g`$. Rearranging shows that, for every question,

$$r\ge r_0=c_0\frac{g-L}{g+L}.$$

Consequently $b\ge r_0$. All Schmidt weights after the largest two sum to at most $\Delta=t_0^2-r_0^2$, where weight means squared amplitude. Also $a\le\Delta/g$. From $r_0^2\le r^2\le t_0^2|u_1|^2+\Delta(1-|u_1|^2)$ one obtains $|u_1|^2\ge 1-\Delta/r_0^2$.

## 2. The shared plane

Project every weighted Hermitian Gram vector onto the same two real coordinates of the complex off-diagonal entry $(0,1)$ and its conjugate. Transposition on the right preserves the plane. The squared projected length is at least

$$P=2c_0r_0(1-(\Delta/g)^2)(1-\Delta/r_0^2).$$

Both factors in parentheses are positive. After multiplication by $2c_0r_0$ this gives $P>0.5635$. The contributions to $C$ from this plane form a matrix of rank at most two. The remainder has operator norm at most the product of the Frobenius norms of the two lists of residual vectors, at most $3(k_0-P)<0.440$. Evaluate on a unit right null vector of the plane contribution. The required norm there is $q=0.7$, a contradiction. The [calculation](late.py) checks all rational inequalities exactly.

The argument is robust to small changes in correlations at zero bias. If each matching correlation is at least $`q_*`$, compute $L,r_0,\Delta,P$ with $`q_*`$. If the same positivity conditions hold and the least singular value of the actual matrix exceeds $3(k_0-P)$, the exclusion still follows. Errors in the means need a separate estimate.

## 3. An upper bound

Use four labelled levels per side with Schmidt amplitudes $(c,r,r,r)$, $c^2+3r^2=1$. Each question permutes these four labels by exclusive OR with one of the three nonzero two-bit strings. Each permutation is a Hermitian sign with zero diagonal. Different permutations have disjoint support. Equal ones give $2cr+2r^2=q$. Thus

$$r^2=\frac{1+q-\sqrt{1+2q-3q^2}}8,\qquad \theta=\arccos\sqrt{1-3r^2}.$$

A single rotation from the leading product direction suffices. These three permutations commute. The example measures the cost of preparing several correlations under the stated resource accounting. A third question here establishes neither three spatial dimensions nor a violation of a Bell inequality.
