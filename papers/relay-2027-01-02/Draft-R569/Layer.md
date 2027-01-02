# What happens to a site record on the stack's own clock?

**R569 · Conditional dynamical consequence and obstruction**  
[Midpoint state and site readout](Cut.md) · [Original transfer spectrum](../Draft-R566/Fock.md) · [Checks](layer.py) · [Transcript](layer.txt)

At one instant the site readout looks like an ordinary Gaussian field. Under the stack's own unitary evolution, order matters immediately at two different times. In the large-size limit the correlation then decays, and filtered time records supply independent Gaussian contributions. The frequency spectrum has a strictly positive gap. Identifying this clock directly with the massless time reconstructed from the four-angle covariance fails.

## 1. The calculation

Use the baseline assumptions and notation of [Cut §§1–3](Cut.md), including the midpoint Slater vector $\Psi$, the fixed site projector $H$ and the observable $Z_f=d\Gamma(H\otimes K_f)/q$. Use times in layer units. The one-particle unitaries are $U(t)=T^{it}$ of [Fock §1](../Draft-R566/Fock.md), and the many-mode evolution is $\Gamma(U(t))$ up to a scalar. Define the Heisenberg observable and its centered version by

$$
 Z_f(t)=\Gamma(U(t))^\dagger Z_f\Gamma(U(t)),\qquad
 Y_f(t)=Z_f(t)-\langle Z_f(t)\rangle .
$$

Center at the actual midpoint state for the given tuple. Only at $t=0$ have we used an exact symmetry forcing zero mean. At finite size the midpoint need not be stationary.

**Theorem.** For any fixed finite list of tests and times the centered ordered moments converge in probability to the ordered Gaussian rule with two-point function

```math
 \lim\langle Y_f(t)Y_g(s)\rangle=2V(f,g)\,G(t-s),\qquad
 G(u)=\int e^{-i\omega u}\,d\nu(\omega).
```

The measure $\nu$ is positive, absolutely continuous, of total mass $\gamma$ from Cut, supported in a compact interval bounded below by $2\log(1/b)>0$. The factor $V$ is the transverse covariance of R566. Each pairing uses its two entries in the order in which they occur in the word. In particular the order of unequal times can matter even though all equal-time moments are symmetric.

For the proof put $R(\theta)=\log T(\theta)$ in an eight-mode sector. Its positive spectral projector is $P(\theta)$. Write $R=\sum_j \ell_j P_j$ using distinct eigenvalues at that angle. Define

```math
 \int a(\omega)\,d\nu(\omega)
 =
 \int_{\mathbb T^4}
 \sum_{\ell_j>0>\ell_k}
 a(\ell_j-\ell_k)\,\|P_j H P_k\|_F^2\,d\theta_{\rm norm}.
```

Bounded positive spectra of the transfer and its inverse and the sector gap give compact positive support as stated. At a fixed time the difference between $U(t)$ and its commuting proxy is $O(|t|\epsilon)$ by integration of the derivative and the logarithm bound in Cut. The near-commutation argument there applies to every continuous internal matrix symbol, including $e^{itR(\theta)}$. Consequently, after separating the two color factors, the internal symbol for the first site insertion is

$$
 H_t(\theta)=e^{-it R(\theta)} H e^{it R(\theta)} .
$$

More explicitly the difference of the actual one-particle insertion and the block multiplier $H_t$ times the color generator $K_f$ has Frobenius norm $o(q)$, hence does not affect normalized covariances. The covariance calculation of Cut §3 now uses the continuous weight
$`\mathrm{Tr}_8(P H_t (I-P) H_s)`$.
Its angular mean is exactly $G(t-s)$ by inserting the spectral projectors. The centering removes the first cumulants. All higher cumulants above degree two vanish by the bounded one-particle norm argument in Cut §1. This proves the ordered moment assertion, and the same logarithm argument gives convergence for products of exponentials at fixed exposures.

## 2. Why there is dephasing

Use the invariants $K$ and $J$ of the phase angles, with $J$ denoting the disjoint-edge quantity called $H$ in [Fock §3](../Draft-R566/Fock.md), unrelated to the site selector. With just two nonzero phase angles $\alpha,\beta$, write $a=2-2\cos\alpha$ and $c=2-2\cos\beta$. Then

$$
 K=2-2\cos(\alpha-\beta)+3(a+c),\qquad J=3ac .
$$

At $(\pi,\pi/2)$ the derivative matrix of $(K,J)$ is

```math
 \begin{pmatrix}2&4\\0&24\end{pmatrix}.
```

This minor of the full derivative is a nonzero trigonometric polynomial. Its zero set has measure zero by iterating the one-variable zero count and Fubini. Thus $(K,J)$ has rank two almost everywhere.

The positive exponents of the transfer are $E_1,E_2$, each twice. The negative exponents are their negatives with the same multiplicity. Put $h=5+b$, $d=h^2-25$ and $c_j=\cosh E_j$. From the quadratic in Fock,

$$
 c_1+c_2=h+\frac{h(4+K)}{4(d+K)},\qquad
 c_1 c_2=\frac{(1+b^2)(1+(10+b)^2)+(5h^2/2-39)K+25J/4}{4(d+K)}.
$$

The sum has nonzero derivative in $K$ because $d>4$. The product has nonzero derivative in $J$. Hence these two functions have rank two almost everywhere. At equal roots this rank would be impossible, since the nonnegative discriminant would attain zero there whereas its derivative in the product coordinate is $-4$. The gap ensures each $c_j>1$. Away from this null set the map to $(E_1,E_2)$ therefore has rank two as well.

All participating frequencies are $2E_1,2E_2$ or $E_1+E_2$. Each has nonzero differential on the full-rank set, so the pushforward of a bounded measure density by that frequency is absolutely continuous. Indeed the frequency itself may be used as one of four local coordinates and Fubini applies on a countable cover of such charts. The weighted projector entries are bounded. This proves the assertion for $\nu$, including all multiplicities. The Riemann–Lebesgue lemma now gives $G(t)\to0$ as $|t|\to\infty$.

The integrand $`w(\theta)=\mathrm{Tr}_8(PH(1-P)H)`$ is real analytic by the uniform transfer gap and a separating contour integral for $P$. It equals one at the origin and is positive almost everywhere. In an analytic coordinate box one can choose a slice where the restricted function is nonzero and apply the one-variable zero-set argument inductively to that slice and the remaining coordinate. No open box vanishes identically by analytic continuation. Also the compression $HPH$ on A is not constant. At coincidence it is $I_4/2$. At phases equal to the five fifth roots of unity the coupling sum is zero, the block $B$ in Fock is $hI$, and $P\le T$ gives an upper-hand compression at most $I_2/h$. Thus $0<\gamma<1$.

As $`G'(0)=-i\int\omega\,d\nu(\omega)`$, the derivative of the limiting commutator expectation of $Y_f(t),Y_f(0)$ is $`-4i V(f,f)\int\omega\,d\nu(\omega)`$. This is nonzero for nontrivial tests. The exact lower bound on the mean frequency is $2\log(1/b)$. At $b=3/4$ the side-16 uniform grid estimates the mean frequency as 3.72208 and $G(0.1)/G(0)$ as $0.93060-0.36331i$. The [finite comparison](layer.txt) checks 198 ordered two-time insertions directly in the growing sectors and the root identities in 66 sectors. It does not sample the full equilibrium distribution.

## 3. Independent contributions from a single history

**Separated samples.** Take a fixed number of time blocks, each with a fixed finite list of insertions. First take the large-size limit. Then move the blocks arbitrarily far apart in time. Every pairing connecting different blocks tends to zero, so all ordered moments factor across the blocks. In particular, taking one observable from each gives ordinary independent Gaussian fluctuations in this iterated limit. The same holds for their ordered characteristic functions. This statement does not assume independent input carriers. It concerns correlations of the unmeasured history. A measurement with back action or an attempted reset needs its own analysis.

**An exact idealization after filtering.** The limiting Gaussian law has a more precise time decomposition. Fix $V(f,f)=1$ and divide the process by $\sqrt2$. The covariance of two real linear combinations of its variables is then

```math
 \int p(\omega)\overline{r(\omega)}\,d\nu(\omega),\qquad
 p(\omega)=\sum_j a_j e^{-it_j\omega},\quad a_j\in\mathbb R,
```

with $r$ defined likewise. The real span of these functions is dense in complex $L^2(\nu)$ considered as a real Hilbert space, even if the allowed times are in any open interval. To see this, let $g$ be orthogonal to that span in the real inner product. The real part of $`\int e^{-it\omega}\bar g\,d\nu`$ vanishes on the interval, hence on the whole real axis by real analyticity from compact spectral support. It is the Fourier transform of half the sum of the measure $`\bar g\,d\nu`$ and its reflected conjugate. That measure sum vanishes by Fourier uniqueness, or by all its moments vanishing and polynomial approximation on a compact interval. The two supports are disjoint by the gap, so $g=0$.

In particular every such $L^2$ profile is admissible by covariance-norm completion of the limiting correlation formulas. All fixed moments pass to this completion by the Gaussian pairing rule. Write $d\nu=\rho(\omega)d\omega$. On some interval $I$ of positive length the density is bounded below almost everywhere by a positive constant. Indeed on the full-rank set at least one branch has positive weight at some point, since the total mass is positive. Its projected weight is continuous near that regular point. A small coordinate box with that branch as first coordinate supplies the lower bound by change of variables. Put $\Delta=2\pi/|I|$. The profiles

$$
 p_k(\omega)=\frac{1_I(\omega)e^{-ik\Delta\omega}}{\sqrt{|I|\rho(\omega)}} ,
 \qquad k\in\mathbb Z ,
$$

defined as zero off $I$, are orthonormal. Their filtered observables have the same ordered moments as independent standard real Gaussians. These are translates of one filter by equal time steps. The profiles $-i p_k$ supply conjugate partners. For a matching pair the two possible ordered second moments are $i$ and $-i$ respectively, while different pairs have zero cross covariance. The same process consequently gives both an independent commuting family in the limiting moment representation and order-sensitive measurements when the conjugate filters are admitted. Dense approximation by short-time histories can require very large coefficients. No finite bandwidth, duration, measurement-noise or energy budget is implicit in the completion.

## 4. A clock obstruction and scope

The connected site spectrum has a size-independent strictly positive lower bound in layer frequency. Every nonzero normalized spatial test sees the same temporal spectral shape. Identifying the layer unitary group at a fixed rate with the massless continuation from [Gauge §3](../Draft-R566/Gauge.md) would instead require frequencies arbitrarily close to zero and a dependence on spatial momentum. That identification fails for these insertions. The long-wave covariance alone could not resolve this issue.

All time claims keep times fixed until taking the size limit. At a fixed finite size there are finitely many frequencies, with arbitrarily accurate simultaneous recurrences by the pigeonhole principle on their phase torus. Permanent mixing, a prescribed finite reset time and classical memory formation do not follow. In particular the filled midpoint has been specified as a state for this calculation. Unitary evolution of the lower boundary wedge alone is a different preparation.
