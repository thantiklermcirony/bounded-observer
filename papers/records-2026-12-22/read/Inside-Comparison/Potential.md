[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Comparison/Potential.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How a finite observer recovers the October potential

**Bounded Observer research programme · Daniel John Murray · 22 December 2026**  
[Guide](README.md) · [Single Lean statement](../../collection/Inside-Comparison/Convergence.lean) · [History proof](../../collection/Inside-Comparison/Flow.lean) · [Numerical checks](../../collection/Inside-Comparison/potential.txt) · [Earlier manuscripts](../Collective/Sources.md)

**Result.** A symmetric two-arm reader supplies a number $v$ that can be measured by recombining its arms. A fixed reading protocol gives a probability for each possible history. The same law is forced in reverse if the observer has just two possible updates of prescribed size and its current forecast equals its expected next forecast given the whole history. A weak-measurement limit yields the potential on page 50 of the October manuscript. The Gaussian law previously used in [the earlier derivation](../Collective/Negentropy.md) now follows from discrete readings.

The argument distinguishes three things that can all give hyperbolic functions. They are accumulating evidence, selecting a measurement and physically relaxing a chain. Each has its own clock.

## 1. A physical source of the update

Take two nonzero exchange laws satisfying the [earlier hypotheses](../../collection/Inside-Cycles/Cycle.lean). They give positive integers $n,m$. For the physical comparison take $`2\le n<m`$. A neutral source of each size supplies scalar response $1/n$ or $1/m$ on the specified preparation space. This uses singlet tests, swaps and neutral preparations. The two sizes are inputs through the laws. Their actual values in nature remain unselected.

Use a blank space, two isomorphic answer spaces, the same self-adjoint transport $A$ on each, blank operator $B=B^\dagger$ and the same link $J$ from blank into each arm. The [full operator](../../collection/Inside-Comparison/Physical.lean) couples to the two sources by the exchange observables. On the prepared source space it preserves the source and reduces to

```math
L=\begin{pmatrix}B&J^\dagger/n&J^\dagger/m\\J/n&A&0\\J/m&0&A\end{pmatrix}.
```

For $T=(0,nI,-mI)$, $TL=AT$. Consequently $Te^{zL}=e^{zA}T$ for any complex $z$. With blank input the two output matrices satisfy $nL_+=mL_-$ for all times, including all transport and spectator coordinates. This is the content of [Arms](../../collection/Inside-Comparison/Arms.lean), [Factor](../../collection/Inside-Comparison/Factor.lean) and the combined [bench statement](../../collection/Inside-Comparison/Convergence.lean). The algebra is valid even at a return to blank. To read probabilities, require positive ready weight, unitary time evolution and the squared-amplitude probability rule.

Conditional on readiness, the two labels are in the normalized state $(m,n)/\sqrt{n^2+m^2}$. Swapping the sources gives $(n,m)/\sqrt{n^2+m^2}$. Put

```math
\ell=\log(m/n),\quad p=\frac{m^2}{m^2+n^2},\quad
\delta=2p-1=\tanh\ell,\quad
v=\frac{2mn}{m^2+n^2}=\mathrm{sech}\,\ell,\quad D=\frac{1-v}{2}.
```

Here $D$ is the probability of the **difference** port in a separate coherent test. The sum and difference components are the same in magnitude for the two orientations, with opposite difference signs. Losing the phase to an outside record can destroy this inference. The [controls](Control.md) give explicit imitations and ways to reject some of them.

The circle $\delta^2+v^2=1$ comes from normalized amplitudes. Multiplying ratios adds $\ell$, which composes biases by $(u+w)/(1+uw)$. This gives an exact sense in which ordinary linear addition fails. For $n=3,m=4$ a single positive reading gives $7/25$. Two give $175/337$, about $0.5193$, versus $0.56$ by linear addition. Opposite readings cancel. No spatial geometry has been inferred.

## 2. Recover the law backwards from the observer

Let $s=\pm1$ be a recorded sign. Fix a fair initial forecast $z_0=0$. The two allowed updates are

$$
z_s=\frac{z+s\delta}{1+s\delta z}.
$$

Require **conditional consistency** at every history $h$. The probability-weighted mean of the next forecast equals the present one. A posterior mean of a fixed sign has this property by conditional expectation. This requirement alone does not fix the size or type of the two possible moves.

For $0<\delta<1$ the children of every finite history are distinct. The two equations for their probabilities have just one solution,

$$
q_h=P(+\mid h)=\frac{z-z_-}{z_+-z_-}=\frac{1+\delta z}{2}.
$$

With $k$ signs, $j$ positive and $S=2j-k$, the forecast is $z=\tanh(\ell S)$. Factoring the two update probabilities as $`\cosh[\ell(S+s)]/[2\cosh\ell\,\cosh(\ell S)]`$ telescopes. **Each individual history** therefore has weight

$$
P(h)=\frac{\cosh(\ell S)}{(2\cosh\ell)^k}
=\frac{p^j(1-p)^{k-j}+(1-p)^jp^{k-j}}{2}.
$$

[Flow.forced](../../collection/Inside-Comparison/Flow.lean) proves uniqueness by induction on histories, without having to divide by the probability of reaching a particular node. It uses positive weights $x=m^2,y=n^2$, unnormalized products $x^j y^{k-j}$ and their swaps. The forecast in the file is $(1+z)/2$. [Flow.counts](../../collection/Inside-Comparison/Flow.lean) multiplies the common path weight by the number of orderings. When $m=n$ both children coincide and consistency cannot determine their probabilities. A continuous interval of possible updates also destroys the two-equation uniqueness argument.

**Two readings of the same law.** Choose a fair hidden orientation once per block. Prepare a fresh blank each time, keep the same orientation and count independent ready labels conditional on it. This realizes exactly the displayed distribution. Shared timing variation can change the number ready, provided the selected population remains balanced and the matched product preparation survives. Alternatively generate signs directly with $q_h$. These two mechanisms agree on every sign history. Neither the histogram nor the entire sequence identifies the mechanism. The hyperbolic walk and mixture have direct precedent in [Montero, Eqs. 16–20](https://arxiv.org/pdf/1905.04987#page=6).

A passive repeat read of the same register is a copy. Rerandomizing the orientation independently before every fresh reading produces a fair binomial count instead. Both ways of changing the protocol invalidate the proposed fixed update as a model of new information about one target.

## 3. The invariant shared with the chain

For a binary forecast define $R=\sqrt{1-z^2}$. It is the conditional standard deviation of the hidden sign in the fixed-orientation interpretation. Direct multiplication gives

$$
\boxed{P(h)R(h)=(v/2)^k,\qquad \mathbb E R_k=v^k.}
$$

The per-path equality and $z^2+R^2=1$ are in [Flow.lean](../../collection/Inside-Comparison/Flow.lean). Summing over the $2^k$ histories gives the second equality. This is a mean standard deviation. Squaring the mean does not generally give the mean variance.

The number $v^k$ is also the overlap of the two ideal product vectors, the sum of square roots of products of the two conditional count probabilities, and the mean parity under the unconditioned product law of [the wall process](Gap.md). The middle equality follows by the binomial theorem. For the last one each independent bit has expected parity $1-2D=v$. These are equal values in different experiments. A chain conditioned on one parity has deterministic parity instead.

## 4. Exactly when two peaks appear

Multiply the weight in section 2 by $\binom{k}{j}$. For $k=2r>0$ the ratio of the mass at $r+1$ to the mass at $r$ is $r\cosh(2\ell)/(r+1)$. The centre is strictly lower than its two neighbours exactly when

$$
(k+1)\delta^2>1\quad\Longleftrightarrow\quad (k+1)4D(1-D)>1.
$$

[Peaks](../../collection/Inside-Comparison/Peaks.lean) and [Fringe](../../collection/Inside-Comparison/Fringe.lean) prove these finite tests. The [outward ratios](Control.md) exclude additional maxima beyond a plateau. For adjacent sizes the first even split is $N=n(n+1)$. The first odd split is $N+1$. At $k=N$ the relative excess is just $1/[2N(N+2)]$. This exact onset is a demanding experimental target. For 3 versus 4 a one percent symmetric label error removes it. In the large-block regime the [fragment experiment](Fragment.md) may be a better test of the predicted relation to relaxation.

## 5. Take the limit only after the finite calculation

Consider $\ell\to0^+$, $k\to\infty$, $A_k=k\ell^2\to A>0$, $M=S/(k\ell)$. Given orientation $B=\pm1$, each sign in the mixture representation has mean $B\tanh\ell$ and variance $v^2$. Its centered size is bounded by two. Expanding the characteristic function of $(S-kB\tanh\ell)/\sqrt k$ at fixed frequency $u$ gives $[1-u^2 v^2/(2k)+O(k^{-3/2})]^k\to e^{-u^2/2}$. Thus $M$ tends conditionally to a normal law of mean $B$ and variance $1/A$.

There is also a local limit. Relative to fair signs the exact mass at $S$ is multiplied by $\cosh(\ell S)(\cosh\ell)^{-k}$. Stirling's formula for $|S|\le C\sqrt k$ with allowed parity gives fair mass $`\sqrt{2/(\pi k)}\exp[-S^2/(2k)]\,(1+O_C(1/k))`$. Divide by the lattice spacing $2/(k\ell)$, use $k\log\cosh\ell=A_k/2+O(k\ell^4)$ and take the limit. Uniformly on compact intervals at lattice points the density tends to

$$
p_A(M)=\sqrt{\frac{A}{2\pi}}e^{-A(M^2+1)/2}\cosh(AM).
$$

Consequently the negative log density divided by $A$, up to a constant, is **October Eq. 237**,

$$
\boxed{U_A(M)=\frac12 M^2-\frac1A\log\cosh(AM)}.
$$

Its negative slope is $\tanh(AM)-M$. The squared conditional standard deviation is $\mathrm{sech}^2(AM)$ and the curvature is $1-A\mathrm{sech}^2(AM)$. The curvature at zero changes sign at $A=1$. At that value the quartic term is positive. The two peaks beyond it solve $M=\tanh(AM)$, with one positive solution by strict concavity on the positive half-line. Here $M$ ranges over the line in the limit. Only the forecast is bounded. The calculation recovers a distribution of evidence. Concluding that a physical medium moves under this potential would require a separate dynamical argument.

For adjacent sizes the identity $\ell=2\mathrm{arsinh}(1/(2\sqrt N))$ gives $N\ell^2=1-1/(12N)+O(N^{-2})$. At $n=3,k=12$ the exact centre is already lower than its neighbours despite $A_k=0.99313$. In the weak limit $v^k\to e^{-A/2}$, $kD\to A/4$. An independent block measured entirely in the sum and difference basis gives a binomial number of difference readings tending to Poisson of mean $A/4$. Its expected parity is again $e^{-A/2}$ in the limit.

## 6. Same source, different reader

How much of the error comes from using the same basis every time? For equal priors, majority of the label signs with fair tie breaking makes error approaching $\Phi(-\sqrt A)$ in the scaling above. A reader allowed to adjust the next basis using its last result can attain the best collective discrimination of the two pure product states. This is the [adaptive discrimination result of Acín and colleagues](https://doi.org/10.1103/PhysRevA.71.032338).

Here is the explicit rule in this notation. On a fresh ready qubit in the sum and difference basis let $X,Z$ be Pauli matrices. The two ideal states have Bloch coordinates $(\pm\delta,0,v)$. From a prior mean $z$ measure

$$
O_z=(\delta X+zvZ)/h,\qquad h=\sqrt{\delta^2+v^2z^2}.
$$

The probability of outcome $s$ given orientation $B$ is $[1+s(B\delta^2+zv^2)/h]/2$. Averaging gives $(1+sz/h)/2$ and Bayes' rule gives $z'=s h$. Thus $1-z'^2=v^2(1-z^2)$ on **every** path. Starting fair, only the last sign, the number of completed readings and the known visibility are needed to set the next axis. Exact control of the axes is an additional resource.

After $k$ readings the error is $(1-\sqrt{1-v^{2k}})/2$. To see optimality, subtract the two rank-one product projectors. On their span the result has trace zero and eigenvalues $\pm\sqrt{1-v^{2k}}$. No decision effect between zero and identity can exceed the positive eigenvalue in its trace against this difference. The adaptive rule attains the consequent equal-prior bound. It gives a different path law, since the axes and possible odds updates now vary. For this rule the posterior standard deviation is $v^k$ deterministically. For fixed axes the same number is its mean.

| Adjacent case, $k=N$ | Fixed label error | Adaptive error | $v^k$ |
|---|---:|---:|---:|
| 2 versus 3 | 17.34% | 10.72% | 0.618625 |
| 3 versus 4 | 16.61% | 10.48% | 0.612710 |
| 10 versus 11 | 15.95% | 10.27% | 0.607218 |
| Weak limit | 15.87% | 10.25% | 0.606531 |

The [calculation](../../collection/Inside-Comparison/potential.py) checks all adaptive paths through eight readings for three pairs, exact path identities on the count lattice, exact even onset and the local density approximation. The weak limit and adaptive strategy are analytic results outside the Lean statement.

## 7. Can a finite observer check the premise?

At each history, the difference between the actual probability of plus and the prediction $q_h$ is exactly the conditional drift of $z$ divided by $z_+-z_-=2\delta(1-z^2)/(1-\delta^2z^2)$. Near certainty even a badly calibrated reader can have very small raw drift.

A count-only check avoids estimating a conditional mean at every history. At time $t$ let $J_t$ count positive signs and put

```math
d_{tj}=E\{1_{J_t=j}(1_{s_{t+1}=+}-q_{tj})\},\qquad
q_{tj}=\frac{1+\delta\tanh[\ell(2j-t)]}{2}.
```

Each $d_{tj}$ moves this signed mass from one child bin to the other relative to advancing the actual distribution under the target transition. Total variation contracts under that transition, so terminal count discrepancy is at most $`\sum_{t<k}\sum_{j=0}^t |d_{tj}|`$. With $L$ independent blocks, replace $d$ by sample averages and add at each level

$$
\sqrt{2[(t+1)\log 2+\log(k/\alpha)]/L}.
$$

The resulting upper bound holds with probability at least $1-\alpha$. Indeed the sum of absolute errors is a maximum over $2^{t+1}$ signed sums. Each sampled signed sum lies in $[-1,1]$. A one-sided Hoeffding bound and union over signs and times give the stated margin. Cap the total at one. This conservative check may require many blocks.

Grouped calibration cannot verify the full path law. At the two histories $+-$ and $-+$ force the next sign to be respectively plus and minus, keeping the target rule everywhere else. Their masses are equal, so the grouped drifts vanish and all count distributions survive. The length-three path distance is $p(1-p)>0$. The [correlated quantum example](Witness.md) supplies a separate warning about relying on one-site readings.

**Scope.** The forecast result needs a fixed pair of reciprocal updates, a balanced start and consistency at each history. More than one physical realization satisfies it. The potential is a consequence for one measurement protocol. Open problems include deriving the choice of coupling, physical time, available preparations and observed matter content from fewer assumptions.
