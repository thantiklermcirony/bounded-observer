# What does one bit of the encounter record buy?

**R265 · Recovery with a classical record of limited size**

[Guide](README.md) · [Calculation](readout.py) · [Results](readout.txt)

Two devices can have identical first-contact probabilities at **every** time and site. With the encounter labels hidden, one can transmit a qubit perfectly on a hit while the other destroys its entanglement. For rotations about one known axis, a well-chosen single bit always permits a conditional Bell score of at least **0.818309886**. Two bits guarantee **0.950158158**. Both bounds are sharp in the limit.

## The receiver

Prepare the travelling qubit independently of the motion, maximally entangled with a reference. Assume the first-contact rule gives tag $j=(m,t)$ with probability $p_j$ and applies a known unitary $U_j$ to this qubit. Write $H=\sum_j p_j>0$. The receiver gets the qubit and a classical bin $g=f(j)$. The fine orthogonal records are traced out. No other clock, location or hidden label is available. The conditional channel is

$$
\rho\longmapsto H^{-1}\sum_j p_j |f(j)\rangle\langle f(j)|\otimes U_j\rho U_j^\dagger .
$$

We maximize the probability of restoring the original Bell state by a trace-preserving operation depending on the bin. This is conditional on a hit. The joint probability of a hit and a successful Bell test is $HF$.

## Exact qubit formula

Remove global phases and write $U_j=q_{j0}I+i(q_{j1}X+q_{j2}Y+q_{j3}Z)$ with real unit quaternion $q_j$. Its sign is immaterial. For each nonempty bin form

```math
M_g=\sum_{j\in g} p_j q_j q_j^{\mathsf T},\qquad h_g=\mathrm{Tr}\,M_g,\qquad
\boxed{F=\frac1H\sum_g\lambda_{\max}(M_g)} .
```

Indeed, a correction with Kraus operators $K_\ell$ contributes $\sum_{j\in g,\ell}p_j|\mathrm{Tr}(K_\ell U_j)/2|^2$ before division by $H$. Expand $K_\ell^\dagger$ in the same four matrices with complex coefficients $a_\ell$. Trace preservation gives $`\sum_\ell\|a_\ell\|^2=1`$. The contribution is $\sum_\ell a_\ell^\dagger M_g a_\ell$, bounded by the top eigenvalue. A real top eigenvector represents a unitary whose inverse attains it.

The exact loss in a bin is $h_g-\lambda_{\max}$. A pairwise check is

```math
D_g=h_g^2-\mathrm{Tr}\,M_g^2
=\sum_{i,j\in g}p_i p_j(1-|\mathrm{Tr}(U_i^\dagger U_j)/2|^2),
\qquad
\frac{D_g}{2h_g}\le h_g-\lambda_{\max}\le\frac{D_g}{h_g}.
```

Both inequalities follow from $`\lambda_{\max}^2\le\mathrm{Tr}\,M_g^2\le h_g\lambda_{\max}`$. The score lies in $[1/4,1]$. Four equally weighted Pauli marks in one bin attain $1/4$. Exact tags permit perfect inversion. Perfect recovery in any dimension requires and suffices that all positive-weight marks in each bin agree up to phase. Indeed a convex mixture yielding a pure Bell state must yield it term by term. Each $K_\ell U_j$ must then be scalar by the Bell vector identity, and a nonzero $K_\ell$ fixes the common inverse. Thus perfect recovery costs one distinguishable message per distinct projective mark.

For background see [Gregoratti and Werner on classical feedback](https://arxiv.org/abs/quant-ph/0209025) and [Karimipour, Benatti and Floreanini, Theorem 1](https://arxiv.org/pdf/1909.06118#page=2) on optimal qubit corrections.

## Two ticks suffice

Start at $-1,+1$ with both coins at $1/\sqrt2$. Prepare directions so that immediately after the first coin they are $(2|RR\rangle+|RL\rangle)/\sqrt5$. By tick two the positive tags are $(0,1)$ and $(1,2)$, each of probability $1/5$. The second comes from the $RR$ branch turning to $RL$ with squared amplitude factor $1/4$.

Compare identity links with a $Z$ on every link of the first walker. The marks become $Z$ and $I$. With no tag the channel completely dephases the qubit, giving $F=1/2$ instead of 1. One bit identifying the tick restores 1.

## Compress a phase clock

For marks $e^{i\theta_j Z/2}$ put $z_g=\sum_{j\in g}p_j e^{i\theta_j}$. The two possible nonzero eigenvalues of the frame are $(h_g\pm |z_g|)/2$. With $K=2^\ell$ messages from $\ell$ bits the optimum is

$$
2F_K-1=\max_f\frac{\sum_g |z_g|}{H}
=\max_{\alpha_1,\ldots,\alpha_K}\sum_j\frac{p_j}{H}
\max_g\cos(\theta_j-\alpha_g).
$$

For fixed bins use the phase of each resultant as its centre. For fixed centres assign each phase to its nearest centre. Ties can be resolved consistently. Hence random encoding cannot improve the optimum and some optimal partition uses circular intervals **in phase order**.

For $N$ marks sort the phases, try each circular cut and form prefix sums $Z_j$ of the weighted phasors. Set $V_0(0)=0$ and impossible entries to $-\infty$. Use

```math
V_h(j)=\max_{0\le i<j}\big(V_{h-1}(i)+|Z_j-Z_i|\big).
```

Take the best $V_{\min(K,N)}(N)$ over cuts. Splitting cannot reduce the sum. This costs $O(KN^3)$ operations. For related circular clustering with a different objective see [Debnath and Song](https://par.nsf.gov/servlets/purl/10236465).

The [replay](readout.py) matches 56 small exhaustive searches. At $L=3$, deadline 24, coins $0.6,0.8$, launch $(1,2i,-1,-1)/\sqrt7$ in $RR,RL,LR,LL$ order and $\theta_t=\pi(\sqrt5-1)t$, one bit gives **0.881312**. The best single chronological cut gives **0.675538**.

## Sharp guarantee

Place $K$ equally spaced centres with a uniform random offset. Every phase has mean nearest-centre cosine $\sin(\pi/K)/(\pi/K)$. Some deterministic offset does at least as well. For uniform phase the integral over a gap of length $d$ between consecutive centres is $2\sin(d/2)$. Concavity makes equal gaps optimal. Thus

$$
\boxed{F_K\ge\frac12\left(1+\frac{\sin(\pi/K)}{\pi/K}\right).}
$$

The optimum converges to this floor whenever the conditional phase law tends weakly to uniform. The integrands indexed by the $K$ centres form a compact family in the uniform norm, so a finite net makes convergence uniform over the optimization.

## Can this floor occur in the walk?

Yes, for a **fixed** clock increment $\gamma$ with $\gamma/(2\pi)$ irrational. Use the point launch at $-L,+L$ and constant coins $a,b\in(0,1)$ of R263, *Where two freely moving waves first make a record*, sections 2–5 of `Meet.md`. Condition on a hit by $T/L\to D>2/(a+b)$ or use all times. Then $\gamma t$ modulo $2\pi$ tends to uniform as $L\to\infty$. This deduction uses the wave amplitudes in R263. Weak convergence of $t/L$ alone would not establish it.

**Proof.** Let $Y_L(p,\theta)$ denote the R263 transform after applying the launch vector, with phase $e^{i(pm+\theta t)}$. For a nonzero integer harmonic put $\alpha=h\gamma$ modulo $2\pi$. The Fourier transform in $t/L$ of the hit weights multiplied by $e^{i\alpha t}$ is the normalized torus integral

```math
\int \overline{Y_L(p,\theta)}\,Y_L(p,\theta+\alpha+r/L)\,\frac{dp\,d\theta}{(2\pi)^2}.
```

By R263 the decaying part vanishes in mean square. On regular incoming charts the transform is a smooth amplitude times $e^{iL\kappa(p,\theta)}$. Smooth compact cutoffs there lose arbitrarily little in mean square for large $L$. Translation preserves that error bound, so Cauchy–Schwarz allows both cutoffs. On overlapping charts Taylor expansion absorbs $r/L$ into a uniformly convergent amplitude, leaving phase difference

$$
\kappa(p,\theta+\alpha)-\kappa(p,\theta).
$$

Its gradient vanishes only on a null set. Indeed $(\kappa_\theta,\kappa_p)=(2,u+v)/(u-v)$ fixes both velocities. For a given coin $c$, the band velocity is $\pm c\cos k/\sqrt{1-c^2\sin^2 k}$. Equal velocity requires $k'=\pm k$ modulo $\pi$. Since $k_1+k_2=p$ modulo $2\pi$ stays fixed, any minus sign requires $2k_1$, $2k_2$ or $2p$ to vanish modulo $\pi$. These lines have null images on the regular charts. Outside them the only choices are shifts by $\pi$ on an even number of momenta. Each such shift negates its one-body eigenvalue at fixed velocity. Their product is unchanged, contradicting the nonzero shift in $\theta$.

Remove a neighbourhood of the stationary set of arbitrarily small area and integrate by parts on the remaining compact patches. The integral tends to zero for every fixed $r$. Fourier inversion gives the same conclusion against smooth compact tests of $t/L$. A finite deadline follows by approximation since the absolute weights are bounded by the scalar hit measure, whose R263 limit has no atom at $D$. For all times take $r=0$. Divide by the positive limiting mass. Every nonconstant circular Fourier coefficient vanishes, as claimed.

For a rational clock of period $N>1$, the same proof for nonzero shifts gives uniform limiting mass on the $N$ phases. If $K$ divides $N$, then $2F_K-1$ tends to $K\sin(\pi/K)/(N\sin(\pi/N))$. A block of $j$ consecutive roots has resultant length $\sin(\pi j/N)/\sin(\pi/N)$ by the geometric sum. Concavity again favours equal blocks.

A simpler comparison takes $\theta_t=\omega t/L$ with $L\to\infty$ **before** $\omega\to\infty$. The limiting conditional time has a density by the velocity formula in R263. Its Fourier transform decays, giving the same continuous floor in that order. Neither argument supplies a finite-distance error rate. The [finite moments](readout.txt) are checks only.
