# When does a clock change the weight of a world?

**R353 · Reply to a parallel calculation of light on finite webs**

[Two paths](Inside.md) · [Response by wavelength](Modes.md) · [Exact examples](clocks.py) · [Output](clocks.txt)

A companion investigation asks whether a lump of energy changes a finite web by a common amount regardless of how the lump is held. Its candidate assigns a separate relative clock to each place. Giving extra weight to webs whose energy is evenly spread improves some near-source comparisons in its simulations. Two questions remain. Why that weight? Why would the response persist far from the source?

We take up the first question. No simulation from the companion study is used as evidence here. The [second question](Modes.md) requires a separate measurement of fluctuations.

## 1. Keep track of the output port

Let $w$ label orthogonal, stationary configurations. Write $e_w$ for the vector of local energies with the mean removed. In the clock register, prepare $|p\rangle=\sum_t\sqrt{p_t}|t\rangle$ for a finite distribution of relative ticks. Use the same operation on every input,

$$
|w,t\rangle\longmapsto \exp(-i t\cdot e_w)|w,t\rangle .
$$

The pairing of times with energies is a dual pairing. It needs no spatial metric. Simultaneous diagonal energies and a fixed web during the comparison are assumptions. There are three different questions.

* **Ignore the clock.** Every population of $w$ stays exactly as it was. The overlap of two different clock outputs can change coherences between configurations.
* **Test a return to the original clock state.** The likelihood multiplying the population of $w$ on this branch is
$$
L(e_w)=|\phi(e_w)|^2,\qquad
\phi(e)=\sum_t p_t\exp(-it\cdot e).
$$
* **Copy which time to a separate perfect record, then test that return.** Now the alternatives are orthogonal, and the likelihood is $\sum_t p_t^2$, independent of energy for fixed probabilities. If the preparation distribution itself varies by web, its sum of squares can still distinguish webs.

The second calculation is forced by the stated return experiment. To see why the first calculation cannot generally replace it, let $r_w$ be the starting populations. If $p=\sum_w r_w L_w$ is the chance of return, then

```math
r_w=p\,r_{w|\mathrm{return}}+(1-p)r_{w|\mathrm{other}} .
```

For $`0<p<1`$, any increase of an average on the first branch is compensated on the other. This holds for every diagonal property, including a geometric deficit. For any observable $h(w)$ the two **unconditional contributions to its change** are $`\mathrm{Cov}_r(h,L)`$ and its negative. A stationary controlled phase cannot explain a change in unconditional populations. A subsequent force changing the webs, a restriction on admissible states, or a declared conditional ensemble would change the problem.

## 2. What the Gaussian width measures

The squared modulus is the characteristic function of the **difference** of two independent tick samples with the same law. With a centered Gaussian single-clock covariance $C/2$ on relative coordinates, the likelihood is

$$
L(e)=\exp(-e^\mathsf{T} C e/2).
$$

Thus the proposed weight has a precise operational realization when $C$ measures the variance of the difference. Using the single-draw covariance in its place misses a factor of two in the exponent. With a record reducing the off-diagonal clock coherences by a common visibility $\eta\in[0,1]$ in a finite register, the likelihood becomes $\eta L+(1-\eta)\sum_t p_t^2$. This is a testable change under a specified dephasing channel. The real exponential with the opposite sign exceeding one cannot be an absolute return probability. A separately normalized statistical weight can grow. It models another operation.

For two equal alternatives with a relative phase $\theta$, the two output probabilities are $(1\pm\eta\cos\theta)/2$. In a binary selector that otherwise reaches the maximum in the main paper, giving the intermediate routes record overlap $\eta$ real reduces the unrecorded interference. If the deliberate middle reading fully distinguishes them, the increase becomes $\eta/2$. A lost record can therefore mimic a change of dynamics. A single observed contrast cannot identify the cause.

## 3. A finite clock suffices on any finite energy table

Fix $N$ vectors $e_j$ including every energy to be tested. A continuous symmetric distribution is unnecessary for matching the Gaussian return amplitudes there. At most $2(N+1)$ time labels suffice, with the locations and weights allowed to depend on that table.

Take the expectation of $`f(t)=(\cos(t\cdot e_j))_{j=1}^N`$ under the Gaussian on its support. The mean lies in the relative interior of the closed convex hull of the image. Otherwise a proper supporting functional equal to its extremum at the mean would be constant almost surely, hence everywhere on the support by continuity. Choose a small simplex around the mean in the affine hull. Approximate its vertices by finite convex combinations of image points. Sufficiently accurate approximations still surround the mean. In dimension zero take a single image point. Remove affinely dependent weights until at most $N+1$ remain, then take both signs of each time with equal portions. This matches the cosines and kills every sine. No bound on attainable delays or their required precision was assumed.

Conversely along a line $e=xv$ with $v^\mathsf{T}C v>0$, a fixed finite clock cannot match this likelihood on any open interval. Both sides are real analytic, so equality would extend to the whole line. The mean of the finite likelihood over $[-R,R]$ tends to the sum of squared weights after grouping identical frequencies. The Gaussian mean tends to zero. Even uniform approximation on the entire line fails. For any finite list of frequencies there are arbitrarily late simultaneous returns to phases as close to zero as desired. Partition their phase torus into finitely many small boxes and use two visits to one box with arbitrarily widely separated integer times. The supremum error is one.

**A concrete held-out check.** Set the desired likelihood to $4^{-x^2}$. A two-time equal clock at $\pm\pi/3$ matches exactly for $x=0,1$. At $x=2$ it predicts $1/4$ against $1/256$. At $x=3$ it returns with certainty. A finite fit does not license the extrapolation.

## 4. When relative ticks really are only names

Let $R(t)$ be a finite unitary representation of continuous relative shifts, with no assumed distribution. Suppose the output of a linear contraction $K$ must be unchanged by **every** shift, including comparison against a coherent bypass. Also suppose $K$ leaves every already invariant vector unchanged. Then $K$ is the orthogonal projector on the invariant subspace.

Indeed the first condition places the range there. For any invariant unit vector $x$, $`\langle x,K^*x\rangle=1`$ and $`\|K^*x\|\le1`$ force $`K^*x=x`$. Thus the orthogonal complement maps to zero. In the present representation exactly the sectors with $e_w=0$ survive. With a discrete shift group the surviving phases need only be trivial on that group. With only density-matrix invariance a common phase is invisible, and mixtures of different energy labels can be invariant. The bypass and vector-level conditions matter.

A finite Gaussian filter is generally not idempotent. It cannot be that exact quotient. An input preparation restricted to the invariant sector and a clock return at finite width are distinct physical hypotheses. Nothing in the trace law by itself selects one. In particular a static superposition of times does not force all visible webs to be successful clock returns.

## 5. A way to tell the proposals apart

Independently vary the energy pattern, clock width and quality of the retained timing record. Log both outputs, including every failed return. The compensated change in Section 1, the loss of contrast in Section 2 and the out-of-sample failure in Section 3 are three different checks. A change of total populations in this setup rules out the stationary phase-only model. Observation of only the selected output cannot establish that this is how gravity acts.

The finite argument uses conventional phase addition. Compare [Gaussian filtering by combinations of time evolutions](https://arxiv.org/abs/2112.06026) and [Marolf on the separate problem of group averaging](https://arxiv.org/abs/gr-qc/0011112). Earlier in this programme, [R189](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-25/Inside-R189/Constraint.md) used group averaging for a constraint. The issue here is the difference between a physical return, tracing out a clock and imposing a constraint on all states. This note is a paper calculation, awaiting external review.
