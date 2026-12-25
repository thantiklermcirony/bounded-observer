# Can one clock count invisible fields?

**Daniel John Murray · Bounded Observer · R178 · Working mathematical paper**

[Guide](README.md) · [Formal core](PulseLaw.lean) · [Numerical and exact examples](pulse.py) · [Replay](Checks.md)

In the R177 classical construction extra fields can leave every visible history unchanged when they start constant. No direct source acts on them. Does preparing their quantum ground state restore that invisibility?

In a specified finite set of quantum modes there is a way to distinguish the models using **only a visible two-path record**. Both paths give the clock exactly the same final reading. They differ in when the clock runs fast. A field in its vacuum can retain that order. The distinction survives dropping all branch-dependent scalar phases.

Here are the two main results.

* A finite-duration experiment separates one extra field from two that agree on two ideal short-pulse response values. The return contrast is exactly 1 for one model and below 0.63 for the other. No ground-state energy offset is needed.
* With exact response coefficients and calibrated spatial modes, a hypothesis with $r$ distinct positive coupling strengths is determined against **any** finite positive competitor by $2r+1$ distinct settings. This identifies a spectrum with multiplicities, up to label rotations. Zero coupling and inaccessible modes are genuine exceptions. The coefficients are limits. Exact recovery from finitely many noisy shots is impossible without further restrictions.

The result concerns a controlled background and linearized quantum fields. Independent questions include [a finite realization of the two paths](Drive.md), [another energy-transfer model](Budget.md), [evolution on a changing geometry](Expansion.md) and [scattering of the visible field](Scattering.md).

## 1. One visible degree of freedom interrogates the vacuum

Fix an ultrastatic metric and a finite list of independent real spatial standing modes with positive wave numbers $k_\ell$. Use this same list for every real extra field. It includes multiplicities of the real basis, with no additional count for the two Fourier signs. Boundary conditions exclude the constant mode, which would not have the oscillator ground state below. In a spatially curved ultrastatic cavity the $k_\ell^2$ can simply be eigenvalues of the positive spatial operator. No Cartesian lattice enters the argument. A static background, orthogonal mode expansion and calibrated controls are inputs.

For a uniform clock $T$ with positive normal rate $\sqrt{s}$ and constant hidden background, the second variation of the R177 derivative coupling in an eigenvector of $B$ of eigenvalue $b\ge0$ gives the real mode Hamiltonian

$$
 H_s=\frac{P^2}{2m_s}+\frac{k^2Q^2}2,\qquad
 m_s=1+bs,\qquad \omega_s=k/\sqrt{m_s},\qquad [Q,P]=i\hbar .
$$

No force linear in $Q$ or $P$ appears. A time-dependent rate changes the inertia. We keep a finite physical spectrum or explicitly truncated model. This ideal sudden protocol has no claim to ultraviolet convergence.

Choose two positive squared rates $s$ and $h$, $s\ne h$. Prepare the hidden modes in the product ground state for $s$. At the start and end of each run the Hamiltonian is $H_s$. A coherent binary register selects one of two paths. Write $U_s(u)=\exp(-iuH_s/\hbar)$. The rightmost factor acts first.

| Path | Propagator | Accumulated clock reading |
|---|---|---|
| Changed setting applied first | $U_s(u)U_h(t)$ | $`\sqrt h\,t+\sqrt s\,u`$ |
| Changed setting applied last | $U_h(t)U_s(u)$ | $`\sqrt s\,u+\sqrt h\,t`$ |

For $s>h$ the changed setting is the slower one. Both paths use one excursion from $s$ to $h$ and back. Both use the same elapsed normal time, integrated reading and final rate. Reading equality alone does not erase a path record in the controller. Require that the clock, actuator and other degrees of freedom return to the same visible state apart from the binary record and known phases, or that their contribution has been independently bounded. This is substantial. A sustained change of clock rate in flat space costs control effort and may affect the metric. It is not a freely evolving homogeneous solution. A separate model with an autonomous drive is given in [Budget](Budget.md).

Prepare equal register amplitudes. If the conditional field states are $|A\rangle,|B\rangle$, the two transverse register means give the real and imaginary parts of their overlap up to a phase and sign convention. The measured visibility $V$ is their Euclidean norm, independent of the relative phase. A multiple of the identity added to either Hamiltonian cannot create a loss of visibility.

## 2. Exact echo formula

Use dimensionless vacuum coordinates of $H_s$, scaling $Q$ by $\sqrt{m_s\omega_s/\hbar}$ and $P$ by its conjugate factor $1/\sqrt{\hbar m_s\omega_s}$. Each has variance one half. A dwell at $h$ sends this pair through

```math
 \begin{pmatrix}\cos\theta & r\sin\theta\\
 -r^{-1}\sin\theta &\cos\theta\end{pmatrix},\qquad
 r=\sqrt{m_s/m_h},\qquad \theta=\omega_h t.
```

The mean occupation after the excursion is one quarter of the squared matrix norm minus one half, namely

$$
 \nu=\frac14(r-r^{-1})^2\sin^2\theta
    =\frac{(h-s)^2b^2}{4m_s m_h}\sin^2(\omega_h t).                 \tag{1}
$$

The final excess energy is $\hbar\omega_s\nu$ on **both** paths. The excitation is pair creation from an even state. A common measured mean energy on the paths does not imply agreement of the final states. The timing comparison reads their difference in phase space.

Here is a derivation of the overlap. The linear canonical map takes the initial annihilator to a combination of annihilation and creation operators with squared coefficients $1+\nu,\nu$. The transformed vacuum is killed by this linear combination. Expanding in the original number basis gives vanishing odd amplitudes. Consecutive even probabilities have ratio $(2j+1)\nu/[(2j+2)(1+\nu)]$ for the step from $2j$ to $2j+2$. Normalization by the binomial series then gives

$$
 P_{2j}=\frac{1}{\sqrt{1+\nu}}\binom{2j}{j}4^{-j}
            \left(\frac{\nu}{1+\nu}\right)^j .
$$

Acting on the initial vacuum, the first $s$ dwell on the second path contributes only a phase. The other path rotates the squeezed state by $\omega_s u$. Sum $P_{2j}\exp(-2ij\omega_s u)$ and take the modulus. Multiplying the independent real modes gives

$$
 \boxed{V^{-4}=\prod_{b,\ell}\left[1+4\nu_{b,\ell}
             (1+\nu_{b,\ell})\sin^2(\omega_{s,b,\ell}u)\right].}      \tag{2}
$$

Each factor is at least one. A mode is invisible in a particular comparison exactly when the excursion produces no excitation or the subsequent rotation is by an integer multiple of $\pi$. A single return can miss every active mode. For any fixed positive $s\ne h$ and positive $k$, any $b>0$ gives a strict loss on an open set of dwell pairs. In fact if $`0<k_{\max}\max(t,u)<\pi`$ and both times are positive, every coupled mode registers. Thus, within this class, unit visibility on that window is equivalent to no positive coupling. An arbitrarily small loss is not experimentally distinguishable from zero without a resolution budget.

A finite collection of oscillators with scalar Hamiltonians proportional to the same number operator for all settings would stay invisible too. The vacuum alone supplies no universal discovery principle. The changing ratio of stiffness to kinetic response in (1) is essential.

## 3. Reading a positive spectrum

Fix $h>0$ across settings. Put $K_2=\sum_\ell k_\ell^2>0$. For each $s$ define the log of the **measured modulus**, $A(t,u;s)=-4\log V$. Average these logs over separate dwell times $u$. Averaging complex amplitudes first would give a different experiment. Define

```math
 G(s)=\lim_{L\to\infty}\lim_{t\downarrow0}
 \frac{2}{(s-h)^2K_2 t^2 L}\int_0^L A(t,u;s)\,du.
```

Equation (1) gives $\nu=t^2 D+O(t^4)$ where
$D=(s-h)^2 b^2 k^2/(4m_s m_h^2)$. The logarithm in (2) gives $4t^2 D\sin^2(\omega_s u)+O(t^4)$ uniformly in $u$. For each fixed positive frequency the long-time mean of the sine squared is one half. These are finite sums. Consequently

$$
 \boxed{G(s)=\sum_{b>0}\frac{b^2}{(1+bs)(1+bh)^2}
      =\sum_{x>0}\frac{w_x}{s+x},\qquad
 x=1/b,\quad w_x=n_b\frac{b}{(1+bh)^2}.}                            \tag{3}
$$

Here $n_b$ is the multiplicity. There is no cancellation among fields. The calibration of $K_2$ matters for multiplicity. If it is common and unknown the spectral locations survive, while the absolute weights are uncertain. Different controlled mode lists for different species can change the interpretation of a weight. An unknown scale of the physical clock rates also changes the units of $b$.

**Finite settings theorem.** Suppose a proposed response has $r$ distinct positive inverse couplings $S$. If the data at any $2r+1$ distinct positive $s_i\ne h$ agree exactly with the proposal, no other finite positive spectrum gives those data. The competitor's size need not be bounded in advance. The theorem is about response coefficients, with the two limits just specified.

For the proof take $P(x)=\prod_{a\in S}(x-a)^2$ and $D_Z(x)=\prod_i(x+s_i)$. The weights

$$
 c_i=\frac{P(-s_i)}{\prod_{j\ne i}(s_j-s_i)}
$$

give a direct check on any response,

$$
 \sum_i c_i G(s_i)=\sum_x w_x\frac{P(x)}{D_Z(x)}\ \ge0.             \tag{4}
$$

Indeed $P/D_Z=\sum c_i/(x+s_i)$ by interpolation at the simple poles after clearing the denominator. The reference gives zero. Every positive weight of a competitor must then lie in $S$. Use the same identity with numerator $\prod_{a\in S,\ a\ne x_0}(x-a)$ to isolate the weight of any $x_0$ in $S$. This proves equality including multiplicities. The zero-coupling count cannot be found. Data need a candidate or reconstruction step. For example, fit a rational function of numerator degree at most $r-1$ and monic denominator degree $r$, check for negative simple poles and positive residues, then evaluate the unused setting. Cancel common factors before counting poles. Increasing $r$ works on exact data if a finite spectrum exists.

[PulseLaw.identify](PulseLaw.lean) formalizes this argument for arbitrary finite competing weights on their common union, with nodes $z_i=-s_i$. Positive weights and node separation are explicit. The use of squared zero factors and positive measurements is related to [nonnegative super-resolution](https://arxiv.org/abs/1804.01490). The special weights here follow from the clock comparison.

**Why one fewer can fail.** At $2r$ preassigned rational settings choose $2r+1$ different positive rational $x_j$ in increasing order. The rational function

$$
 \frac{\prod_i(s-s_i)}{\prod_j(s+x_j)}
$$

has alternating, nonzero rational residues, starting positive. Its two signs give $r+1$ and $r$ distinct locations with the same data at the specified settings. For rational $h>0$ multiply the residues by a common positive integer so every absolute residue divided by $b/(1+bh)^2$ becomes a positive integer. Thus the ambiguity occurs for actual integer counts in this model. This is a worst-case lower example for fixed settings. It does not limit other protocols or assert ambiguity for every candidate.

## 4. A finite test with two clock paths

Choose one real spatial mode per species, $k=1$, plateau $h=1$. Compare one field of coupling 3 with two fields of couplings 9 and $3/7$.

| Squared reference rate | One field, ideal $G$ | Two fields, ideal $G$ |
|---|---|---|
| $1/3$ | $9/32$ | $9/32$ |
| $7/9$ | $27/160$ | $27/160$ |
| $1/36$ | $27/52$ | $1566/2125$ |

One need not estimate derivatives to distinguish this pair. Choose $s=1/36$, $t=2\pi$ and $u=\pi\sqrt5/4$ in mode units. For $b=3$ the excursion angle is $\pi$, so $\nu=0$ and $V=1$. For $b=9$ the reference rotation is $\pi/2$, and

$$
 \nu=\frac{49}{32}\sin^2(2\pi/\sqrt{10})\ge\frac{49}{64}.
$$

The angle lies between $\pi/2$ and $3\pi/4$. The second mode can only reduce the contrast, hence

$$
 V\le (1+2\nu)^{-1/2}\le\sqrt{32}/9<0.63 .
$$

The two-field calculation gives approximately 0.519. The replay checks the result by independently multiplying real covariance matrices. This test exploits a revival. Recalculate for any other mode list, switching profile or initial state.

**A sample budget.** Estimate the two quadrature means using 900 fresh independent runs each, with binary values $-1,+1$ and stable preparation phase. Hoeffding's bound and a union bound give probability at most $4\exp(-900(0.1)^2/2)<0.045$ that either error exceeds 0.1. The modulus error is then at most $\sqrt2/10$. If the net additional visibility error of the apparatus and modeling is at most 0.03, the combined error is below 0.18. A threshold of 0.81 separates these two specific alternatives on the good event. This presupposes independent resets and a verified systematic error budget.

A separate which-path system with overlap $d$ gives visibility $|d|V$ in the product case. A changing $|d|$ could imitate a new field. A run with no change of rate does not bound loss in the driven experiment by itself. For normalized pure branch outputs with norm errors $\epsilon_A,\epsilon_B$ relative to ideal outputs with a common reset device, the change of overlap modulus is bounded by $\epsilon_A+\epsilon_B$ by the triangle inequality.

## 5. What finite data can certify more generally

For $J$ midpoint dwell times on $[0,L]$, let $G_{t,L,J}$ be the expression defining $G$ with that finite average and duration $t$. Suppose $\omega_s\ge\omega_{\min}>0$ for all measured modes and $k\le k_{\max}$. Put

$$
 d=\frac{(s-h)^2 k_{\max}^2t^2}{4h^2},\quad
 \delta=\frac{1}{2\omega_{\min}L}+\frac{k_{\max}L}{2J},\qquad
 \eta=(k_{\max} t)^2/3 .
$$

For $\delta,\eta<1$,

```math
 \frac{(1-\delta)(1-\eta)}{(1+2d)^2}\,G
 \le G_{t,L,J}\le (1+\delta)(1+d)\,G .                             \tag{5}
```

Indeed $0\le\nu\le D t^2\le d$ and $\nu\ge D t^2(1-\eta)$ by the sine remainder bound. Use $a/(1+a)\le\log(1+a)\le a$ with $a=4\nu(1+\nu)\sin^2(\omega_su)$. Then $1+a\le(1+2d)^2$. The error of the integral mean of the sine squared relative to one half is at most $1/(2\omega_{\min}L)$. Its slope is bounded in magnitude by $k_{\max}$, giving the second term of $\delta$ for the midpoint average.

For noisy contrast intervals intersect each with $[0,1]$, apply $-4\log$ with endpoints reversed and average. A lower visibility endpoint of zero gives no finite upper log bound. Apply (5) in reverse to bound $G$. If $G_i$ has absolute error at most $e_i$, the error of the left side of (4) is at most $\sum |c_i|e_i$. A strictly positive lower endpoint excludes the proposed support. An upper endpoint $U$ bounds the total omitted weight on any specified set where $P/D_Z\ge m>0$ by $U/m$. Without separation or a positive frequency floor, this can be weak or empty. Closely spaced couplings, arbitrarily weakly coupled species and sufficiently slow modes preclude a general finite-shot completeness certificate.

## 6. Scope

The finite example assumes sudden switching, vacuum preparation at each starting rate, phase stability, a matched controller and a prescribed finite set of modes. The control energies, spatial extent, high-frequency suppression, coherent reset and clock backreaction must be supplied in a real test. A discontinuity can excite arbitrarily high modes in a continuum. Sending the cutoff to infinity in this example would be invalid. [Expansion](Expansion.md) treats smooth dynamics separately. The autonomous example in [Budget](Budget.md) uses a different interaction, so it does not validate a quench apparatus.

For oscillator background see [Ramos-Prieto and collaborators](https://arxiv.org/abs/1712.08260) on time-dependent mass and [Deffner, Abah and Lutz](https://arxiv.org/abs/1001.3055) on work in a modulated oscillator. These support the physical method. The inference and numerical cases above are derived here, without a claim of priority or experimental confirmation.
