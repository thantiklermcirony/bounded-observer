# How far from uniform must an observer be?

**Daniel John Murray · The Bounded Observer · R243 · Entropy, phase and a finite construction**

[Guide](README.md) · [The return law](Observer.md) · [Calculations](observer.py) · [Output](observer.txt) · [Formal steps](Record.lean)

An early pulse changes what a later observer reads. How much structure must already exist in the state for that change to be visible? We can answer precisely for a finite reversible experiment with a common readout.

Use the dimension $d>0$ from the exchange law. Allow one density matrix $\rho$ and unitary drives $U_k$, with a single probe $V$ having operator norm at most one. The drive changes the state to $`\rho_k=U_k\rho U_k^*`$. Define the entropy deficit, sometimes called negentropy relative to uniform weighting, in nats by

$$
 {\cal N}=\log d-S(\rho),\qquad S(\rho)=-{\rm Tr}(\rho\log\rho).
$$

This is a state resource in the specified representation. It is unchanged by the drives. It is not the energy dissipated by the experiment. A larger device, an external clock or an unmodeled control can contain other resources. No assumption that the universe maximizes this quantity is needed.

## 1 · An exact answer on a finite grid of phases

Choose $N\ge2$ phase settings $\phi_k=2\pi k/N$, $`0\le k<N`$. They may come from the calibration $\phi=t\Gamma$ of [Pulse](Pulse.md). Define a real score from the data,

$$
 r=\frac1N\sum_k \mathrm{Re}\big[e^{-i\phi_k}{\rm Tr}(\rho_k V)\big].
$$

For a visible circle in phase with the reference, $r$ is its radius. For a distorted response the formula itself is the score. Choose the common phase reference before testing. For $0\le r\le1$,

```math
 \boxed{\mathcal N\ \ge J_N(r)=
 \sup_{t\ge0}\left\{tr-\log Z_N(t)\right\},\qquad
 Z_N(t)=\frac1N\sum_{k=0}^{N-1}\exp(t\cos\phi_k).}
```

Here $t$ is a free variational parameter. The bound is **attainable** in dimension $N$, also with a unitary probe and the correct response at every setting. There is no assumption that the drives form a group for the lower bound.

### Proof

For Hermitian $H$ write $`Z(H)={\rm Tr}\,e^{tH}/d`$. The Gibbs inequality gives

$$
 {\cal N}\ge t{\rm Tr}(\rho H)-\log Z(H).
$$

To see this, diagonalize $H$. The diagonal entries $p_i$ of $\rho$ are doubly stochastic averages of its eigenvalues, so concavity of $-x\log x$ gives $S(\rho)\le-\sum p_i\log p_i$. Apply $p-q\le p(\log p-\log q)$ with the zero convention and $q_i=e^{tH_i}/\sum e^{tH_j}$. This scalar argument is formalized in **gibbs_tangent** and **spectral_bound**.

First take $V$ unitary. Use $H_k=\mathrm{Re}(e^{-i\phi_k}V)$ and the state $\rho_k$. For an eigenphase $\theta$ of $V$ the average of $e^{t\cos(\theta-\phi_k)}$ over $k$ is at most $Z_N(t)$. To prove this, expand $e^{(t/2)e^{ix}}e^{(t/2)e^{-ix}}$. All Fourier coefficients are nonnegative. Averaging retains just frequencies divisible by $N$, whose real sum is largest at zero. Interchanging the absolutely convergent sums is legitimate. Thus the mean of $Z(H_k)$ is at most $Z_N(t)$. Concavity of the logarithm proves the result. The general aggregation step is **aggregate_cost**.

For a contraction $V$ take a singular value decomposition. Every diagonal singular value in $[0,1]$ is a mean of signs, so $V$ is a convex combination of unitaries. The score is linear. Some unitary scores at least as well and the same bound applies.

For attainment take $V$ diagonal with phases $\phi_j$, a diagonal preparation $p_j=e^{t\cos\phi_j}/(N Z_N(t))$ and the drive shifting $j$ forward by $k$ modulo $N$. The expectation is $e^{i\phi_k}Z_N'(t)/Z_N(t)$ by symmetry. The logarithmic derivative increases strictly from zero to one, since its derivative is a nonzero variance at finite $t$. It therefore hits any interior target. The state has exactly the deficit in the box. Uniform and pure preparations give the endpoints. This construction also realizes the central phases at these discrete settings.

A bound $\epsilon$ on the complex error per setting costs at most $\epsilon$ in the score. Use the measured lower score clipped at zero. An additional phase calibration error of at most $\delta$ radians per setting costs at most $\delta$ because the outputs have magnitude at most one. A full set of strengths might be unavailable in a linear experiment. Do not fill missing angles with predicted data.

## 2 · A continuous scan

For a uniformly weighted full circle of drives, the same proof gives

```math
 {\cal N}\ge J_\infty(r)=\sup_{t\ge0}\{tr-\log I_0(t)\},\qquad
 I_0(t)=\frac{1}{2\pi}\int_0^{2\pi}e^{t\cos x}\,dx .
```

This is the circular Gibbs distribution. Related treatments include [Hall on the entropy of phase estimation](https://arxiv.org/abs/1804.01343) and [the use of circular moments in Bayesian phase estimation](https://doi.org/10.1103/PhysRevResearch.6.013221). The question here is the minimum departure from the unweighted exchange trace for the specified observable. The calculations do not establish priority for the underlying entropy inequalities.

For $`0<r<1`$ this is a strict lower bound in every finite dimension, even without a group law for the drives. For a unitary probe, equality in Jensen's inequality would require $Z(H_\phi)$ constant in $\phi$ at the positive optimizer. Since all Fourier coefficients of $e^{t\cos x}$ are positive, the empirical eigenphase measure would have every nonconstant Fourier moment zero. This is impossible for a finite list. For example the mean square of the nonnegative-frequency moments through order $M$ tends, by the geometric series, to the sum of squares of the distinct point masses as $M$ increases. The unitary reduction gives the strict bound also for contractions.

The infimum is nevertheless exact, including for the **whole visible circle**. Section 3 constructs a sequence with this property.

## 3 · A finite size correction for a common generator

Suppose $U(\theta)=\exp(-i\theta G)$ and the response is exactly $r e^{i\theta}$ over an open interval. The equality extends as an identity of finite exponential sums. Alternatively suppose the drive is periodic up to a scalar over $2\pi$ and only its first Fourier score $r$ is requested. Under either condition the relevant part of $V$ is

$$
 T=\sum_j P_{j+1} V P_j,\qquad r=\mathrm{Re}{\rm Tr}(\rho T),
$$

where $P_j$ projects onto the eigenvalue $j$ of $G$, missing grades are zero and the sum includes all present real grades. For a nonperiodic drive with exact equality, take a long mean after multiplying by $e^{-i\theta}$. For a periodic drive the differences are integers and one period suffices. Approximate equality on a short interval does **not** justify analytic continuation of measured data.

Let $`H=(T+T^*)/2`$ and let $A_d$ denote the adjacency matrix of the path of $d$ sites divided by two. Then

```math
 {\rm Tr}\,\exp(tH)\le{\rm Tr}\,\exp(t A_d),\qquad
 Z_d^{\rm path}(t)=\frac1d\sum_{j=1}^{d}\exp[t\cos(\pi j/(d+1))].
```

Here is a proof that also allows degenerate grades. Expand each trace of a power as a sum over walks with steps $+1,-1$. Only returning walks contribute. For one fixed step pattern, let $w$ be the maximum partial sum minus the minimum, including the zero start. Starting at grade $j$, the product of blocks has norm at most one and rank at most the smallest grade multiplicity visited. Its trace in absolute value is bounded by this rank. Sum these minima over $j$. At each integer height $k\ge1$, keep grades of multiplicity at least $k$, and split them into consecutive runs with step one. A run of length $n$ contributes $\max(n-w,0)$ starts. All lengths over all heights sum to $d$. Thus the sum of minima is at most $\max(d-w,0)$, exactly the count for the ordinary path. Include the factor $2^{-m}$ at power $m$ and sum the exponential series. The sine eigenvectors of the path give the displayed partition function.

Consequently

```math
 \boxed{{\cal N}\ge J_d^{\rm path}(r)=\sup_{t\ge0}\{tr-\log Z_d^{\rm path}(t)\}.}
```

Taking $t$ large gives $r\le\cos(\pi/(d+1))$. The cosine ceiling is also an instance of the [Haagerup–de la Harpe numerical radius theorem](https://access.archive-ouverte.unige.ch/access/metadata/2e3d55fc-f7d2-42af-95ae-6c06df864dbb/download#page=4) for nilpotent contractions. The walk comparison here keeps the whole exponential sum for the graded operator. The bound is sharp for a first harmonic or a contraction readout. A unitary with the **entire** visible circle obeys the stricter polygon bound in [Observer §4](Observer.md).

For the path construction use $G=\mathrm{diag}(0,\ldots,d-1)$ and the state $`\rho_t=e^{t A_d}/{\rm Tr}\,e^{t A_d}`$. Choose $V$ to shift each basis vector to the next, discarding the last. This contraction gives exactly $r e^{i\theta}$ at the entropy bound. Closing the shift cyclically makes it unitary but adds a wrap harmonic of frequency $-(d-1)$. Its first harmonic score remains exact for $d\ge2$.

For a unitary with the entire curve use **two** path copies, take the same state in each with equal classical weights, and send the last site in each copy to the first of the other copy. The wrap now has zero expectation because the state has no cross-copy coherence. Repeat $G$ on both copies. The expectation is exactly $r e^{i\theta}$ and the entropy deficit in dimension $2d$ is still $J_d^{\rm path}(r)$. This gives an upper bound at fixed even dimension, without claiming optimality there. At fixed $r<1$ the partition functions and derivatives converge by Riemann sums. The optimizing parameter converges by strict increase and bracketing the limiting derivative. This proves the infimum in §2.

## 4 · Exact cost when the observer also sees the loop

We can close the finite-dimensional optimization for a stronger experiment. Take $d\ge2$, $V$ unitary, $U(\theta)=e^{-i\theta G}$ on the same record, $`V_\theta=U(\theta)^*VU(\theta)`$, and $`\mathrm{Tr}\,\rho V=r\ge0`$. Require that the **prepared observer** sees the full loop,

```math
 \mathrm{Tr}(\rho V_\theta V^*)=e^{i\theta}
```

on an open interval. Then the ordinary visible circle follows too. In this experiment the exact minimum in dimension $d$ is

```math
 \boxed{{\cal N}_{\min}=\log\frac{d}{d-1}+J_{d-1}^{\rm path}(r),
 \qquad 0\le r\le\cos(\pi/d).}
```

For $d=2$ interpret the one-site path at $r=0$ as cost zero before adding the first logarithm. The displayed minimum includes an empty direction in the record. That vacancy is needed even at zero ordinary visibility.

**Proof of necessity.** A convex average of unitary expectations can have modulus one only if each positive-weight eigenvector $x$ of $\rho$ has $`V_\theta V^*x=e^{i\theta}x`$. This follows by expanding the squared distance. Taking adjoints on that eigenspace gives $`V_\theta^*x=e^{-i\theta}V^*x`$, and therefore the visible circle. The exact finite exponential identities extend to all real strengths.

Pick one unit vector $e$ of lowest generator eigenvalue and $P={\bf1}-|e\rangle\langle e|$. The upward first harmonic $T$ of §3 satisfies $PT=T$. The coefficient at frequency one of the loop gives $`TV^*x=x`$. Hence every occupied vector lies in $P$. Even when the lowest eigenvalue is degenerate we may discard at least one dimension. The projection commutes with $G$. Thus $PTP$ is a graded contraction on $d-1$ sites with exactly the observed first harmonic score $r$ in the state $\rho$. Apply §3 to this space. The entropy relative to the full trace has the additional cost $\log d-\log(d-1)$.

**Attainment.** Take the cyclic shift and generator of [Observer §3](Observer.md) but leave $|0\rangle$ empty. On sites $1,\ldots,d-1$ take the Gibbs state of the path of length $d-1$. Every occupied vector sees the loop phase exactly, the visible radius is the path mean and the entropy is precisely the claimed optimum. This works for the entire curve, including the endpoint by taking the top sine eigenvector. The state need not be pure. The unweighted loop still fails as required by the exchange law.

### A robust certificate from a finite set of readings

For an arbitrary sampled drive, an extra assumption is needed to isolate frequency one. Suppose the generator gaps are integers of magnitude at most $K$. An equally spaced grid of $N>K+1$ strengths in phase units recovers both first harmonics exactly. The strict inequality prevents a negative frequency from aliasing into $+1$. Without such a bound the example in [Observer §3](Observer.md) can fool an entire grid.

Let the measured real first harmonic of the loop be at least $1-\epsilon$, and the ordinary score be at least $r$, including conservative errors. Then

```math
 1-\epsilon\le \mathrm{Re}{\rm Tr}(\rho TV^*)\le
 \sqrt{{\rm Tr}(\rho P)}.
```

Use Cauchy–Schwarz in the state inner product with $PT=T$ and $`\|T\|\le1`$. Thus the population $w$ in the omitted direction satisfies $`w\le e_*=2\epsilon-\epsilon^2`$ for $0\le\epsilon<1$. The off-diagonal contribution $\mathrm{Tr}(\rho PT({\bf1}-P))$ has absolute value at most $\sqrt{w(1-w)}$ by the same argument. If $`e_*\le1/2`$, the normalized compressed state has score at least $`r_*=\max(0,r-\sqrt{e_*})`$ when this number is positive. If the raw lower bound is negative, use the trivial nonnegative cost instead.

Dropping coherence between the two subspaces increases entropy, since this is an average of the identity and a sign flip. Its resulting entropy is $H_2(w)+(1-w)S(P\rho P/(1-w))$, where $H_2$ uses natural logarithms. It follows that

```math
 \boxed{{\cal N}\ge
 \log\frac{d}{d-1}-H_2(e_*)+(1-e_*)J_{d-1}^{\rm path}(r_*).}
```

This certificate converges to the exact bound as $\epsilon$ decreases to zero for fixed interior score. A larger independent lower bound from §§1–3 should of course be kept. [The numerical checks](observer.txt) include deliberately filled vacancies, high and low visibility and a grid that aliases the exceptional term.

### Example

A circle of radius 0.9 requires at least seven dimensions for a unitary probe. At that smallest size, the extra requirement of an exactly visible loop fixes a minimum of **2.77383 bits** of entropy deficit. The same seven-state record can still fail a whole-trace test by $2/7$. In contrast, the infimum for the visible circle alone over unrestricted finite sizes is about 1.72590 bits.

## 5 · What is actually identified

The detectable resource depends on how the pulse is read. A uniform circle test, a finite menu and an exact one-parameter drive are different requests. The formulas make those choices explicit. The state preparation, measurement model, entropy convention and chosen algebra matter. A response curve alone cannot identify the microscopic law of a universe. It can bound the resources of a reversible observer claiming to reproduce it.

[Independent numerical checks](observer.txt) · [What the compiler checks](Checks.md)
