# A recorder that must always give an answer

**Daniel John Murray · Bounded Observer R401 · 30 December 2026 · Written proof**

[Guide](README.md) · [Blank recorder](Main.md) · [Checks](inspection.py) · [Log](inspection.txt)

Remove the recognizable blank requirement. Require instead that the source remain a conserved classical control. For letter $s$ the recorder evolves with its own Hamiltonian $H_s$. Equivalently the total Hamiltonian is block diagonal in the source basis. The initial recorder is uniform on a rank $k$ projector $P$, in dimension $D$. Inspection has fixed projectors $Q_s$ summing to the identity. They need **not** commute with $P$. For a uniform alphabet of size $m$ put $a=k/D$. At a first independent visit in the sense of the main paper, the mean success obeys
$$
 \boxed{\quad \bar p\le\frac{m-a}{m[1+(m-2)a]}.\quad}
$$
At $m=2$ this is $1-a/2$. One clean bit ($a=1/2$) permits at most three correct answers in four on average, even though a chosen visit can be perfect. The bound holds also for a partial answer list if misses are counted as failures, by assigning the missing outcome to any letter.

## A projection inequality

For one letter write $W=I-Q_s$ for failure and $\mathcal P_s$ for energy pinching. Define $u=\mathrm{Tr}(PW)$ and $v=\mathrm{Tr}((I-P)(I-W))$. We claim
$$
 \mathrm{Tr}(W\mathcal P_s(P))\ \ge\ \frac{u^2}{u+v},
$$
where a zero denominator gives zero. Use an energy basis diagonalizing each compression of $P$. Set $A=P+W-I,\ C=P-W$. Direct multiplication gives
$$
 AC+CA=0,\qquad A^2+C^2=I,\qquad A^2+A=PW+WP.
$$
For a basis vector $i$ let $x,y,z$ be the expectations of $A,C,A^2$. In the real inner product obtained by taking real parts, $Ai,Ci$ are orthogonal with squared lengths $z,1-z$. Bessel's inequality, including the endpoints by direct substitution, gives
$$
 (1-z)x^2+zy^2\le z(1-z).
$$
Expand to obtain
$$
 4z\langle P\rangle_i\langle W\rangle_i
 =z((1+x)^2-y^2)\ \ge\ (z+x)^2.
$$
At $z=0$ also $x=0$. Sum using Cauchy–Schwarz, $\sum z=u+v$ and $\sum(z+x)=2u$. The sum of the products after division by $4z$ is bounded above by the failure trace, since any omitted rows are nonnegative. This proves the claim.

Across the letters $\sum u=k(m-1)$ and $\sum v=D-k$. Another Cauchy–Schwarz gives
$$
 1-\bar p\ge\frac{k(m-1)^2}{m[(m-2)k+D]}.
$$

## Attainment

Take $k,D$ divisible by $m$. Split each answer into an occupied part of size $k/m$ and an initially unused part of size $(D-k)/m$. The occupied parts together form $P$. For letter $s$ mix all initially wrong occupied states (rank $u$) with all unused correct states (rank $v$) by the Fourier construction of [the main paper](Main.md). Leave everything else fixed. The wrong mass is exactly $u^2/[k(u+v)]$. Tensoring with a fully mixed $m$ level helper makes any rank fraction eligible while preserving its deficit. A different final detector would be a different task.

## How long can a perfect schedule run?

Keep the conserved control. Allow any initial state with support $P$ of rank $k$. Demand certainty on ticks $1,\ldots,n$ for all letters. Then
$$
 D\ge k[1+n(m-1)],\qquad J\ge\log[1+n(m-1)].
$$
This is different from the blank cost $\log(1+mn)$ with one reader and the source retained. Here is a proof that also covers noncommuting initial and final tests.

For one letter let $U$ be its one step unitary and $V_j=P+UP+\cdots+U^{j-1}P$ the **span** of the indicated subspaces, $V_0=0$. Increments $\Delta_j=\dim V_j-\dim V_{j-1}$ are nonincreasing since $U$ maps each successive quotient onto the next. Also $UV_n\subset Q_s$, whence
$$
 \Delta_{n+1} = k-\dim(P\cap UV_n)\ge k-\dim(P\cap Q_s).
$$
Thus $\dim Q_s\ge\dim V_n\ge k+(n-1)(k-\dim(P\cap Q_s))$. Sum and use orthogonality of the intersections. The entropy inequality follows from the support bound. No claim about continuous availability is implicit.

At equality choose $k$ divisible by $m$ and the same layout as before. There are exactly $n$ unused correct spaces of the size of the initially wrong occupied space per letter. Cycle these $n+1$ spaces by an equally spaced Fourier generator, leaving the initially correct part fixed. This attains both optima, giving scheduled certainty and unscheduled mean $1-(m-1)/[m(n+1)]$ for a uniform preparation. Its return to the starting state exhibits the limitation directly. Arbitrary nonuniform preparations at fixed entropy for the independent visit without a blank remain an open optimization here.
