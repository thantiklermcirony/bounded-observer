# Can testing only right angles certify the whole scale?

**R333 · Written derivation for review** · [Guide](README.md) · [Exact checks](calibrate.py) · [Output](calibrate.txt) · [Algebra in Lean](Sharp.lean) · [Axioms](Sharp-log.txt)

Take the signs of a common random linear probe on two nonzero vectors. Isotropic probes disagree with probability equal to the angle divided by $\pi$. Can the reader check this law by testing only a single separation?

## Statement

In real inner product dimension at least three and finite, let the probe direction have any fixed probability law $\mu$ on the unit sphere independent of the test pair. For unit $u,v$ at angle $\theta$, write $p(u,v)$ for disagreement probability. Average squared error over uniform rotations of the frame,

$$
D_\theta^2=\mathbb E_R\left(p(Ru,Rv)-\theta/\pi\right)^2.
$$

Then for every separation

$$
D_\theta^2\le (16/7)D_{\pi/2}^2.
$$

The coefficient is best possible across these dimensions. Exact right-angle calibration forces the uniform distribution of unoriented axes. Ties have zero mass over frames by Fubini even with fixed atoms. This is a mean square statement across orientations. It offers no uniform error bound on a particular pair. The dimension counts independent comparisons, with no inference about spatial dimensions.

In dimension two take the probe angle density $(1+\varepsilon\cos(4\phi))/(2\pi)$ for $0<\varepsilon<1$. Every orthogonal disagreement set has probability half. Two opposite wedges of width $\pi/4$ centred at zero and $\pi$ have total bias $\varepsilon/(2\pi)$.

## Proof on the two-sphere

Use surface probability measure and orthonormal spherical harmonics. Write $`\mu_n=(\int\overline{Y_{nj}}\,d\mu)_{j=-n}^n`$. Let $h$ indicate disagreement for the unrotated test, with degree component $h_n$. Its mean is $\theta/\pi$ by azimuthal length. Schur orthogonality on the degree $n$ irreducible rotation spaces gives

```math
D_\theta^2=\sum_{n\ge1}\frac{\|\mu_n\|^2\|h_n\|^2}{2n+1}.
```

Indeed the rotational average of a rank-one coefficient matrix conjugated by rotations commutes with every rotation, so is scalar with the same trace. Cross terms between inequivalent degrees vanish. This proves the formula first for finite expansions. Jensen and Fubini give $`\|\int g(R^{-1}x)d\mu(x)\|_{L^2(R)}\le\|g\|_{L^2(S^2)}`$, justifying the limit for general measures.

Use height $t$ above the plane of the pair and azimuth $\phi$ in that plane. Only even degrees $n=2m$ occur by antipodal symmetry. The two opposite intervals of width $\theta$ give azimuthal coefficients of magnitude $|\sin(k\theta)|/(\pi k)$ at orders $\pm2k$, zero at odd orders. The constant part contributes no positive degree. For Legendre polynomial $P_n$ with superscripts indicating ordinary derivatives, set

```math
I_k=\int_{-1}^1(1-t^2)^k P_n^{(2k)}(t)\,dt,\qquad
W_k=\frac{(n-2k)!}{(n+2k)!}\frac{I_k^2}{k^2}.
```

The normalized harmonics contribute $\sqrt{(2n+1)(n-2k)!/(n+2k)!}$, the height measure contributes $1/2$ and there are two signs of the order. Consequently

```math
\frac{\|h_n\|^2}{2n+1}=\frac1{2\pi^2}\sum_{k=1}^m W_k\sin^2(k\theta).
```

Integration by parts gives $I_1=4$ since $P_n(\pm1)=1$ and $\int P_n=0$. Put $`B=\int_{-1}^1 t(1-t^2)^k P_n^{(2k+1)}(t)\,dt`$. Integration by parts and the Legendre equation differentiated $2k$ times give respectively

$$
I_{k+1}=2(k+1)B=2(2k+1)B-(n-2k)(n+2k+1)I_k.
$$

Thus $I_{k+1}/I_k=(k+1)(n-2k)(n+2k+1)/k$ for $`1\le k<m`$. With $c_j=\binom{2j}j/4^j$ this gives

$$
\frac{W_{k+1}}{W_k}=\frac{(n-2k)(n+2k+1)}{(n-2k-1)(n+2k+2)},\quad
W_k=A_n c_{m-k}c_{m+k},\quad
A_n=\frac{16}{(n-1)n(n+1)(n+2)c_{m-1}c_{m+1}}.
$$

Expand the generating function $(1-ze^{i\theta})^{-1/2}(1-ze^{-i\theta})^{-1/2}$ and compare the coefficient of $z^{2m}$ at zero angle and at $\theta$. The difference is $1-P_{2m}(\cos\theta)=4\sum_{k=1}^m c_{m-k}c_{m+k}\sin^2(k\theta)$. Hence

```math
D_\theta^2=\sum_{n=2,4,\ldots}\frac{A_n\|\mu_n\|^2}{8\pi^2}(1-P_n(\cos\theta)).
```

For $x\in[-1,1]$, three unit vectors can have all mutual inner products $|x|$. By the addition theorem, applying $P_n$ entrywise to their Gram matrix gives a positive semidefinite matrix. Test the all-ones vector and use evenness to obtain $P_n(x)\ge-1/2$. At zero, $P_{2m}(0)=(-1)^mc_m$. Except for $n=4$ this is at most $35/128$ for positive even degrees. Thus $(16/7)(1-P_n(0))-(1-P_n(x))\ge9/56$ there. For $n=4$ the difference equals $5(7x^2-3)^2/56$. Summing proves the bound. The positive probability density $1+2P_4(e\cdot x)$ relative to uniform area has just the fourth nonconstant degree and attains equality at $\cos^2\theta=3/7$.

If $D_{\pi/2}=0$, every positive even harmonic moment vanishes. Polynomials are dense in continuous functions on the sphere. Thus the antipodal symmetrization is uniform. Odd directional bias is invisible.

In higher dimensions sample a uniform three-plane and then a uniform pair in it at the desired separation. Project each probe to that plane and normalize. Almost surely zero projections have zero mass by Fubini. Apply the inequality and average. Exact calibration makes almost every projected axis law uniform. To conclude globally, a hyperplane carrying positive mass would cause a discrepancy on an open set of pairs of arbitrarily small angle. Tilt its normal in opposite directions along a generic tangent vector. A positive mass on the hyperplane has tangent component bounded away from zero, so disagreement persists under small changes of the pair. This contradicts zero error for almost every pair. With ties now null, continuity gives the angle rule everywhere. Divide the probe by its component on a fixed axis. The distribution function of any tangent projection of the result is obtained by comparing that axis with the tangent vector minus a multiple of the axis. Uniqueness of a law from its one-dimensional projections finishes the argument.

[Finite readers and a measurable test](Finite.md) · [Where the middle enters](Middle.md)

The expansion is a written proof. [Sharp.lean](Sharp.lean) checks the recurrence algebra, comparison given the mode bounds and values, and finite weighted sums. Background includes [harmonics and addition](https://dlmf.nist.gov/14.30), [generating functions](https://dlmf.nist.gov/18.12) and [Bilyk and Lacey on wedge discrepancy](https://arxiv.org/abs/1511.08452). Here the comparison concerns two fixed separations. Priority has not been established.
