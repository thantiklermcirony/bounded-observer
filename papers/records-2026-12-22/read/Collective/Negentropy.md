[All studies](../../ORDER.md) · [Original source](../../collection/Collective/Negentropy.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Is the observer learning, or repeating itself?

**The Bounded Observer · Daniel John Murray’s research programme · 22 December 2026**  
[Overview](README.md) · [Earlier manuscripts](Sources.md) · [A physical reader](Clock.md) · [Checks](Checks.md)

**Question.** The 2025 dynamics used a restoring force and a noise law. The later framework used a rule for combining bounded evidence. Can we derive the old functions from the later rule, and would seeing those functions identify the physical mechanism?

**Result.** The potential on page 50 of the October manuscript is exactly the shape of the evidence distribution for the project's earlier noisy binary reader. Its two derivatives are tied to the best estimate and the uncertainty left in that estimate. A different derivation recovers both the proposed drift and variance per round from a reversible population update. These interpretations disagree about what time means. A three-reading experiment separates a persistent outside fact from feedback that reproduces every adjacent pair. We derive a sharp ceiling of **56.25% correct from one triple** for those two mechanisms with equal prior probabilities, over every fixed binary observation channel. More independent trials accumulate evidence.

## 1. Read the old equation backwards

The [September and October manuscripts](Sources.md) tried to grow a world by births and deaths. Consider what a reader inside it must decide. A fact outside the reader has two possible signs $B=\pm1$, equally probable. Let $p_\pm$ be the laws of a reading $Y$ given that sign. Use their average $\mu$ as the reference measure and put

$$
s(y)=\tfrac12\log\frac{p_+(y)}{p_-(y)},\qquad
z(y)=\mathbb E[B\mid Y=y]=\tanh s(y).
$$

Ratios use a common dominating measure, with endpoints understood by limits. Equivalently $p_\pm(dy)=(1\pm z(y))\mu(dy)$ and $`\int z\,d\mu=0`$. Independent evidence about the **same** fixed sign has additive $s$ and bounded composition $(z_1+z_2)/(1+z_1z_2)$. Correlated evidence must use a conditional likelihood. Counting a copy as independent would create false confidence.

For a binary distribution of mean $z$, the entropy deficit relative to a fair bit, in nats, is

$$
J(z)=\tfrac12[(1+z)\log(1+z)+(1-z)\log(1-z)] .
$$

It gives $`J'(z)=\mathrm{atanh}\,z=s`$ and $J''(z)=1/(1-z^2)$. The mean of $J(z(Y))$ is the mutual information $I(B;Y)$. These are the binary specialization of [Bounded Composition, §3.1](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/capstone/00_front.md). They concern a calibrated distribution. A confident wrong model can assign itself a high $J$.

**What fixes the chart?** Additivity alone permits a choice of scale, and a generic bounded law need not use a hyperbolic tangent. Here it comes from the ratio of the two probabilities and the choice of posterior mean. Neither the substrate nor a metric on space entered.

## 2. The exact match to the 2025 potential

Use the [physical reader's Gaussian sign model](../Physical-Reader/Survival.md). With independent readings of mean $B$ and variance $\sigma^2$, let $M$ be their average and $A=N/\sigma^2$. Then $M\mid B$ is Gaussian with mean $B$ and variance $1/A$. Expanding the two squares gives

$$
p_A(m)=\sqrt{\frac A{2\pi}}e^{-A(m^2+1)/2}\cosh(Am),\qquad
U_A(m)=-A^{-1}\log p_A(m)+\mathrm{constant}
=\tfrac12m^2-A^{-1}\log\cosh(Am).
$$

This is **October Eq. 237**. Bayes' rule gives the following equalities.

| October expression | Exact reader interpretation |
|---|---|
| $\tanh(Am)$ | Best squared-error estimate of $B$ |
| $`-U'_A(m)=\tanh(Am)-m`$ | Correction from the reading to that estimate |
| $D(m)=\mathrm{sech}^2(Am)$ | Conditional variance of $B$ |
| $`U''_A(m)=1-A D(m)`$ | Curvature of the negative log density in the stated normalization |

The Gaussian reading $M$ ranges over the real line. The posterior $z$ is bounded. October Eq. 236 used a bounded population mean. Extending the same function to a different domain explains its shape, without identifying the physical variables. Here $A$ is the precision of a record. The old identification with a network coupling would require another argument.

At $A=1$ the density changes from one central peak to two emerging peaks. For $A>1$ the positive extremum solves $`m_*=\tanh(Am_*)`$. The two peaks can arise from acquiring enough information about a fixed hidden alternative. A photograph of the two peaks cannot establish a physical field with two stable phases.

### The continuous-time law actually implied by accumulating information

Choose the explicit measurement process $`dX_t=B\,dt+dW_t`$ at unit precision rate. The integrated evidence has $s=X_t$, $M_t=X_t/t$ and $A=t$. The innovation $`d\widetilde W_t=dX_t-z_t\,dt`$ is Brownian in the observation history. It has zero conditional drift and unit quadratic variation. Itô's rule gives for $t>0$

$$
dz_t=(1-z_t^2)d\widetilde W_t,\qquad
dM_t=\frac{\tanh(tM_t)-M_t}{t}dt+\frac1t d\widetilde W_t .
$$

In logarithmic precision time the second drift has exactly the old force, with a changing $A$ and noise amplitude $A^{-1/2}$. The calibrated posterior itself is a martingale. A universal drift toward stronger beliefs would violate that property for a fixed hidden fact. Applying Itô again gives

$$
\frac{d}{dt}\mathbb E J(z_t)=\tfrac12\mathbb E(1-z_t^2).
$$

This is the binary [information–estimation identity of Guo, Shamai and Verdú](https://arxiv.org/abs/cs/0412108). A precise interpretation of negentropy emerges. With new independent evidence the expected gain is paid for by a reduction in uncertainty about a specific outside variable. Changing a belief without receiving new evidence cannot increase its mutual information with that variable.

## 3. When the same law describes an interacting population

Take $N$ binary sites, signed mean $x$, and an update during which each site is redrawn independently with the same positive probabilities given $x$. Write $\theta(x)$ for half the log odds of a plus. No interaction shape has been specified. With $y=2k/N-1$ the new mean,

$$
P(x,y)=\binom Nk\frac{e^{N\theta(x)y}}{[2\cosh\theta(x)]^N}.
$$

Require equilibrium detailed balance for this step. The log ratio of a triangular cycle to its reverse is

$$
N[\theta(x)(y-z)+\theta(y)(z-x)+\theta(z)(x-y)] .
$$

It vanishes on every triangle precisely when $\theta(x)=A x+h$ on the allowed grid. Setting two vertices to $-1,1$ proves necessity. Conversely

$$
\pi(x)\ \propto\ \binom{N}{N(1+x)/2}e^{Nh x}[2\cosh(Ax+h)]^N
$$

makes $\pi(x)P(x,y)$ symmetric. Exchange of the two signs forces $h=0$. This is a finite mean-field instance of work on [reversible probabilistic cellular automata](https://doi.org/10.1103/PhysRevLett.55.2527). See the [formal cycle proof](../../collection/Collective/Feedback.lean). Detailed balance is a substantive assumption. Away from it, triangular log ratios measure the exact departure from this affine rule within the stated class.

Now the old drift and fluctuation are simultaneous consequences.

```math
\mathbb E[y-x\mid x]=\tanh(Ax)-x,\qquad
N\,\mathrm{Var}(y-x\mid x)=1-\tanh^2(Ax).
```

**These equalities are per update.** They recover the two functions in October Eqs. 239–240. They do not justify the stochastic differential equation in Eq. 238. If each site instead independently refreshes at rate one using the current mean, the upward and downward jump rates for steps of size $2/N$ are

$$
b=\tfrac N4(1-x)(1+f),\qquad d=\tfrac N4(1+x)(1-f),\qquad f=\tanh(Ax).
$$

This has exactly the same drift, but the variance per unit time is $2(1-xf)/N$. At the centre the two prescriptions differ by a factor of two at equal drift normalization. The ratio changes away from a fixed point. A constant change of clock need not reconcile them.

There is a stronger check. For *any* single-step redraw as above, discard one intermediate state $Y$ between $x$ and $Z$, and let $f(Y)=\mathbb E[Z\mid Y]$. Conditional on $x$,

```math
N\,\mathrm{Var}(Z)=1-(\mathbb E Z)^2+(N-1)\mathrm{Var}(f(Y)).
```

The last term is strictly positive when $N>1$ and the feedback varies on the intermediate support. **Skipping one observation destroys the independent-redraw form.** An observer who sees only the endpoints must account for a common hidden influence. This also forbids a nonconstant, strictly positive family of independent-redraw kernels closed under doubling the update interval at $N>1$. It does not exclude a different continuous dynamics with correlated intermediate sites.

### How the two potentials fit

Set $F_A(x)=J(x)-Ax^2/2$. If $P_x$ is a binary law of mean $x$, direct subtraction gives

$$
F_A(x)-A U_A(x)=D_{\rm KL}(P_x\Vert P_{\tanh(Ax)})\ge0
$$

with the displayed zero constants for $U_A,F_A$. Equality occurs precisely at self-consistency. In fact for the discrete deterministic map $x\mapsto y=\tanh(Ax)$,

$$
F_A(x)-F_A(y)=D_{\rm KL}(P_x\Vert P_y)+\tfrac A2(x-y)^2 .
$$

Thus the decrease has a definite sign for $A\ge0$. The finite simultaneous-update stationary negative log weight per site approaches $J(x)-\log\cosh(Ax)=F_A(x)+A U_A(x)$ up to an additive constant by the binomial entropy formula. Interpreting $U$ by itself as the population's stationary barrier misses that counting contribution.

At finite $N$ all transition probabilities are positive. Without a continuing connection to $B$, repeated redraws forget the initial sign. A stable deterministic fixed point, a long-lived finite memory and continuing acquisition of evidence are different physical claims.


## 4. The middle reading makes the difference

Here is a controlled way to ask whether the observer is learning from a persistent fact or reproducing the pattern of its own last observation. Hold the channel $p_\pm$ of §1 fixed. Test two completely specified histories.

* **Persistent sign.** Draw one fair $B$. Emit three conditionally independent readings from it.
* **Feedback.** Start the same way. After each reading, draw a new sign from the posterior given that reading **alone** and use it to produce the next reading. Throw away the previous sign. This is a one-sign resampling experiment, separate from the $N$-site model.

Under both histories a single reading has law $\mu$. The full density of two consecutive readings relative to $\mu^2$ is $1+z_1z_2$ in either order. In feedback this follows by summing over the redrawn sign. Integrating either end gives one, so the marginal stays fixed.

For three successive readings relative to $\mu^3$, expansion gives

$$
L_{\rm fixed}=1+z_1z_2+z_2z_3+z_1z_3,\qquad
L_{\rm feedback}=(1+z_1z_2)(1+z_2z_3).
$$

Subtract them.

```math
\boxed{L_{\rm fixed}-L_{\rm feedback}=z_1z_3\,(1-z_2^2).}
```

**Whatever the middle reading leaves uncertain is exactly what allows the first reading to tell us more about the last.** In particular a perfect middle record removes the difference. If no reading carries any signal there is no difference either. With a genuine intermediate channel we can statistically separate the histories. Two measurements with a skipped update also suffice, provided we know the gap. Calling three the minimum means a *consecutive* block without skips.

### The best test and its ceiling

Put $q=\mathbb E_\mu|z|$ and $\rho=\mathbb E_\mu z^2$. With equal prior odds for the histories, choose persistence when the endpoint estimates have the same sign and feedback when they disagree. Ties are arbitrary. The middle interaction is required but we may discard its value for this one-triple decision. Integrating the larger likelihood gives

```math
P_{\rm correct}=\tfrac12+\tfrac14\int |L_{\rm fixed}-L_{\rm feedback}|\,d\mu^3
=\tfrac12+\tfrac14 q^2(1-\rho)
\le\tfrac12+\tfrac14\rho(1-\rho)
\le\tfrac9{16}.
```

The first inequality is the nonnegativity of the variance of $|z|$. Both are equalities exactly when $|z|=1/\sqrt2$ almost surely. A binary symmetric channel with probability $(1+1/\sqrt2)/2$ of reading the sign correctly attains the **56.25%** ceiling. [Three.lean](../../collection/Collective/Three.lean) checks the finite calculation. The argument above extends to general observation laws by taking the two densities relative to their mixture.

For the Gaussian record in §2, $q=2\Phi(\sqrt A)-1$, with $\Phi$ the standard normal distribution function. The gain over chance is $q^2 I'(A)/2$. A numerical search on $[0.05,6]$ gives a peak at $A\simeq1.005634$, with **55.2386%** accuracy. At the October value $1.05$ it is **55.2344%**. The peak is close to the splitting of the density at one. The two conditions are different and there is no universal equality.

### A reader already in the project

In the [six-position instrument](Clock.md) the training pair obeys $y=\sigma u+d+3e$ modulo six, with unknown direction $\sigma=\pm1$, offset $d$ and independent error bit $e$. Use the sign

$$
Y=(-1)^{y-u}=(-1)^d(-1)^e .
$$

The unknown direction and the selected input disappear. This reads the **parity of the calibration**. Either hold it fixed through three trials, or resample its parity from the most recent sign's posterior before the next trial. In the second experiment draw the rest of the offset independently conditional on that parity. Score only the signs. For error probability $1/5$, $q=3/5$ and $\rho=9/25$.

| Observable | Persistent calibration | Feedback |
|---|---:|---:|
| Positive reading | 50% | 50% |
| Two neighbours agree | 68% | 68% |
| First and third agree | **68%** | **56.48%** |
| Correlation at separation $k\ge1$ | $0.36$ | $0.36^k$ |

This is an internal check available to either of the two matter models. The sign test deliberately throws away the information that distinguishes those models. It tests the reference they use. One triple gives **55.76%** accuracy.

**Protocol for a blinded demonstration.** Choose one mechanism for the whole batch by a fair coin. Prepare 190 independent triples, with fresh uniform offsets for each triple. Calibrate the error rate separately and lock it before scoring. Verify the marginal and adjacent counts against the prescribed law. Record the number $K$ of endpoint matches. Report persistence for $K\ge119$. The equal-prior success probability is

```math
\tfrac12\{\Pr_{\mathrm{Bin}(190,0.68)}(K\ge119)
+\Pr_{\mathrm{Bin}(190,0.5648)}(K<119)\}=0.950187328 .
```

This is the first batch size reaching 95% for this **endpoint count** rule. It is a design calculation, with no experimental data or significance claim. A likelihood test retaining full triples can use additional information across repetitions. Overlapping windows, drift, hidden shared noise or an estimated error rate would require a new analysis. Other histories can reproduce the same three-reading statistics. Passing this test alone cannot establish that a real-world cause is unique.

## 5. Repair the old barrier before interpreting the times

The October calculation near Eqs. 236–240 uses $A=1.05$. Its potential has

```math
U_A(x)=\tfrac12(1-A)x^2+\tfrac{A^3}{12}x^4+O(x^6),\qquad
U_A(0)-U_A(m_*)\sim \tfrac{3(A-1)^2}{4A^3}\quad(A\downarrow1).
```

The barrier vanishes quadratically at the transition. Substitution gives **0.001684133** at 1.05. Using 0.525 exaggerates it by a factor of about 312. At zero the curvature is $-0.05$ and at the positive minimum it is $0.094293877$. The draft’s switching-time estimate cannot be retained.

For an explicit alternative we can avoid barrier approximations altogether. Take 450 sites in §3, construct the full 451-by-451 transition matrix, and keep the positive-to-positive block $Q$. The mean steps before first reaching a nonpositive mean solve $(I-Q)T=\mathbf1$. Start at the grid point nearest the positive minimum.

| $A$ | $`m_*`$ | $`U(0)-U(m_*)`$ | Initial plus count | Mean updates |
|---:|---:|---:|---:|---:|
| 1.05 | 0.370706 | 0.001684 | 308 | 290.837 |
| 1.1025 | 0.508161 | 0.006357 | 339 | 17,870.765 |

A five per cent increase in the coupling multiplies this mean by about 61.45. From zero at $A=1.05$, the scaled variance is one after a single round and 2.094705 after two. The [calculation](../../collection/Collective/feedback.py) and [results](../../collection/Collective/feedback.txt) check the matrix moments and the skipped-update correction at every starting count. The reported times are model updates to a first crossing. No conversion into seconds or identification with a biological event has been derived.

## What survived the return to first principles?

The old potential has two exact routes back into the framework. One route asks what can be inferred about a signal. The other asks how a population reinforces itself. They share a fixed-point equation and disagree about the source of order. An observer must therefore ask **what survives when I break the feedback path and leave the outside signal intact?** This question gives a controlled experiment and places a limit on the answer obtainable from a short record. It leaves the choice of substrate and its physical clock open.
