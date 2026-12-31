# The cost of preparing an arrow of motion

**Daniel John Murray · Bounded Observer R524 · 31 December 2026 · Local research draft**  
[Guide](README.md) · [General finite histories](Histories.md) · [Laboratory question](Trial.md) · [Formal boundary](Kernels.md)

## Abstract

An observer sees a pointer repeatedly advancing around a ring. How much information about the direction of motion had to be supplied at the beginning? Even perfectly reliable progress can cost just one bit of departure from a stationary reference if the preparation selects the direction. If the preparation itself is invariant under time reversal, the sharp minimum rises to $\log_2(2T)$ bits for $T$ successive advances. We give the entire tradeoff for imperfect success. The minimum is the same for classical reversible dynamics with a physical reversal of direction and for a finite-dimensional unitary monitored by repeated projective readings. At certainty we also give a dimension bound, independent of the reference weights.

The result concerns initial relative entropy. No equality to dissipated heat, measurement cost or work is assumed. The observation protocol already supplies an order of readings.

## 1. What is given?

Fix an integer $T\ge1$. Read a pointer at the start and again after each of $T$ identical steps. The labels are residues modulo $m\ge3$. **Success** means that all $T$ increments are $+1$ modulo $m$ for whatever label was first read. Every run counts. No favorable starting reading, route, direction or arrival time is selected afterwards.

Use either model.

* **Classical.** A finite autonomous time-homogeneous Markov chain has strictly positive stationary weights $\pi$, an involution $\theta$ preserving them, and transitions satisfying $\pi_x P_{xy}=\pi_{\theta y}P_{\theta y,\theta x}$. The pointer is a noninvasive deterministic function of the state, unchanged by $\theta$. The preparation $\rho$ changes only the distribution of the starting state. Hidden velocities may reverse. Ordinary detailed balance corresponds to $\theta$ equal to the identity.
* **Quantum.** One finite system has unitary step $U$ and time reversal $\Theta$ antiunitary with $\Theta U\Theta^{-1}=U^\dagger$. Projectors $P_x$ resolve the pointer and are invariant under $\Theta$. Each reading projects according to the Lüders rule, with no outcome-dependent rotation. The full-rank reference $\pi$ is invariant under reversal and commutes with $U$ and every $P_x$. The normalized identity is always available as such a reference. The initial state is $\rho$. The space includes all persistent apparatus memory affecting the step. The external measurement protocol is specified and its physical implementation is not derived here.

In both models the same stationary experiment with initial state $\pi$ has reversible pointer histories. The quantity to minimize, in nats, is

```math
D(\rho\Vert\pi)=\mathrm{tr}\,\rho(\log\rho-\log\pi),
```

using the ordinary sum for classical distributions and $0\log0=0$. Divide by $\log 2$ for bits. A **time-symmetric preparation** is invariant under the same physical reversal. In the classical case this means $\rho_x=\rho_{\theta x}$. It need not be stationary. A pointer label itself changing under reversal would be a different experiment.

## 2. Sharp preparation theorem

Let $p\in[1/2,1]$ be the required success probability, $N=2T$ and $`d(p\|b)=p\log(p/b)+(1-p)\log((1-p)/(1-b))`$. Across arbitrary finite devices in either model, if the preparation may distinguish the two directions, the minimum is $`d(p\|1/2)`$.

With a time-symmetric preparation the minimum is

```math
\boxed{
I_T(p)=\begin{cases}
(2p-1)\log(N-1), & 1/2\le p\le1-1/N,\\
d(p\|1/N), & 1-1/N\le p\le1 .
\end{cases}}
```

At lower requested probabilities zero cost suffices. All bounds are attained by finite devices, including quantum permutation devices. An individual apparatus may require more, or be unable to realize the task. We do not require a single apparatus to attain the lower bound at all lengths.

For $T=16$, certainty costs either one bit or five bits depending on the preparation constraint. At 95% success these become about 0.714 and 4.459 bits. The count is the information required to select an initial ensemble relative to the reference, not the number of bits a circuit must physically contain.

## 3. Counting the rare turn

Write $q_k$ for the reference probability of $k$ consecutive positive moves. By reversal this is also the probability of $k$ negative moves. Let $q=q_T$ and $g$ be the reference probability of $T$ negative moves immediately followed by $T$ positive moves. Then

$$
0\le g\le q,\qquad q+(T-1)g\le1/2 .
$$

Indeed $q_1\le1/2$ since the two directions are disjoint. For $`1\le k<T`$, $q_k-q_{k+1}$ is the probability of $k$ positive moves preceded by a move which was not positive. This follows by stationarity. The full turn at that starting point is a subset of this event. Add the $T-1$ inequalities.

For a classical chain, use a stationary window centered on the preparation time. Under the new preparation reweight the center by $\rho_x/\pi_x$, leaving the conditional past and future unchanged. The cost on this enlarged window is exactly $D(\rho\Vert\pi)$ by cancellation of the conditional law. Let $F$ indicate the future positive run and $R$ the preceding negative run. Under $\pi$ their means are both $q$ and their product has mean $g$. Under a time-symmetric preparation both means equal the observed success probability. The past is an auxiliary construction. The observer is never required to measure it.

## 4. Why quantum interference cannot lower this price

Write $K_x=P_{x+T}U P_{x+T-1}\cdots U P_x$ and $A=\sum_x K_x^\dagger K_x$ for the forward effect. Write $B=\Theta A\Theta^{-1}$. Both are positive contractions commuting with $\pi$. At the reference, summing over an unread measurement preserves $\pi$, giving stationarity. Reversing a word with matrix $K$ gives matrix $\Theta K^\dagger\Theta^{-1}$. Commutation with $\pi$ and cyclicity of trace give equality of the two word probabilities. Antiunitary conjugation complex conjugates a trace and the probabilities are real.

After the reference is run through all the negative words of length $T$, summing their unnormalized output states gives $\pi B$. The last projection at the common boundary can be repeated without changing it. Therefore

```math
\mathrm{tr}\,\pi A=\mathrm{tr}\,\pi B=q,\qquad
\mathrm{tr}\,\pi AB=g .
```

This identifies the overlap through a **sequential** experiment. We have not assigned simultaneous values to the possibly noncommuting effects $A,B$. Reversal-even $\rho$ gives $`\mathrm{tr}\,\rho A=\mathrm{tr}\,\rho B\ge p`$.

For any $t\ge0$, $y=e^t$, the Gibbs variational inequality gives

```math
D(\rho\Vert\pi)\ge 2pt-\log Z,\qquad Z=\mathrm{tr}\,\pi e^{t(A+B)}.
```

It follows by nonnegativity of relative entropy to $\pi e^{t(A+B)}/Z$, a density matrix by commutation. Apply the Golden–Thompson inequality in each eigenspace of $\pi$. Next use the scalar chord $e^{tu}\le1+(y-1)u$ for $0\le u\le1$ via spectral calculus. Each replacement is valid inside the trace against the other positive factor. This yields

```math
Z\le \mathrm{tr}\,\pi e^{tA}e^{tB}
\le1+2q(y-1)+g(y-1)^2.
```

For the classical window this last polynomial is exactly the moment of $e^{t(F+R)}$. In either case the counting inequality bounds it by

```math
y+g(y-1)(y-N+1)\ \le\
\max\{y,\ 1+(y^2-1)/N\},
```

since $0\le g\le1/N$. The two expressions meet at $y=N-1$. For $p\le 1-1/N$, take this value in the entropy bound. For $`1-1/N<p<1`$ take $y^2=(N-1)p/(1-p)$ on the second branch. At $p=1$ let $y$ diverge. This proves the asserted lower bounds. With no symmetry requirement on the preparation use $A$ alone and $Z\le(1+y)/2$, then optimize at $y=p/(1-p)$ or its endpoint limit.

## 5. Devices attaining the prices

**One bit for a direction.** Take a ring with a direction register $\sigma=\pm1$ and step $(x,\sigma)\mapsto(x+\sigma,\sigma)$. Reversal flips $\sigma$. Use the uniform reference. Put mass $p$ on the positive orientation and $1-p$ on the negative orientation, uniform over positions within each. This produces success $p$ for every length at cost $`d(p\|1/2)`$. The setting is selected once. The process has two invariant orientation classes. There is no claim of mixing.

**A time-symmetric turn.** Advance a hidden phase $i$ by one modulo $N$, with reversal $i\mapsto-i$. Read the label $x_0+\min(i,N-i)$ modulo $m$. The reference is uniform over the $N$ phases. Only phase zero starts a positive run of length $T$. Put mass $p$ on that phase and distribute the rest uniformly over the others. The preparation is time-symmetric and costs $`d(p\|1/N)`$. One fixed offset suffices. A static uniform offset carried in both reference and preparation gives a uniform distribution of observed starting labels with the same cost.

**Intermediate reliability.** When $T>1$, combine the first machine at $p=1/2$ with the second at $p=1-1/N$, choosing the mixture weight by linear interpolation of success. Use the same mixture weights in the reference and the preparation. Relative entropy is then the weighted sum of the two costs. The second cost is $(1-2/N)\log(N-1)$, giving precisely the first branch. Omit zero-weight components. For $T=1$ the upper branch already covers the range.

Each finite permutation is a unitary on the basis of classical states. Compose conjugation in that basis with the reversing permutation to obtain the quantum time reversal. Diagonal states and pointer projectors realize the classical statistics with the same relative entropy.

## 6. A second price at certainty

For a quantum launch with time symmetry and certain success let $S_x$ be the support of $P_x\rho P_x$. Set $r=\sum_x \dim S_x$. Every vector in $S_x$ evolves under the next $T$ unitary steps entirely within the prescribed pointer sectors. Indeed success is certain in every occupied initial sector and the product of the conditional projections cannot reduce norm anywhere on its support. Reversal invariance of $S_x$ gives the backward assertion as well,

```math
U^i S_x\ \subseteq\ \mathrm{ran}\,P_{x+|i|}\qquad(-T\le i\le T).
```

For any positive lag $h<2T$ choose two adjacent integers $k$ with $0\le k\le T$ and $0\le h-k\le T$. The two possible label differences between $U^{-k}S_x$ and $U^{h-k}S_y$ differ by two modulo $m$. Both cannot vanish for $m\ge3$. At one of these choices the subspaces are orthogonal. Translating back by unitarity proves $S_x\perp U^h S_y$ for every such lag and every pair $x,y$. At zero lag use the original orthogonality of the pointer sectors. Hence

$$
\dim\mathcal H\ge 2T r .
$$

This bound even charges multiplicity inside a starting label. Equality forces the $2T$ translates of the total starting subspace to fill the whole space, with $U^{2T}$ preserving that subspace. It need not fix each vector. The hidden phase construction attains the dimension bound at certainty. For $m$ supported initial labels one can take one translated copy per label. See [Sectors.lean](Sectors.lean) for the orthogonality and dimension argument from the stated history properties.

## 7. What would invalidate the inference?

If the pointer itself is reversed, a ring advancing by one with reversal $x\mapsto-x$ and uniform reference achieves certain progress at zero cost. If $m=2$ the two directions coincide. If a distinct apparatus writes the desired answer after each measurement, the fixed step and projection premises can fail. A reader who chooses a favorable excerpt from a long record spends a selection resource. The theorem prices an unselected start. It also does not require that a finite system move in any preferred direction. A stationary equilibrium model can show both directions.

## Relation to earlier work

The use of an odd variable such as a velocity in time reversal is established in [Spinney and Ford](https://arxiv.org/abs/1203.0485). For the statistical arrow in repeated quantum observations see [Benoist, Jakšić, Pautrat and Pillet](https://arxiv.org/abs/1607.00162). The trace step uses the usual two-matrix Golden–Thompson inequality, discussed along with extensions by [Sutter, Berta and Tomamichel](https://arxiv.org/abs/1604.03023). The autonomous clock model of [Erker et al.](https://arxiv.org/abs/1609.06704) concerns a distinct problem of physical clock performance and thermodynamic cost.

Here the optimized quantity is the initial relative entropy needed for a finite run of observed advances. The proof does not convert this quantity into energy, count fresh measurement registers or derive the dynamics of nature. We make no priority claim. [Independent numerical checks](QuantumChecks.md) · [Classical checks](arrow.py) · [Output](arrow.txt)
