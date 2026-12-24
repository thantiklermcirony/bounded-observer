# Can more radiation replace the event labels?

[R96 overview](../README.md) · [R95 radiation model](../../R95/Quantum/README.md) · [R95 angular powers](../../R95/Power/README.md) · [Calculation](check.py) · [Output](results.txt)

**Even an ideal receiver can lose a distinction when many emissions arrive in one field.** Under the R95 radiation assumptions there is a common source budget at which separate event records suffice for 75% accuracy and the merged field cannot reach it. Preparing many copies of one *chosen history* gives a strikingly different result. That preparation supplies correlations absent from independent decays.

The question is to guess A or B with equal prior probabilities, using only the outgoing gravitational radiation in the stated band. These are conditional mathematical limits, with no claim that the sources or detectors are realizable.

| Preparation and available record | Dimensionless budget | Success in the model |
|---|---:|---:|
| Independent events, a separate radiation register for each | $125000\le n\beta\le125001$ | Above 76% with angular sorting |
| Same event law, all radiation added in one common mode profile | Same | Below 73.8% for **any** measurement |
| Same law, bounded spread of positions and times | Same | Below 74.2% for **any** measurement |
| One event drawn and repeated in the same orientation, bounded spread | $125000\le n^2\beta\le125001$ | Above 82% from the total count alone |

Here $n$ counts parents and $0<\beta\le10^{-58}$. The last row spends a different number of parents and requires a new source resource. The first row grants the receiver separate channels from the outset. It provides a comparison with what would be possible if the event labels survived.

## 1. Which amplitudes are added?

Each parent at rest has mass $M$ and produces two photons plus a daughter of mass $M/4$. In units of $Mc^2/25$ the possible pairs are

$$
A:\ (6,8),(7,8),(7,9),\qquad B:\ (7,7),(6,9),(8,8).
$$

Draw a pair uniformly and rotate the event uniformly in space. For a history $h$ let the same letter denote its real transverse traceless memory pattern, with squared norm $P(h)$ averaged over the sphere as in R95. Its angular coordinates in a real electric tensor basis are $h_{\ell a}$, with $\ell\ge2$, $d_\ell=2\ell+1$ coordinates per degree. Isotropy gives zero mean and diagonal covariance with entries $p_{\ell X}/d_\ell$, where $p_{\ell X}=\mathbb E_X\sum_a h_{\ell a}^2$ for law $X$. R95 gives

```math
P(h)\le P_*=(1-1/16)^2/2,\quad
\sum_\ell p_{\ell A}=\sum_\ell p_{\ell B}\simeq0.1460790821,\quad
B_0=\tfrac12\sum_\ell(\sqrt{p_{\ell A}}-\sqrt{p_{\ell B}})^2.
```

For $L=\log(f_+/f_-)$ and $m_{\rm P}=\sqrt{\hbar c/G}$, set $\beta=2L(M/m_{\rm P})^2/\pi$. A conditional history produces a coherent displacement $`\sqrt\beta\,U_j h`$ of the vacuum. The isometry $U_j$ supplies the common frequency envelope, whose normalized squared weight is $df/(Lf)$, and any known propagation phase. Use the real inner product $\Re\langle u,v\rangle$ when discussing covariances of amplitudes. The merged state is a **classical mixture** of coherent states with amplitude

$$
\alpha=\sqrt\beta\sum_{j=1}^n U_j h_j .
$$

This postulates addition of classical sources driving a linear quantum field. It does not compress a tensor product of unknown quantum states by a free unitary. In particular the source, its recoil and the energy needed for coherent addition are outside the decoder. No hard-particle record, event label or additional gravitational observable is granted in the merged experiment. The maps are independent of the sampled histories and common to both laws.

For independent draws all cross terms vanish in expectation, even when the launch times agree. The mean count is $n\beta\bar P$. If the same $h$ is used every time and all maps coincide it is $n^2\beta\bar P$. Perfect synchronization by itself cannot generate that extra factor.

### Space, time and the absence of a clock

Set $\bar U=n^{-1}\sum U_j$. Suppose

```math
\frac1n\sum_j\|(U_j-U_0)h\|^2\le\zeta\|h\|^2,\qquad \zeta=0.0064
```

for every pattern, with a common reference map $U_0$. In flat propagation a sufficient condition in the band from one inverse Julian year to $10^6$ Hz is

```math
|\delta t_j|+\|\delta\mathbf x_j\|/c\le100\ {\rm ns}.
```

Indeed the phase difference is $2\pi f(\delta t_j-\widehat{\mathbf n}\cdot\delta\mathbf x_j/c)$. Use $|e^{ix}-1|\le|x|$ and integrate its squared bound to get $2\pi^2(10^{-7}\ {\rm s})^2(f_+^2-f_-^2)/L<0.0064$. The mean squared deviation about $\bar U$ is smaller than or equal to that about $U_0$. Thus $`\|\bar U h\|^2`$ lies between $`(1-\zeta)\|h\|^2`$ and $`\|h\|^2`$.

An unknown **common** time origin multiplies every amplitude by the same unitary in frequency. Upper bounds may grant that time to the detector. Averaging over it cannot improve discrimination. Counting quanta and sorting their angular degree commute with common time translations. Angular sorting in the separate registers assumes each source position is known and its spatial propagation phase can be corrected. It requires no knowledge of the absolute emission time. Independent random launch phases in the repeated experiment can remove the quadratic gain.

## 2. A finite bound on Gaussian replacement

Use trace distance $`D=\|\rho_A-\rho_B\|_1/2`$, so optimal success is $(1+D)/2$. For each law separately replace the independent real angular vectors by centered Gaussians of the same covariance. The trace distance from the resulting radiation state is at most

$$
5 n\beta^{3/2}.
$$

This is a bound on quantum states after encoding, even if the underlying distributions on amplitudes are singular. To prove it, write $T(x)=|x\rangle\langle x|$ for the coherent projector. Along any displacement $y$, the trace norm of its third directional derivative is bounded uniformly by $`(2\sqrt{15}+6\sqrt3)\|y\|^3`$. A fixed displacement conjugates the whole path back to vacuum. For a unit direction, the norms of the first three vector derivatives at vacuum are $1,\sqrt3,\sqrt{15}$, obtained by applying $a^\dagger-a$ up to three times to the ground state. Apply the product rule to the projector.

Replace one summand at a time, conditioning on all others. The constant, linear and quadratic Taylor terms cancel in expectation. The remainder in trace distance is bounded by the derivative constant divided by twelve times the sum of the two third absolute moments. The actual moment is at most $\beta^{3/2}$ since $P\le1$. The Gaussian moment is at most $`\sqrt3\,\beta^{3/2}`$ by Cauchy–Schwarz and $`\mathbb E\|Y\|^4=(\mathrm{tr}\,\Sigma)^2+2\mathrm{tr}\,\Sigma^2`$ with $`\mathrm{tr}\,\Sigma\le\beta`$. Sum the bounds. One can first truncate the angular expansion and then pass to the limit by mean-square convergence and continuity of coherent projectors. The cost for both laws combined is below $10^{-22}$ in the independent rows of the table.

## 3. Even a joint quantum measurement has a ceiling

Put $u=n\beta$, $a_\ell=u p_{\ell A}/d_\ell$, $b_\ell=u p_{\ell B}/d_\ell$ and

$$
K(u)=\sum_{\ell\ge2}d_\ell
\log\left(\sqrt{(1+2a_\ell)(1+2b_\ell)}-2\sqrt{a_\ell b_\ell}\right).
$$

Then for independent merged sources

$$
\boxed{D\le \sqrt{1-\exp[-K(u)-2\zeta uB_0]}+10n\beta^{3/2}.}
$$

Use $\zeta=0$ for an identical profile. The proof uses one explicit purification. Any extra restriction on the supplied detector can only lower its success.

**First take identical maps.** In one real coordinate introduce an auxiliary Gaussian variable with standard deviation $s$ for A and $t$ for B. At value $z$, the displacement is $`\sqrt a\,z/s`$ for A and $`\sqrt b\,z/t`$ for B. The auxiliary amplitude is the square root of the corresponding probability density. Tracing out the variable reproduces the required mixture. The overlap integral, using the absolute coherent-state overlap $`\exp(-\|\Delta\alpha\|^2/2)`$, is

$$
\left[(1/2+a)t/s+(1/2+b)s/t-2\sqrt{ab}\right]^{-1/2}.
$$

The auxiliary phases can be chosen pointwise to make the integrand positive. Minimize the bracket over $t/s$ and multiply the resulting overlaps for independent directions. The squared overlap is $\exp(-K)$. Trace distance is at most the pure-state distance before discarding the auxiliary system.

**Allow spread.** In the Gaussian calculation rotate the independent event coordinates orthogonally so the first coordinate is their normalized sum. It contributes the same common amplitude as above followed by the contraction $\bar U$. Use identical standard normal variables on all remaining coordinates in the two purifications. Their displacement difference $Y$ has zero mean. For each angular basis vector $e$, the sum of squared norms of the residual maps is $`\sum_j\|(U_j-\bar U)e\|^2\le n\zeta`$. Weighting by the squared differences of the input standard deviations gives $`\mathbb E\|Y\|^2\le 2\zeta u B_0`$. Conditional on the common coordinates, Jensen's inequality gives

```math
\mathbb E e^{-\|v+Y\|^2/2}\ge e^{-\|v\|^2/2-\mathbb E\|Y\|^2/2}.
```

This works even when the maps mix angular degrees. Squaring the resulting overlap and including the replacement errors proves the bound.

**A finite angular window.** For one common profile in the Gaussian limit, a receiver restricted to $2\le\ell\le10$ has $D<0.23$ at *any* strength. Indeed each logarithm above is at most

$$
\frac{(\sqrt{a_\ell}-\sqrt{b_\ell})^2}{1+2\sqrt{a_\ell b_\ell}},
$$

by rationalizing the square root and using $\log(1+x)\le x$. Drop the 1 in the denominator for a strength-independent bound on these modes. More energy can reveal one random realization more clearly without creating another sample of its distribution. For the finite independent model the Gaussian error must still be added. This ceiling does not extend to unlimited angular resolution.

### Why the separate registers beat it

The [R95 affinity calculation](../../R95/Quantum/README.md) uses vacuum, one quantum with angular degree, and higher counts in each register. At equal mean power the one-register classical affinity is at most $1-\beta B_0+\beta^2$. The vacuum contributes at most $1-\beta\bar P+\beta^2/2$, the single-quantum terms at most $\beta(\bar P-B_0)$ and higher counts at most $\beta^2/2$. Affinities multiply. Since the lesser of two probabilities is at most their geometric mean, optimal classical decoding attains

$$
p_{\rm correct}\ge1-\tfrac12 e^{-u B_0+n\beta^2}.
$$

The replay encloses $B_0$ between $5.9732\times10^{-6}$ and $5.9807\times10^{-6}$. It bounds $K(u)$ by $0.25534$ and $K(u)+2\zeta u B_0$ by $0.26491$ for the stated budget. This puts the separate and merged experiments on opposite sides of 75% at the **same expected band energy**.

## 4. Repeat one hidden history instead

Draw one of the three pairs and one orientation under the chosen law, then prepare that exact history in every emission. Even a total count, without a clock phase or angular resolution, now succeeds. Conditional on $h$ it is Poisson with mean

```math
\lambda=n^2\beta\|\bar U h\|^2\in n^2\beta[(1-\zeta)P(h),P(h)] .
```

The three values of $P$ for A are approximately $0.141567,0.134407,0.162263$. For B they are $0.135952,0.151776,0.150509$. The averages agree, but each A interval is disjoint from each B interval even with the stated spread.

For each opposing pair of intervals take the likelihood test between their nearest endpoints. Its threshold is monotone in count, so each error is worst at the nearer endpoint. The sum of its two errors is at most the Poisson affinity $\exp[-(\sqrt{\lambda_1}-\sqrt{\lambda_2})^2/2]$, by directly summing square roots of the probabilities. Accept the law of a candidate that beats all three opposing candidates, breaking any unresolved case arbitrarily. A true candidate can lose only if at least one pairwise test fails. Summing the nine affinities and dividing by six bounds the average error by less than 18%. The scale $n^2\beta$ is taken as calibrated. An unknown overall gain could make the intervals overlap.

This gain comes from duplicating the *hidden input*, including the event directions. A synchronized cloud of independently oriented decays cannot use this calculation. Nor does copying the detector's final record reproduce the input histories.

## 5. Mass, energy and the limits of the example

For the R95 smaller example, $Mc^2=hc(48\ {\rm cm}^{-1})$, $\beta\simeq4.70\times10^{-60}$. The two independent rows use roughly $2.66\times10^{64}$ parents, or $2.82\times10^{26}$ kg. The repeated source needs about $1.63\times10^{32}$ parents, or **1.73 mg**. At that same smaller mass an independent cloud has mean band count only $1.12\times10^{-28}$. Comparing either independent state to vacuum already gives $D\le2\sqrt{\mathbb E N_{\rm band}}$ between the laws.

At fixed total parent mass $\mathcal M=nM$, the independent strength is $2L\mathcal M M/(\pi m_{\rm P}^2)$ while the repeated strength is $2L\mathcal M^2/(\pi m_{\rm P}^2)$. The mean hard photon mass equivalent is $0.60\mathcal M$ under either law. The repeated draw itself uses $0.56,0.60$ or $0.64$ of that draw's parent mass. For independent unequal masses $\mu_j$ in hard photon mass equivalents, R95 bounds mean occupation by $4L\sum\mu_j^2/(\pi m_{\rm P}^2)$ conditional on energies and independent uniform rotations. Coherent alignment instead allows the corresponding bound with $(\sum\mu_j)^2$. At fixed actual **gravitational band energy**, a flat spectrum already fixes mean occupation. A quadratic enhancement cannot then be counted again.

**Backreaction matters.** With simultaneous launch the timing allowance permits radii up to $`c(100\,{\rm ns})\simeq30`$ m. The independent example has Schwarzschild radius $2G\mathcal M/c^2\simeq0.419$ m, about **1.40%** of that maximum radius. A uniform ball at the maximum radius would average $2.50\times10^{21}$ kg per cubic metre. Narrower confinement increases compactness. The point-source idealization cannot literally hold that mass at one point. Even at 30 m, self-gravity, motion, redshift, the escape of the hard radiation and the assumption of independent preparations require a dynamical model. A small fractional change to the assumed radiation states could wash out the few percentage points separating these guarantees. The calculation bounds neither those corrections nor the cost of separating event registers.

The repeated example has Schwarzschild radius about $2.57\times10^{-33}$ m. In the chosen band the emitted energy is bounded by $`125001P_* h(f_+-f_-)/L`$, about $1.18\times10^{-24}$ J, below $8\times10^{-36}$ of the available parent energy. This checks only the specified soft band. Enforcing the same hard outcome and orientation across many emitters, conserving their joint momentum including any preparation apparatus, and coherently adding amplitudes while recoil leaves no accessible which-emitter record are substantive physical assumptions. The scale comparison establishes no feasible apparatus or astronomical population.

## 6. What the replay certifies

Run **python -B check.py** with the standard library. The probabilities in the opening table use integer and rational enclosures. The final SI conversions and the elementary Gaussian comparison examples use floating point.

* The script uses the R95 Legendre power formula. Each angle cosine has fixed-point error at most $1/S$, $S=10^{40}$. For the Legendre recursion the local error is at most $5/S$ because each stored value has magnitude at most two. If the residual at step $j$ is $r_j$, the generating function of the errors is $D(t)^{-1/2}\int_0^t D(z)^{-1/2}\sum_{j\ge1}j r_j z^{j-1}dz$ with $D(t)=1-2xt+t^2$, by the three-term recurrence. The coefficients of $D^{-1/2}$ have magnitude at most one, giving error at most $5\ell(\ell+1)/(2S)$.
* For the massive leg the positive series in the R95 replay uses exact factorial ratios. The stored power of speed at order $j$ has error at most $2j/S$. Through degree 480 the accumulated error before the final scaling is at most $5\times10^{10}/S$ by bounding the integrated Legendre moment by two and summing the binomial weights. The remaining terms have ratio bounded in the absolute majorant by $0.828$. The final prefactor is below one. These give error below $10^{-27}$ in each recoil weight. The angular quadratic has three weights bounded by one and Legendre values bounded by two. Allowing $10^{-24}$ per event power covers all these errors and final rounding.
* Above degree 16,384 the R95 telescoping bound gives a tail $T<7.46\times10^{-9}$ per event. Missing terms contribute at most $T$ to $B_0$ and $2uT$ to $K$. The script rounds square roots outward, upper bounds the logarithms as in section 3 and uses rational exponential bounds. All comparisons are conditional on the radiation and statistical inputs. The code does not simulate a dense self-gravitating many-body source.
