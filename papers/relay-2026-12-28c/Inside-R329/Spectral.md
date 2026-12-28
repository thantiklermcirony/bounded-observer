# When does a finite record determine motion between ticks?

**R329 · Exact mathematical result for review**

[Independent numerical examples](spectral.py) · [Saved output](spectral.txt)

A light reads **off, off, on**. What would it do halfway between the first two readings? Even knowing the entire one-tick unitary leaves room for answers as different as **one chance in nine** and **certainty**. But if an independent energy measurement puts the clock at the minimum possible spread for that word, the answer has to be **one chance in nine**.

This is an exact implication. An experiment would need uncertainties for both the readings and the energy measurement. The result supplies no principle requiring nature to minimize the spread.

## 1. From the word to the energy constraint

Let $H$ be a fixed finite-dimensional Hermitian Hamiltonian, $\tau>0$ the time between readings, $B=H\tau/\hbar$ and $U=e^{-iB}$. The launch is a density matrix $\rho$ with support $S$ of dimension $r$. Let $J$ include $S$ isometrically in the full space. Assume that the same readout gives a prescribed symbol $w_k$ with certainty at each $k=0,\ldots,L-1$. These are reads of the unperturbed evolution. An instrument that changes the state between ticks can invalidate the premise.

The least period $p$ is the smallest positive shift matching every overlapping pair of symbols. A shift of $L$ always qualifies. For instance 01010 has $p=2$ and 001 has $p=3$.

A fixed measurement with effects $M_a$ suffices. Certainty of a symbol on a mixed state makes its effect the identity on the state's support. All other effects vanish there. This follows by applying positivity to $I-M_a$ and to every other effect. Two different certain symbols therefore require orthogonal supports.

For any $`0<k<p`$ some $i$ satisfies $w_i\ne w_{i+k}$. Translating the orthogonality of $U^i S$ and $U^{i+k} S$ back to launch gives

```math
 J^\dagger U^kJ=0 \qquad (1\le k<p).
```

Thus the first $p$ translates are orthogonal even when several positions display the same symbol. This uses the word argument in R328. No physical return at tick $p$ has been assumed.

Write $\mu=\mathrm{tr}(\rho B)$, $A=B-\mu I$ and $W=e^{-iA}$. Then

```math
 \mathrm{tr}(\rho A^2)=\left(\frac{\tau\Delta_\rho H}{\hbar}\right)^2
 \ \ge\ v_p=\frac{\pi^2}{3}(1-p^{-2}).
```

**Equality characterizes the motion on the space reached by the launch.** In suitable coordinates the centered Hamiltonian there is the standard $p$-position Fourier clock tensored with the identity on $S$. After $p$ ticks every state in this space returns up to the same scalar phase. The proof does not require an upper energy cutoff or prior knowledge of the energy branch of a matrix logarithm.

## 2. Why the equality case excludes every distant frequency

The dimensionless centered energy $z$ is distributed by the spectral probabilities of $A$ in $\rho$. Each Fourier moment $\mathbb E e^{-ikz}$ vanishes for $`1\le k<p`$. The same holds under the uniform distribution on

```math
 \theta_j=\frac{2\pi}{p}\left(j-\frac{p-1}{2}\right),
 \qquad j=0,\ldots,p-1.
```

For any polynomial of degree at most $p-1$ in $y=1-\cos z$, both expectations agree by expansion in Fourier modes.

The interpolation argument of R328 needs a strict inequality for the present purpose. Put $g(y)=4\arcsin^2\sqrt{y/2}$ on $[0,2]$. Then $g(1-\cos z)$ is the squared distance of $z$ from the nearest multiple of $2\pi$. It is bounded above by $z^2$, with equality precisely for $|z|\le\pi$.

Interpolate $g$ by a polynomial $P$ of degree at most $p-1$ at the multiset $y_j=1-\cos\theta_j$, matching the derivative at every repeated node. All nodes are paired except zero when $p$ is odd. Each lies strictly below 2. Let $a_p$ be the coefficient of $y^p$ in the Taylor series of $g$. The odd powers in the arcsine series have positive coefficients, so $a_p>0$ for every $p\ge1$ and $g^{(p)}(y)\ge p!a_p$ on $[0,2)$.

The product of the interpolation factors is nonnegative, since repeated factors are squares and the only possible remaining factor is $y$. The Hermite remainder gives

```math
 g(y)-P(y)\ \ge\ a_p\prod_{j=0}^{p-1}(y-y_j)\ \ge\ 0 .
```

Continuity gives the same inequality at 2, where the product is strictly positive. This avoids any need for a derivative at the endpoint. Consequently $z^2-P(1-\cos z)$ is nonnegative on the entire real line and its zero set is **exactly** the centered nodes. The first inequality excludes even arbitrarily high aliases of a node.

The expectation of $P$ is its uniform node average, namely $\sum_j\theta_j^2/p=v_p$. Equality of the energy variance therefore forces the launch to have weight only at the listed centered energies. An excluded spectral projector with zero expectation annihilates all of $S$ by positivity. Eigenvalues with no launch weight can still be anywhere.

## 3. The whole launch space has the same clock

Denote the spectral projectors at the nodes by $E_j$. The compressed moment equations are matrix equations. On $S$,

```math
 \sum_j e^{-ik\theta_j} J^\dagger E_j J
  =\begin{cases} I_S & k=0,\\ 0 & 1\le k<p .\end{cases}
```

Inverting this finite Fourier matrix gives $J^\dagger E_j J=I_S/p$ for each $j$. In particular $`\sqrt p\,E_jJ`$ is an isometry from the whole launch support into the corresponding energy eigenspace. Each occupied energy level therefore has multiplicity at least $r$. Equal scalar weights for one density matrix would have been a weaker conclusion.

Define $T$ by $T(|k\rangle\otimes s)=W^k Js$ for $`0\le k<p`$. The translated supports give an isometry. By the same Fourier inversion its range is

```math
 \mathcal K=\bigoplus_{k=0}^{p-1} W^kS
           =\bigoplus_{j=0}^{p-1} E_j S .
```

This is exactly the smallest $H$-invariant subspace containing $S$. It has dimension $pr$ and also reduces $H$ since $H$ is Hermitian. With $F_{kj}=e^{ik\theta_j}/\sqrt p$ we have $T(F_{\cdot j}\otimes s)=\sqrt p E_jJs$. Hence

```math
 T^\dagger H T=\frac{\hbar}{\tau}
 \left(\mu I_{pr}+
      F\,\mathrm{diag}(\theta_j)F^\dagger\otimes I_S\right),
 \qquad U^p|_{\mathcal K}=e^{-ip\mu}(-1)^{p-1}I_{\mathcal K}.
```

The centered tick moves each position to the next, with sign $(-1)^{p-1}$ on the wrap. A change of phase convention can distribute this sign around the cycle. Conversely, this clock with launch at position zero and position labels $w_0,\ldots,w_{p-1}$ realizes the whole finite word and attains $v_p$. This includes the constant word $p=1$ with zero spread. The tensor coordinates describe the reached space. A preassigned physical split into clock and payload need not coincide with them.

## 4. The off-grid prediction

Certainty at integer times makes the measurement diagonal in the position blocks of $\mathcal K$. Its effect for symbol $a$ is the identity on every block labelled $a$ and zero on all other blocks. At time $x=t/\tau$, the amplitude operator in block $k$ after removing the common phase is $D_p(x-k)I_S$, where

```math
 D_p(u)=\frac1p\sum_j e^{-iu\theta_j}
       =\frac{\sin(\pi u)}{p\sin(\pi u/p)} .
```

Use the continuous value at a removable zero. The resulting probability is

```math
 \Pr(a\mid x)=\sum_{\substack{0\le k<p\\ w_k=a}} |D_p(x-k)|^2 .
```

Blocks with the same label remain orthogonal, so their probabilities add. This holds for every launch supported on $S$, including a subsystem entangled with an untouched reference. It also fixes the continuation of the word past its last observed tick. A different measurement away from the sampled times, intervening controls, or time-dependent evolution are outside this prediction. An off-grid test needs access to a separately calibrated fractional delay.

### Exactly the same sampled operation can give a different answer

Take $p=3$, a position-zero launch and word 001. Write $`K=F\,\mathrm{diag}(\theta_j)F^\dagger`$. The Hamiltonians in units of $\hbar/\tau$ given by

```math
 B=K,\qquad B'=(-2-6m)K,\qquad m=0,1,2,\ldots
```

have the **same full unitary at each integer tick**. The spectral differences are multiples of $2\pi$. At half a tick $K$ gives position probabilities $(4,4,1)/9$. The other Hamiltonian acts for the equivalent of $-1-3m$ integer steps and gives position 2 with certainty. The change in the probability of the light being on is $8/9$, the largest possible change from that baseline. The alternative spread is $2+6m$ times the minimum.

There is a subtle converse. Moving only the lowest node of $K$ up by $2\pi$ also preserves the unitary. The new spectrum, recentered about its **own** mean, is still the same evenly spaced set. Its variance is still minimal and its position probabilities agree at all real times. The exact result fixes the probabilities and a Hamiltonian up to the stated coordinate and energy-origin freedoms. It does not pick a unique raw matrix logarithm.

## 5. Exact price of a prescribed return

There is a further result when one already knows $U^p S=S$. This extra premise holds in a closed cycle of positions. A finite word alone cannot ensure it. For example, a three-cycle with labels 011 has prefix 01 of least period two and at the next tick has left the launch support.

Now fix the **entire** sampled unitary $U$ and the launch $\rho$. Let $`R=U^p|_S`$ have distinct eigenvalues $e^{-i\phi_a}$ with spectral projections $Q_a$ on $S$ and weights $b_a=\mathrm{tr}(\rho Q_a)$. Write $`\mathrm{dist}_{2\pi}`$ for shortest angular distance modulo $2\pi$. Then among all Hermitian generators of the given tick,

```math
 \min_{B\,:\ e^{-iB}=U}\mathrm{Var}_\rho(B)
 = v_p+\frac1{p^2}\min_{\alpha}
      \sum_a b_a\,\mathrm{dist}_{2\pi}(\phi_a,\alpha)^2 .
```

The minimum is over all logarithm branches, including possible extra action on eigenspaces of $U$ outside the clock. A restriction on which interactions can be implemented could raise it.

**Proof.** In the sector $Q_a S$ every occupied eigenvalue of $U$ is a $`p`$th root of $e^{-i\phi_a}$. Orthogonality at shifts 1 through $p-1$ holds on this subspace too. Fourier inversion shows that each root has weight $b_a/p$ in the full launch. Different sectors have disjoint root sets and no assumption of a diagonal $\rho$ in the return basis is needed.

Fix a trial energy center $\beta$. For each sector take $\delta_a\in[-\pi,\pi]$ so that

```math
 e^{-ip\beta}(-1)^{p-1}e^{-i\delta_a}=e^{-i\phi_a}.
```

The nearest representatives of the roots, relative to $\beta$, are $\theta_j+\delta_a/p$, all in $[-\pi,\pi]$. Other lifts add integer multiples of $2\pi$ and cannot decrease the square. Even when a degenerate root space splits into several energy branches, the best choice is one nearest lift throughout. Averaging the squares over the $p$ roots gives $v_p+\delta_a^2/p^2$ since the nodes sum to zero. Assigning those representatives on the corresponding eigenspaces and any logarithm on unused ones attains this second moment about $\beta$.

Finally variance minimizes the second moment over $\beta$. We may minimize jointly over the generator and the center. As $\beta$ varies, the comparison phase $e^{-ip\beta}(-1)^{p-1}$ covers the circle and the angular objective has a minimum. This proves the formula. For positive weight on every return eigenspace the extra term vanishes exactly when $R$ is scalar.

### Even a prescribed internal change leaves the optimal symbol curve intact

At a minimum of the circular objective no positive-weight phase can be antipodal to the comparison phase. At such a point the right derivative of its squared distance is smaller than the left by $4\pi$, and all other non-antipodal terms are smooth. A downward derivative jump precludes a minimum. Thus all nearest lifts on occupied roots are unique for each minimizing center.

For a minimizing generator choose $\beta$ to be its launch mean and set $D=\sum_a(\beta+\delta_a/p)Q_a$ on $S$. The unitary $e^{-ipD}$ equals $(-1)^{p-1}R$. Use coordinates

```math
 T_R(|k\rangle\otimes s)=U^k J e^{ikD}s,\qquad 0\le k<p .
```

These span the same position subspaces. The tick in these coordinates is the signed cyclic shift tensored with $e^{-iD}$, including at the wrap because of the relation to $R$. The unique nearest representatives imply

```math
 T_R^\dagger B T_R=K_p\otimes I_S+I_p\otimes D,
 \qquad K_p=F\,\mathrm{diag}(\theta_j)F^\dagger.
```

To see why a spectator cannot spoil this step, project $S$ onto each root space of $U$. Any component on a more distant energy branch has strictly greater squared distance. Equality makes its spectral projector annihilate $S$, hence also each $U^kS$. The minimizing generator therefore preserves the reached space and acts on each occupied root there by the nearest lift. The displayed sum has exactly those lifts.

Consequently all minimizing branches for a fixed returning tick give the same symbol probabilities in Section 4. The payload can rotate during the interval. Its unitary factor leaves each position probability unchanged.

### Almost minimal spread still permits an internal change

Use a two-dimensional payload and the dimensionless generator

```math
 B=K_p\otimes I+I\otimes\mathrm{diag}(0,\pi/p),\qquad
 K_p=F\,\mathrm{diag}(\theta_j)F^\dagger.
```

The position-zero launch has a full-rank payload state with diagonal weights $1-\epsilon,\epsilon$. It may have nonzero coherence. Every position probability agrees with the minimum clock even **between** ticks. Yet the return on the payload is $\mathrm{diag}(1,-1)$ up to a common phase. A nonzero off-diagonal entry changes sign. The excess variance is precisely $\epsilon(1-\epsilon)\pi^2/p^2$, which attains the return formula for these two opposite phases.

As $\epsilon$ decreases to zero this excess tends to zero, while the return stays at operator-norm distance $\sqrt2$ from the nearest unitary scalar. Indeed the squared distances of any unit phase to $1$ and $-1$ sum to four, and both equal two at $i$. Thus near equality by itself cannot certify a uniform return on every vector of a weakly occupied support. Observing the predicted symbol probabilities alone cannot certify minimum spread either.

## 6. Prior work and checks

Norman Margolus gives the equally spaced periodic optimum, including energy deviation about the mean, examines portions of longer evolutions numerically, and gives the periodic sinc interpolation formula. See [The maximum distinctness of physical systems, Propositions 4–5, Figure 8, the discussion following Figure 10 and Appendix A](https://arxiv.org/pdf/2111.00297v4). The finite Fourier clock itself is familiar from the Salecker–Wigner–Peres construction. See [Woods, Silva and Oppenheim, Appendix B](https://arxiv.org/pdf/1607.04591v4#page=58).

The $p=2$ variance bound agrees with the mixed-state orthogonalization limit in [Hörnedal, Allan and Sönnerborn, Example 1](https://arxiv.org/pdf/2112.08017#page=5). Matrix logarithm ambiguity in Hamiltonian identification motivates a sampling restriction in [Wang et al., Assumption 1](https://arxiv.org/pdf/1610.08841#page=6).

The purpose here is to connect those questions to a finite, possibly repeated string of certain symbols. The strict contact argument covers finite portions without imposing spectral periodicity, the compressed matrix equations give the whole launch-space conclusion, and the return formula prices an independently specified internal rotation. No priority claim is made for these results.

Run **python -B spectral.py** with NumPy. The [checks](spectral.txt) cover all binary words of lengths one through ten for the shift argument, six mixed-state embeddings with unused energy levels, the off-grid alternatives, and three finite branch searches for the return formula. Each branch search tests lifts by $-2\pi,0,2\pi$ at every occupied root. The analytic nearest-lift argument covers unrestricted aliases. These calculations are synthetic. The proof above is on paper.
