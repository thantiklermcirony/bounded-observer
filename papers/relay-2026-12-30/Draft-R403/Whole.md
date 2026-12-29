# A finite grid for every minimal pair of clocks

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Written theorem**

[Inference from the terminal record](Mode.md) · [Two-qubit experiment](Spin.md) · [Partial readings](Partial.md) · [Reconstruction](Inverse.md) · [Complete histories](History.md) · [Code](whole.py) · [Results](whole.txt)

Could an experimenter be supplying the continuous memory in [Partial](Partial.md) simply by choosing measurement times from a continuum? Every pair in the stated family admits a finite list of timings on a **single periodic grid**. With complete readings, a finite classical machine can simulate the process exactly. On the very same grid two choices of incomplete reading already exceed every fixed finite classical state count under the information assumptions below.

## 1. Statement

Take two representatives $A,B$ in opposite groups of [Loops](Loops.md), with onset order $d\ge2$. Equivalently, one can establish the hypotheses using the conditional reconstruction in [Inverse](Inverse.md). Use joint projective readings and the genuine Lüders reading of $A$ alone, with the same finite quantum system and fixed Hamiltonian between reads. Use the common time $T$ and the return
$$
 C(t)=\sum_{\ell\in S} w_\ell e^{i\pi\ell t/(2T)},\qquad
 m=\max_{\ell\in S}|\ell|.
$$
Here $S$ has $d+1$ distinct integers of the same parity, symmetric about zero. The weights are positive, rational and sum to one. Indeed the alternating phases at $T$ from section 4 of Inverse give the integer frequencies in these units. Their common parity gives $C(t+2T)=\sigma C(t)$ with $\sigma=(-1)^d$. The weights are proportional to $1/|\prod_{k\in S,\ k\ne\ell}(\ell-k)|$ by the same Vandermonde argument. In particular $d\le m$.

Choose any prime $p>12m+1$. Put
$$
 \Delta=T/p,\qquad h=2\Delta,\qquad t_j=T+jh\quad (0\le j\le d).
$$
One free step lasts $\Delta$. The specified $t_j$ lie in $[T,2T)$ and correspond to integer step counts $p+2j$. The following conclusions use exact probabilities.

1. All adaptive histories of complete readings on the grid can be reproduced with at most $8p$ persistent classical states, with no step count supplied at a read. When all four initial pairs are possible, $8p$ is necessary for odd $d$ and for $d=2$. For larger even $d$ we prove the lower bound $6p$.
2. Two settings $t_0,t_1$ for an intermediate reading of $A$ in a fixed interval of $4p$ steps generate a rotation of infinite order on the remaining column of [Partial](Partial.md). No fixed finite classical state count reproduces the entire family of incomplete-reading histories. Continuous classical variables remain a possible simulation.
3. Among the $d+1$ listed settings one can select $d$ that generate a dense subgroup of the full orthogonal group on the $d$-dimensional space perpendicular to the first axis. Fewer than $d$ reflection normals cannot generate this group.

The classical state model for statement 1 is the one in [Ticks](Ticks.md), with a common stochastic step, a fixed read instrument and no timing side channel. For statement 2 we allow each current instruction and its delay to be known. The same instruction always uses the same stochastic rule. Persistent information across a chosen boundary, including accessible controller memory or any shared seed, counts toward the state limit. No independent record of the earlier settings reaches the suffix.

## 2. The complete record

Store a pair of signs and a phase in $`\{0,\ldots,2p-1\}`$. Advance the phase at every free step. Whenever it wraps to zero multiply both stored signs by $\sigma$. At a read use the transition law of History from this stored pair with delay equal to phase times $\Delta$. Store the observed answer and reset phase to zero. This works because the two individual change means $C(t)$ are multiplied by $\sigma$ after an extra $2T$, whereas the product mean
$$
 J(t)=C(t)^2-C(t-T)C(t+T)
$$
is unchanged. The sign adjustment accounts for any number of wraps. This gives the $8p$ upper bound starting at the first read, including either sign of the return.

For the lower bound write $G_n$ for the four-by-four transition table after $n$ steps. Its four eigenvectors, as functions on the four initial answers $(r,s)$, are $1,r,s,rs$. Their eigenvalues are $1,C(n\Delta),C(n\Delta),J(n\Delta)$. This follows by taking the three change means. For a unit complex number $\zeta$ consider
$$
 \widehat G(\zeta)=\lim_{L\to\infty}\frac1L\sum_{n=0}^{L-1}\zeta^{-n}G_n.
$$
If a classical machine with step matrix $P$ realizes the table, $G_n=V P^n B$ with fixed initial distributions $V$ and reporting probabilities $B$. The rank of $\widehat G(\zeta)$ is at most the dimension of the $\zeta$ eigenspace of $P$. Indeed the corresponding averages for $P$ converge to the projection on this eigenspace. Powers of $P$ are bounded, so all eigenvalues have modulus at most one, those on the unit circle have no nontrivial Jordan block, and the other blocks decay.

On each closed irreducible class an eigenvector for $\zeta$ is determined by its value at one state, as the maximum-modulus argument of Ticks propagates its phase along every edge. Every contributing class uses at least the order of $\zeta$ in states. The transient part contributes no independent eigenvector since the probability of remaining transient tends to zero. Thus the required state count is at least the order of $\zeta$ times the rank of $\widehat G(\zeta)$.

Choose $\ell\in S$ and take $\zeta=e^{i\pi\ell/(2p)}$. There is no aliasing of distinct frequency indices in $[-2m,2m]$ modulo $4p$.

* For odd $d$, all indices are odd, so $\zeta$ has order $4p$. The common coefficient $w_\ell>0$ in the two individual columns gives rank at least two and cost at least $8p$.
* For even $d$, $0\in S$ and some $\ell$ is $2$ modulo $4$ by phase alternation. Choose that index. The order is $2p$. Since $J(t)=C(t)^2-C(t-T)^2$, its coefficient at $\ell$ is twice the convolution weight there, positive from the indices $0,\ell$. The rank is at least three, giving $6p$.
* For $d=2$ the weights at $-m,0,m$ are $1/4,1/2,1/4$, and $m/2$ is odd. The return is $\cos^2(\pi m t/(4T))$. Its effective step divided by $\pi$ is $m/(4p)$ with reduced denominator $2p$. The forbidden-opposite argument of Ticks gives $8p$.

These bounds concern the complete readings of one representative pair with all initial answers possible. They do not charge the numerical precision of either apparatus.

## 3. The polar angle of two reflections

Use the real orbit coordinates $x_t$ from Partial with $x=x_0,\ y=x_T$. Their inner products are $C(t-s)$, so $x,y$ are orthogonal. Concretely one can take coordinates $\sqrt{w_\ell}e^{i\pi\ell t/(2T)}$ in the real space of conjugate-symmetric lists, with the real part of the Hermitian inner product. Use an orthonormal real basis for the reflection matrices. For each $j$ put
$$
 u_j=\frac{x_{t_j}-C(t_j)x}{\sqrt{1-C(t_j)^2}},\qquad
 R_j=I-2u_j u_j^{\mathsf T}\quad\text{on }x^\perp.
$$
We have $u_0=y$. For $1\le j\le d$, $x_{t_j}$ lies outside the plane spanned by $x,y$. Indeed among at least three distinct frequencies two have identical phases at $T$. Once the positive factors $\sqrt{w_\ell}$ are divided out, those two coordinates agree in every vector of this plane. Their phases at $T+jh$ differ because $p$ divides neither $j$ nor the nonzero frequency difference of absolute value at most $2m$. Thus all the denominators are nonzero.

The product $R_1 R_0$ rotates the plane of $y,u_1$ by an angle $\theta$ with
$$
 \cos(\theta/2)=y\cdot u_1=\frac{C(h)}{\sqrt{1-C(T+h)^2}},
 \qquad 0<\theta\le 2m\pi/p.
$$
Indeed $C(h)\ge\cos(m\pi/p)>0$ by averaging the cosines. The strict lower bound on the angle follows from the preceding plane argument. Choose the second basis vector toward the component of $u_1$ perpendicular to $y$, so $R_1 R_0 y$ has coordinates $(\cos\theta,\sin\theta)$.

### Why this rotation never closes

Let $z=e^{i\pi/(6p)}$, a primitive $12p$-th root of unity, and $F(v)=\sum_\ell w_\ell v^\ell$. We have
$$
 C(h)=F(z^6),\qquad C(T+h)=F(iz^6).
$$
Here $F(iv)^2$ has rational coefficients because the exponent sums are all even. Since $z^6=e^{i\pi/p}$ is minus a power of the primitive $p$-th root $\zeta_p=e^{2\pi i/p}$, it follows that $\cos\theta$ belongs to $\mathbb Q(\zeta_p)$.

If $e^{i\theta}$ had finite order $n$, it would satisfy a quadratic over this field. Adjoining it gives the field of roots of unity of order dividing $l=\mathrm{lcm}(p,n)$, by Bézout's identity. By the degree calculation in section 6,
$$
 \varphi(l)/(p-1)\le2 .
$$
Writing $l=p^a b$ with $a\ge1$ and $p$ coprime to $b$, we get $p^{a-1}\varphi(b)\le2$. Thus $a=1$ and $`b\in\{1,2,3,4,6\}`$, giving $n\mid12p$. By the angle bound, $e^{i\theta}=z^r$ for an integer $1\le r\le12m$.

The half-angle identity would then force $z$ to be a root of
$$
 (2+v^r+v^{-r})(1-F(iv^6)^2)-4F(v^6)^2 .
$$
The extreme coefficient at exponent $12m+r$ is $-(-1)^m w_m^2\ne0$. Multiplication by $v^{12m+r}$ gives a nonzero rational polynomial of degree at most $48m$. Yet the degree of $z$ is $\varphi(12p)=4(p-1)>48m$. This contradiction proves $\theta/\pi$ irrational.

## 4. One fixed experiment with its own stopping signal

Begin with a joint read. Condition the measured probabilities on a fixed initial pair, express later signs relative to its outcomes and record every termination, including both types of failure. Each attempt lasts $4T$, so the two measurement axes return exactly for either value of $\sigma$. Read $A$ once at time $t_j$ within the attempt, ignore that outcome and read $A$ again at the end. Success means a change of this last answer relative to the previous endpoint. By section 3 of Partial, success has probability
$$
 p_j=(1-C(t_j)^2)/2
$$
and reflects the second column by $R_j$. On failure the second column is unchanged, since the two plane rotations in the column update are inverse. The longer interval $4T$ simply ensures identical endpoint axes. For $F$ use $j=0$ and for $G$ use $j=1$. Then $p_F=1/2$ and $p_G>0.46$, since $|C(T+h)|\le m\pi/p<\pi/12$ by comparing each phase with its value at $T$.

Use this deterministic rule. Attempt $F$ once. On success attempt $G$ once. If both succeed, begin another round. At the **first failure of either kind**, immediately read $B$ and stop. Every trial contributes its terminal sign. The rule requires no round counter, no random choice of setting and no external stopping coin. A separate recorder may count the completed rounds for analysis, with no feedback to the device. The protocol assumes reliable prescribed steps, readings and a controller that knows the current instruction and previous $A$ answer.

Write $N$ for the number of completed rounds, $D$ for the product of the first and last $B$ outcomes, and $a=p_Fp_G$. Then

```math
 \boxed{\qquad \Pr(N=n)=(1-a)a^n,\qquad
 \mathbb E[{\bf1}_{N=n}D]=a^{n+1}\cos(n\theta) .\qquad} \tag{1}
```

After $n$ completed rounds the second column is $(R_1R_0)^n y$. Failure at $F$ leaves its overlap with $y$ equal to $\cos(n\theta)$. Failure at $G$ follows one successful $F$ and negates that overlap since $R_0 y=-y$. Their respective weights conditional on reaching the round are $1-p_F$ and $p_F(1-p_G)$. Their difference is $a$ because $p_F=1/2$. This proves (1). The trial terminates almost surely. Its expected number of attempts is $(1+p_F)/(1-a)\le2$. The unbounded tail matters in testing exact agreement.

### Why no finite state count fits both terminal statistics

Allow arbitrary classical instrument updates and fresh randomness under the information boundary of section 1. At the start of each round the observed $A$ sign is restored. For a fixed initial pair let $\mu$ denote the initial state distribution and $P$ the substochastic matrix of successful round transitions. Let $b$ be the vector of expected signed terminal products on stopping in the current round, assigning zero to a continuing round. All internal random paths of a round may be included in these quantities. A common device with at most $k$ states at round boundaries must satisfy
$$
 \mu P^n{\bf1}=a^n,\qquad
 \mu P^n b=a^{n+1}\cos(n\theta). \tag{2}
$$
The first equation expresses the probability of reaching round $n$, starting at $n=0$. An accessible record of elapsed rounds would have to be included in the $k$ states. An external clock revealing absolute time across the boundary would change the problem.

Restrict to states reachable from $\mu$ by successful rounds. For each such state $s$ choose $l$ with $`(\mu P^l)_s>0`$. Nonnegativity gives

```math
 (P^n{\bf1})_s\le a^{n+l}/(\mu P^l)_s .
```

Thus $M=P/a$ has uniformly bounded powers. The average of $e^{-in\theta}\mu M^n b$ over $`0\le n<L`$ tends to $a/2$ by (2). Therefore $e^{i\theta}$ must be an eigenvalue of $M$, since otherwise the finite geometric sum divided by $L$ tends to zero.

If $Mv=e^{i\theta}v$, then $M|v|\ge |v|$ entrywise. The increasing sequence $M^n|v|$ has a finite limit $w\ge|v|$ with $Mw=w$. On the states with $w_s>0$ the matrix $M_{st} w_t/w_s$ is stochastic and has eigenvector $v_s/w_s$ of eigenvalue $e^{i\theta}$. From a component of maximum modulus, all positive-probability successors must multiply that component by $e^{i\theta}$. Following successors until a state repeats forces a positive power of $e^{i\theta}$ to be one, contradicting section 3.

For any proposed cap $k$, the exact probabilities of the terminal pairs $(N,D)$ at $n=0,\ldots,k+1$ already suffice. The two sequences on the left of (2) obey the characteristic recurrence of $P$. The targets on the right obey recurrences of degrees one and two respectively. Their differences thus obey monic recurrences of degrees at most $k+1$ and $k+2$, by multiplying recurrence polynomials. The terminal probabilities fix the signed terms and the survival probabilities through these indices. Matching would force agreement for all $n$, which is impossible. The counts larger than the chosen window may be grouped as one additional outcome. No information about the remaining horizon is supplied to the device within the window.

The short **mean** length of this experiment does not guarantee a practical sample size. At $n=k+1$ the survival probability is at most $4^{-(k+1)}$. The [separate stopping experiment](Stop.md) uses retries and a weighted score to give a finite margin against a specified state budget.

## 5. Reaching the whole sphere with finitely many settings

The $d+1$ vectors $x_{T+jh}$ span the orbit space. In the complex coordinates above their columns are a Vandermonde matrix up to nonzero row factors, since $e^{i\pi\ell/p}$ are all distinct. Thus the $u_j$ span $x^\perp$. They all overlap $y$. For $j=0$ this is immediate. For $1\le j\le d$ the numerator of $u_j\cdot y$ is $C(jh)=F(e^{i\pi j/p})$. The argument is a primitive $p$-th or $2p$-th root of unity of degree $p-1>2m$. The nonzero polynomial $v^m F(v)$ has degree $2m$, so the numerator cannot vanish.

Begin with $u_0,u_1$ and extend this independent pair to a basis chosen from the $u_j$. The powers of $R_1 R_0$ are dense in rotations of their plane. Indeed among sufficiently many powers two angles are arbitrarily close modulo $2\pi$, and the nonzero difference and its multiples approximate every angle. Suppose the closure now contains every rotation on the current subspace $V$, acting trivially on its perpendicular complement. Each next basis normal $u$ lies outside $V$ and has nonzero projection onto $V$ through $y$. Conjugation by $R_u$ gives all rotations on $R_u V$. These spaces intersect in the hyperplane $V\cap u^\perp$. Rotations in the two spaces generate all rotations on their sum in the closure, by the plane-generator argument of [Partial, section 6](Partial.md). Induction gives all rotations on $x^\perp$. One reflection supplies the other determinant sign. Fewer than $d$ normals leave a nonzero common perpendicular vector fixed.

Every finite reflection word can occur with positive probability. With an even number of successful reflections the first column returns to its initial value. The attainable second columns under that condition are dense in the unit sphere of $x^\perp$. They are distinguishable in principle, since the available $B$ axes on this grid span the same orbit space by the Vandermonde argument. This conclusion concerns resolutions of the measured process. The integer $d$ is an orbit dimension minus one, with no inferred number of spatial dimensions.

## 6. Degree fact used in the proof

For completeness, the degree over the rationals of a primitive $l$-th root is $\varphi(l)$, the count of residues coprime to $l$. Here is the elementary polynomial argument. A monic rational factor of a monic integer polynomial has integer coefficients. To see the factorization claim, clear the denominators in both monic factors and divide out coefficient gcds, obtaining primitive integer polynomials. Their product is primitive since modulo any prime the two factors are nonzero and the polynomial ring has no zero divisors. Comparing contents with the original monic polynomial gives leading coefficients of absolute value one.

Let $\xi$ be primitive and $f$ its monic irreducible factor in $X^l-1$. For a prime $b$ not dividing $l$, suppose $\xi^b$ belonged to a distinct monic irreducible factor $g$. Then $f(X)$ divides $g(X^b)$. Modulo $b$ this last polynomial is $g(X)^b$. Thus the reductions of $f,g$ have a common nonconstant factor, since their degrees survive reduction. Their product divides $X^l-1$, which has no repeated factor modulo $b$ by its derivative. This contradiction shows $\xi^b$ is also a root of $f$. Repeating for the prime factors of each exponent coprime to $l$ gives all primitive roots. No root of $f$ can have smaller order since then $f$ would divide a smaller $X^j-1$. This proves the degree formula. Counting allowed residues by excluding prime multiples gives $\varphi(l)=l\prod_{b\mid l,\ b\ {\rm prime}}(1-1/b)$.

The [checks](whole.py) cover uniform and uneven spectra, the classical phase update, the polynomial degree obstruction, the rotation and the terminal probabilities. These are synthetic calculations and a written proof. A continuous classical state remains a simulator, and the physical origin of the fixed timing and reading operations remains an assumption.
