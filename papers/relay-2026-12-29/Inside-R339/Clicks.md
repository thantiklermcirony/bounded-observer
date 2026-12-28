# A forbidden reading made from the signal itself

**Daniel John Murray · Bounded Observer · R339 · Mathematical construction for review**

[Guide](README.md) · [Why these two comparisons](Rigidity.md) · [Tests](device.py) · [Formal component](Clicks.lean)

R338 identified a special equation of motion with two timed returns against a protected reference. Here **all copies of the system evolve**. One static interaction writes a signal into two initially blank pointers. The proposed equation holds exactly when a particular joint outcome has zero probability. With a redundant readout, that equivalence holds at any strictly positive inspection time in the ideal model. Reliable detection with finite trials requires more.

## 1. The state that knows the mean

Let $H$ be any Hermitian generator on $D\ge2$ levels with energies $E_i$, including repeated eigenvalues. Put $`\mu=\mathrm{Tr}\,H/D`$, $K=H-\mu I$ and $x_i=E_i-\mu$. No energy eigenbasis or value of $\mu$ is given to the apparatus. Use $D$ equivalent copies in addressable slots. Prepare the normalized alternating state

$$
|A\rangle=\frac{1}{\sqrt{D!}}\sum_{\pi}\mathrm{sgn}(\pi)
|\pi(1),\ldots,\pi(D)\rangle
$$

in **any** common orthonormal basis. Changing basis multiplies this vector by the determinant of the basis change. This follows by expanding the determinant, or by taking the top exterior power. In particular, in the unknown energy basis there is one occurrence of every eigenvector in every term. For $S=\sum_j H_j$, with $H_j$ acting in slot $j$, one has

$$
S|A\rangle=\mathrm{Tr}(H)|A\rangle .
$$

The mean is supplied by the total energy on this state. It is never entered as a number.

This is the same signed exchange appearing in the [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). In its finite matrix realization the projection onto this line is $\Pi_D=(D!)^{-1}\sum_\pi\mathrm{sgn}(\pi)P_\pi$ where $P_\pi$ exchanges slots. For $r$ slots the trace of the analogous projector is $\binom D r$, by the alternating basis indexed by subsets of $r$ distinct labels. So $D$ is the last nonzero size. In a matrix algebra allowing these exchanges, weighting a joint read by the signed projection uses the very permutation traces in the law. Operational availability is a further assumption. This does not derive fermionic matter or the apparatus from positivity. Related states are known as supersinglets. See [Cabello](https://arxiv.org/abs/quant-ph/0306074).

## 2. One hold with two pointers

Take two qubits initialized in $|00\rangle$. Their bare energies are degenerate. Write $X_-,X_+$ for the two Pauli flips, and choose a nonzero rate $g>0$. Use the time-independent generator

$$
\mathcal H=cS+g L_- X_-+g L_+ X_+,\qquad
L_-=H_1-H_2,\qquad L_+=H_1+H_2-2S/D .
$$

Tensor identities are implicit. All three terms commute. Each carrier's bare energy and total bare energy are conserved. The readings are unchanged if a common scalar is added to $H$. In a simultaneous flip eigenbasis the carrier rates are positive for $c>2g$. The construction needs the ability to modulate copies coherently at fixed relative rates. Every coupling is a sum of carrier–pointer terms. Their layout, including access to every slot for the sum, is supplied. There is no pulse schedule during the hold.

On the branch whose first two labels are $i,j$, the pointers rotate by $u(x_i-x_j),u(x_i+x_j)$ with $u=gt$. The branches are orthogonal after resolving all carrier labels. Thus the probability that **both pointers flip** at time $t$ is

$$
B(t)=\frac{1}{D(D-1)}\sum_{i\ne j}
\sin^2(u(x_i-x_j))\sin^2(u(x_i+x_j)).
$$

The sum is over distinct indices, even if energies are equal. No average over inspection time is taken. [Clicks.lean](Clicks.lean) uses all ordered pairs, diagonal included. Its mean must be multiplied by $D/(D-1)$ here because the diagonal contributes zero.

When $K^2=qI$, every pair has either equal or opposite centered energies. At least one pointer is inactive on each branch. The double outcome is forbidden at **every** time. Conversely, use the identity

```math
B(t)=\frac{D}{2(D-1)}\mathrm{Var}_i[\cos(2u x_i)].
```

Indeed the product of the two sines is half a difference of cosines. The mean squared difference of two independent draws is twice the variance. If $0<2u\max_i |x_i|\le\pi$, cosine is injective on the corresponding absolute angles. Therefore silence in probability implies all $x_i^2$ agree. The scalar case passes as well. For positive $q$ the centered levels must occur equally often since they sum to zero.

## 3. Removing even the upper time limit in the exact decision

For either sign replace its pointer by two, with strengths $g$ and $\sqrt2 g$. Record the sign as active if either associated pointer flips. A branch with argument $z$ now activates a sign with probability

```math
f(z)=1-\cos^2 z\,\cos^2(\sqrt2 z).
```

This vanishes only at $z=0$ because simultaneous sine zeros elsewhere would make $\sqrt2$ rational. Replace each sine square in the sum by $f$. The resulting double event has zero probability at **any single unknown time $t>0$** if and only if $K^2$ is scalar. Increase $c$ to more than $2(1+\sqrt2)g$ if all rates must be positive. No time standard is needed for the decision about exact support. This replaces temporal calibration with a fixed irrational ratio of couplings in the model. The distinction between exact zeros and tiny probabilities is essential.

One pair of equally calibrated pointers can be fooled at long times. For instance a four-level spectrum $(-3,-1,1,3)$ at $u=\pi/2$ makes both sines vanish while the squared levels differ. Rationally approximated redundant rates also have revivals. Even exact irrational ratios admit arbitrarily close revivals on any finite spectrum by simultaneous approximation. No finite noisy instrument inherits an all-time error guarantee.

## 4. Finite accuracy

Use normalized Hilbert–Schmidt norm $`\|A\|_2^2=\mathrm{Tr}(A^\dagger A)/D`$ and define

```math
V=\|K^2-\mathrm{Tr}(K^2)I/D\|_2^2=\mathrm{Var}_i(x_i^2).
```

Suppose $2u\max |x_i|\le\delta<\pi$. Since $`\mathrm{sinc}\,\delta\,|z|\le|\sin z|\le |z|`$ for $|z|\le\delta$, the ordinary two-pointer readout obeys

$$
\frac{2D}{D-1}u^4\mathrm{sinc}^4\delta\ V
\ \le B(t)\le\frac{2D}{D-1}u^4 V .
$$

This follows by averaging $(x_i^2-x_j^2)^2$. It prices the cost of measuring too early. For a window use its minimum positive time in the lower prefactor and its maximum in $\delta$. The redundant event is at least as likely as the simple one.

With independent preparations and event probability at least $b$ on every trial, $n$ trials miss a violation with probability at most $(1-b)^n$. With zero events in $n$ equal independent trials a one-sided upper confidence limit at confidence $1-\alpha$ is $1-\alpha^{1/n}$. In an ideal device a single joint click rules out the law in that setting. Zero observed clicks give only a bound.

**Imperfect apparatus.** If preparation trace distance is at most $\eta$, total operator-norm error in the generator is at most $\kappa$ and classical readout changes the event probability by at most $\rho$, the probability error is at most $\eta+|t|\kappa+\rho$. Use trace-distance contraction and integrate the difference of the unitaries. With ideal preparation and readout on a truly dark input, the sharper upper bound $(|t|\kappa)^2$ follows by projecting the perturbed amplitude onto the forbidden subspace. Uncontrolled preparation errors can create false signals. [Tests](device.txt) include a state with all copies in the same basis convention but without the required exclusion.

## 5. What counts as an internal experiment?

The state and the generator use no chosen spatial direction, calibrated energy origin, detached reference or rotating pulse sequence. Preparation is costly. Applying $\Pi_D$ as a projective filter to the fully mixed product succeeds only with probability $D^{-D}$. The normalized accepted state is pure. A filter can use a uniform superposition of permutation labels, controlled permutations and an inverse transform with signs, postselecting the initial label. These controlled exchanges commute with $S$. Preparing the coherent program, collecting failures and maintaining degenerate pointer states cost resources. An ensemble of copies evolving under independent *unknown* basis conventions would spoil the identification of labels.

The interaction generally fails to commute with an individual output projector. Observation refers to one joint inspection during the hold. A readout copied to fresh memory requires physical switching or a separate recording dynamics. The pointer can subsequently reverse. See [Resources](Resources.md) for the cost of reuse and the copy bound. We do not infer the natural occurrence of a permanently recording observer from this device.

## 6. Recovering the old readings in one run configuration

Let $`P(s)=|\mathrm{Tr}\, e^{-isH}/D|^2`$ and $p=P(2u)$. With the original two pointers the minus marginal is

$$
p_-=\frac{D}{2(D-1)}(1-p).
$$

Use $\sin^2 z=(1-\cos(2z))/2$ and sum the energy differences. Thus a single-time measurement on replicas recovers the normalized spectral form factor at a relative time. An alternative experimental route to form factors is [randomized measurement](https://arxiv.org/abs/2106.15530).

If the centered spectrum is symmetric and $4u\max |x_i|<\pi/2$, its mean sine vanishes and the relevant mean cosines are positive. Put $r=P(4u)$. Expansion of the cosine variance now gives

$$
\Delta=\sqrt r-(2p-1)=\frac{4(D-1)}{D}B(t).
$$

Thus the minus marginal and the coincidence in **the same inspection basis** determine both probabilities. They still require repeated preparations to estimate. At unknown times interpret them at the actual common hold time. Combining trials with different unrecorded waits can invalidate the inversion.

For the four slow modes of R338 the energies are $\pm a,\pm b$ with $a,b\ge0$. Directly, without a short-time approximation,

$$
B(t)=\frac23\sin^2(u(a+b))\sin^2(u(a-b)).
$$

In the short regime $\Delta=3B(t)$. At pulse angles $\alpha=2ua,\beta=2ub$ the best passive guarantee in that model was $`F_*=\cos^2((\alpha-\beta)/2)`$. Hence $`B(t)=\frac23\sin^2((\alpha+\beta)/2)(1-F_*)`$. This connects a local pointer statistic in the space of copies to a bound on message preservation. It presumes access to the four-mode generator itself. R338's full finite networks only approach that generator in a controlled weak-response limit.
