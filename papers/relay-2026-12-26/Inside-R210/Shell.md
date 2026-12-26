# Can a single room identify a Lorentzian mass shell?

**Daniel John Murray · The Bounded Observer · R210 · Research draft**

[Guide](README.md) · [Detector comparison](Pair.md) · [Conserving laboratory](Clock.md) · [Arithmetic in Lean](Shell.lean)

One can use the mass in the detector formula only after establishing a dispersion law. Here we reverse the order. First ask whether the field and its measured second variations obey **any** exact relation with a nonzero constant term. If they do, causality and an open set of stable translations force the quadratic form, including its signature, to be of massive Lorentzian type. The measurements select its coefficients. The observer does not need to draw a Euclidean sphere of wave numbers or assume boosts.

The extra condition is real and falsifiable. Even a sum of two free scalar fields of different masses in one instrument usually fails it. Boundedness alone gives no reason that every available field should pass.

## 1 · Premises and record

Choose one time direction and $d\ge1$ independent spatial displacements in a real translation space. Write their dual coordinates as $(E,k)$ and use the pairing $Et-k(x)$, with $k$ a covector. Use an auxiliary coordinate norm for estimates only. Use the following assumptions.

* A nonzero real field channel has a tempered positive vacuum spectral measure $\mu$ in this translation space. Use the connected two-point function, after subtracting the vacuum mean. The measure is supported at $`E\ge c\|k\|`$ for some $c>0$. Equivalently for this purpose, the generators $H-u\cdot P$ are nonnegative on the channel for all $u$ in an open neighborhood of zero. This costs much less symmetry than a prescribed group of boosts.
* The vacuum commutator, whose spectrum is $\mu(p)-\mu(-p)$, has compact spatial support on each compact interval of time, uniformly on that interval. Finite propagation suffices. Its boundary shape is unspecified. We require no equal-time canonical commutator.
* A room permits real test functions smeared against the same channel and access to quadratic vacuum moments of their real linear combinations. In a field formulation these are norms of the resulting vacuum vectors. In a sign-restricted laboratory one can use the even cosines in [Pair](Pair.md). Access is an assumption about the instrument.

Pick one real smooth compact spacetime test $f$ inside the room with $\widehat f$ nowhere zero on real momenta. Here is a construction. Convolve a real smooth bump of nonzero integral with its reflection, giving a test $h$ supported close to zero with nonnegative transform positive near zero. For $j\ge0$ sum the integral-preserving rescalings of $h$ to width $2^{-j}$ with positive coefficients $2^{-j^2}$. All derivative series converge uniformly. The Fourier transform is a sum of nonnegative terms and for each finite momentum some term is strictly positive. A small initial support suffices. This particular exact test is an ideal control. We discuss imperfect smearing below.

In four spacetime coordinates take eleven channels, with Fourier multipliers

$$
 b(p)=(1,E^2,Ek_1,Ek_2,Ek_3,k_1^2,k_1k_2,k_1k_3,k_2^2,k_2k_3,k_3^2).
$$

These are just $f$ and its ten second derivatives with the appropriate real signs. With real coefficient vector $z$, the norm squared is $z^TG z$ where

```math
 G=\int b(p)b(p)^T|\widehat f(p)|^2\,d\mu(p).
```

The 11 diagonal variances and the 55 pair-sum variances determine this real symmetric matrix by polarization. There are 66 **settings of second moments**. This statement gives no bound on repetitions. For a general centered channel,
$2(1-\langle\cos(\lambda X)\rangle)/\lambda^2\to\langle X^2\rangle$ at small strength, by dominated convergence. For a centered Gaussian the variance already equals $-2\log\langle\cos(\lambda X)\rangle/\lambda^2$ at any fixed nonzero strength. More generally an exact candidate zero can be checked by cosine means equal to one at two incommensurate strengths for the combined self-adjoint variable. The zero sets of the two nonnegative losses intersect only at zero. This last test still requires exact means.

## 2 · The conclusion

Suppose $G$ has a null vector with first component nonzero. Normalize it, absorbing factors of two, so the polynomial it represents is

$$
 Q(E,k)=aE^2+2b(k)E+C(k,k)-1
$$

with $b$ linear and $C$ symmetric. Then $a>0$ and there are a linear drift $u$, a positive-definite quadratic form $A$ on covectors and $m>0$ such that

```math
 Q/a=(E-u(k))^2-A(k,k)-m^2,\qquad
 \sqrt{A(k,k)}\ge |u(k)|+c\|k\|.
```

The support of $\mu$ is exactly the full upper sheet

$$
 E=u(k)+\sqrt{m^2+A(k,k)} .
$$

All quadratic null relations among these settings are multiples of this one. The form of the metric in energy and momentum coordinates is now fixed by the record up to the overall convention for mass units. In the chosen normalization $m^2=1/a$. This is the zero-wave-number energy in those coordinates. No claim that it is the minimum over all momenta in a tilted frame is required.

## 3 · Proof

**Support.** Positivity and the nowhere-zero transform imply $Q=0$ on the entire support of $\mu$. Central reflection preserves $Q$. The commutator spectrum $\sigma=\mu-\mu^-$ is supported on the same zero set. It is nonzero since the two supports can intersect only at the origin, excluded by the constant term.

For any smooth compact time test $\chi$, the distribution in $k$ obtained by integrating $\widehat\chi(E)d\sigma(E,k)$ is an entire spatial Fourier transform, hence a real analytic density on real $k$. This follows by pairing the compactly supported spatial distribution with the exponential and differentiating on its support. If any open patch of spatial momenta misses the support for all energies, every such density vanishes on the patch and therefore everywhere. Varying $\chi$ would give $\sigma=0$. Thus the spatial projection is dense.

**Why a genuine rest term is required.** If $a<0$, the maximum over $E$ of $aE^2+2b(k)E+C(k,k)$ is of order $`\|k\|^2`$ near zero. The required value one is impossible in an open patch. If $a=0$, near zero every point on the support must have $`|E|\ge c_1/\|k\|`$ for some $c_1>0$, or the patch is empty. For any $\chi$ above, the integral of the absolute value of its analytic density over $`\|k\|<r`$ is $O(r^N)$ for every $N$. Indeed the Fourier transform of $\chi$ is rapidly decreasing there in energy, and the positive tempered measure $\mu+\mu^-$ is integrable against a sufficiently large inverse power of $`1+|E|+\|k\|`$. An analytic function with a first nonzero Taylor term of degree $l$ would instead have integral of its absolute value of order $r^{d+l}$. Thus every such density vanishes identically. This again contradicts $\sigma\ne0$.

**The two roots.** Complete the square with $u=-b/a$, $A=u^2-C/a$ and $m^2=1/a$. The discriminant $m^2+A(k,k)$ is nonnegative everywhere by density. Scaling $k$ shows $A$ is positive semidefinite. The two roots $E_\pm=u\pm\sqrt{m^2+A}$ are therefore distinct and real analytic everywhere.

At first the commutator measure might use only fragments of the roots. Decompose it into the two graph measures. Their projected signed measures are locally finite because the roots are bounded over compact momentum sets. At any fixed $k_0$ choose two compact time tests whose Fourier values give a nonsingular two-by-two matrix on the two distinct energies there. A short bump and its translate with different phase factors suffice. Locally inversion expresses both graph densities as real analytic functions of $k$. These descriptions agree on overlaps by uniqueness of measures. Since reflection swaps the graphs and changes the sign of $\sigma$, neither graph density is identically zero. Each therefore has the whole spatial momentum space as closed support.

Near zero $E_+$ is positive. It cannot cross zero, since a point with $E=0$ and $k\ne0$ lies outside the closed union of the two stability cones. Hence $\mu$ supplies the entire upper sheet and its reflection the entire lower one. Applied at $k$ and $-k$, stability gives

```math
 \sqrt{m^2+A(k,k)}\ \ge\ c\|k\|+|u(k)|.
```

Rescale $k$ by a positive parameter and let it tend to infinity. This proves the asserted bound and positive definiteness. The homogeneous part of $Q$ has one positive and $d$ negative directions by the change of variable $E\mapsto E-u(k)$. The spatial form used in this change was obtained from the correlations.

**Uniqueness.** Any second null polynomial in the measured span vanishes on the upper sheet, and by central reflection also on the lower. At each $k$ subtract the multiple of $Q$ that cancels the leading coefficient in $E$. The remainder has degree at most one in $E$ and vanishes at the two distinct roots. Thus it vanishes identically. [Lean](Shell.lean) checks scalar consequences along rays and the two-root arithmetic. It does not establish the support or analytic continuation steps.

## 4 · What an observer can try to disprove

* **A second channel.** Keep the inferred normalized form $(E-u)^2-A$ fixed. Fit only a constant in another nonzero channel. The best constant in weighted squared error is its weighted mean, and the residual is the weighted variance. A strictly positive residual refutes exact agreement for that channel if the assumptions and calibrations hold. Separate fields can each pass the first test with different forms and still have a common finite propagation bound. A product of two free fields with different signal speeds is an example.
* **Failure at two masses.** If the measure is a positive combination supported on two distinct massive shells, a quadratic passing both would have to be a multiple of both normalized equations, impossible. A field with multiparticle spectral measure on an open set also fails. The test selects a channel carrying a sharp dispersion.
* **The stability hypothesis matters.** Independent oscillators at each spatial point with common frequency $m$ have local commutator proportional to $\sin(mt)\delta(x)$. They pass $E^2=m^2$ with $A=0$. Arbitrarily large momenta at fixed energy preclude an open set of stable motions.
* **The propagation hypothesis matters.** Keep only the positive spectrum $E=\sqrt{m^2+k_1^2-k_2^2}$ inside a small compact momentum patch about zero with smooth positive weight. Stability on an open set of motions still holds. The commutator has spatially analytic tails and fails the bounded-support hypothesis. An indefinite spatial form is then possible.

For a time-of-flight check use wave packets of the selected branch with group velocity $v=\nabla_k E$. In matrix notation $v-u=A k/\sqrt{m^2+A(k,k)}$. Therefore

$$
 (E-u(k))^2\big[1-(v-u)^T A^{-1}(v-u)\big]=m^2.
$$

The [one-arm test](Pair.md) in coordinates with zero drift and $A=I$ predicts a mass independent of the choice of illuminated velocity bins. In tilted coordinates the derivative along the drift replaces the laboratory time derivative. The detector proof uses free dynamics and calibrated gains. The spectral support result alone does not guarantee those controls.

## 5 · The practical boundary

If $`\|\widehat G-G\|_{\rm op}\le\eta`$ and $z$ is any unit coefficient vector, including one selected from these data, then its true residual is at most $z^T\widehat Gz+\eta$. The fraction of weighted spectral mass with $|z\cdot b|\ge h$ is at most

$$
 \frac{z^T\widehat Gz+\eta}{h^2 G_{00}} .
$$

The normalization can use a separately established lower bound for $G_{00}$. This says little about regions suppressed by $\widehat f$. A tiny second species, a near-degenerate pair or a component outside a reliable band can evade any chosen tolerance. An ordinary compact test also works if its transform is nonzero almost everywhere for the relevant measure. No finite sample establishes an exact zero by rounding.

What has been inferred is a relation in the vacuum spectral measure. If a field formulation also supplies a common domain, localization and vacuum separation for the smeared equation, the vacuum norm identity for every smearing promotes the equation to an operator relation on that domain. Without those assumptions we make only the support claim. Even an exact support identity leaves normalization, weights, interactions of other channels and the existence of the measured null relation open.

For a related stronger symmetry input, [Bros and Epstein](https://arxiv.org/abs/hep-th/0204118) use microcausality and energy positivity in all Lorentz frames to constrain dispersion laws. Here only an open set of stable generators and bounded propagation are supplied. The additional measured input is the quadratic null relation. No implication that the two sets of hypotheses are equivalent is intended.
