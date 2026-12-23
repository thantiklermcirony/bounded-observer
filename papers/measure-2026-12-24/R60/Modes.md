# Local comparison of the incoming quantum fields

[Energy calculation](Work.md) · [R59 modes](../R59/Volume.md) · [Regular launch](../R59/Regular.md)

This note proves the two estimates used in Work §3. The comparison is for the smooth compact switches and **regular** R59 launch on the two specified tori. A bare instantaneous covariance is not substituted for the Hadamard state. All bounds are local to a fixed compact set in the physical chart, with a fixed buffer large enough for the propagation in question. Bounded smooth kernels means bounded in each fixed $C^j$ norm, with constants allowed to depend on $j$.

**Lemma.** At $s=-1/3$ each scalar's symmetric two-point Cauchy kernel, including its mean product, differs from the reference below by

```math
 \left(\langle (Q+HP)^2\rangle+\frac{\eta A(\tau)}{2\pi\tau}\right)
       \begin{pmatrix}1&0\\0&0\end{pmatrix}
       +\text{a bounded smooth kernel}.
```

The rows and columns correspond to position and chart velocity. The memory and probe have zero cross kernel, since they are independent and the latter is centered. On the final free slice the switched-minus-unswitched reference stress is $O(|\theta|)$ in every fixed derivative norm, uniformly as $\tau\to\infty$, for $|\theta|$ in a bounded interval.

## 1. Reference and comparison strategy

The physical chart torus has sides $`(a_*,\sqrt\tau,\sqrt\tau)`$ and volume $`V=a_*\tau`$ at the end. Take the same metric on the chart from $s=-1$ through the trial. Extend it smoothly back to the static flat metric by $s=-2$ using a fixed smooth homogeneous cutoff between the positive metric factors, keeping the metric uniformly nondegenerate. Use a unit mass in the static past switched smoothly to zero before $-1$. These interpolations and all their derivatives can be bounded independently of late $\tau$. Use independent massive ground states there. This is the reference. The same construction on a sufficiently large **fixed** auxiliary torus will be convenient in §5.

The actual incoming state can first be compared with a free state evolved from the regular launch with no writer. Once the writer is off, the free and written two-point functions have smooth difference on the same free future. In fact the smooth normally hyperbolic couplings propagate Hadamard form, and the two free states have the same commutator. Choose the common free slice strictly after the writer ends. The local singular parts cancel. On a common spacelike Cauchy slice distinct points are spacelike separated, so the difference of all four Cauchy kernels there is smooth on the entire compact product. Free propagation of this smooth difference backwards to the endpoint $T$ preserves smoothness. See [Sahlmann and Verch, Theorems 5.5 and 5.8](https://arxiv.org/pdf/math-ph/0008029#page=25) and the [R59 hypotheses](../R59/Regular.md).

The Fourier coefficients of this difference at $T$ decrease faster than every power in both indices by integration by parts. Its uniform-uniform contribution replaces the free mean square by the written one. The other components stay bounded with derivatives. For each nonzero comoving index the [free transfer bounds](../R59/Volume.md) give a position bound $C/\sqrt{t\Omega}$ times the input scaled oscillator norm and a chart derivative bound $`C(1+\Omega/a_*)/\sqrt{t\Omega}`$, where
$$
 \Omega(t)=\sqrt{(2\pi n)^2+(2\pi |j| a(t)/\sqrt t)^2},
 \qquad (n,j)\in\mathbb Z\times\mathbb Z^2 .
$$
Higher chart derivatives introduce at most polynomial weights in the initial indices, uniformly on the finite chart. Since $\Omega$ stays bounded below and $`\Omega/a_*`$ grows at most linearly in the indices there, even a mixed uniform factor of order $H$ is harmless against $1/\sqrt\tau$. Uniform velocities are of order $`1/(a_*\tau)`$ in the chart. Replacing the input time logarithm by $H$ costs a vanishing smooth error. The same reasoning covers the finite adjustments of the initial oscillator covariances. It remains to compare the homogeneous, diagonal mode sums.

## 2. Low physical frequencies

Use angular physical wave vector

```math
 k=(2\pi n/a_*,2\pi j/\sqrt\tau),\qquad K=|k|.
```

For $`0<K\le1`$ the reference contributes a uniformly bounded kernel with derivatives. Its unit-mass past supplies bounded Cauchy coefficients at bounded physical frequencies, the elapsed chart time is bounded, and the number of modes is $O(V)$ with weight $1/V$ in the kernel. The reference zero mode is bounded too.

For the actual free field with $j\ne0$, the same transfer estimates as above bound each low-frequency contribution, including first velocity kernels, by $C/(V K)$. Any fixed number of spatial derivatives has bounded multipliers. Since $K\ge2\pi|j|/\sqrt\tau$, summing over $`O(a_*)`$ longitudinal indices and $0<|j|\le\sqrt\tau/(2\pi)$ gives $O(1)$ by the two-dimensional shell sum. A very large number of modes is therefore harmless **away from the line $j=0$**.

On that line $n\ne0$, the covariance in the scaled oscillator coordinates is $(\eta/2)(I+O(1/|n|))$, uniformly at late times. This follows from the finite auxiliary past estimate in Regular and the integrable potential $1/(4t^2)$ in the longitudinal modes. Hence for the position kernel the contribution is

```math
 \frac{\eta}{2\pi t}\sum_{1\le n\le a_*/(2\pi)}
 \frac{\cos(2\pi n(X_1-X'_1)/a_*)}{n}+O(1/t).
```

The remainder remains $O(1/t)$ under fixed chart spatial derivatives. Replacing the cosine by one on the fixed compact set costs $O(1/t)$ since $|1-\cos z|\le z^2/2$. Any positive derivative order on the cosine has at least one factor $`n/a_*`$ and makes the sum bounded before division by $t$. A chart velocity has instead a frequency factor $`O(n/a_*+1/(ta_*))`$, with the same conclusion up to a bounded error. The harmonic sum equals $A(\tau)+O(1)$. Replacing $t$ by $\tau$ changes the result by $`O((1+A)/(a_*\tau^2))`$. This proves exactly the additional constant kernel in the lemma from low frequencies.

## 3. The high-frequency comparison must be uniform

At $K>1$ the raw position sum diverges. We compare the two regular states **before** summing. Here are details of a diagonalization estimate to control all orders, rather than relying only on a first-order estimate of particle mixing.

For a single mode in area coordinates let $`Y=\sqrt t\,\phi`$ in the era after launch and use the corresponding transverse scale in the auxiliary past. The equation has the form
$$
 Y''+(\Omega^2+q)Y=0 .
$$
Here $q=1/(4t^2)$ after launch and is smooth with all derivatives bounded on the finite extension. Extend $\Omega$ using the smooth homogeneous metric as in Regular. On the fixed chart use the same equation with derivatives in $s$, frequency $`\Omega/a_*`$ and residual $`q/a_*^2`$ where the two metrics agree. In orthonormal Fourier modes the chart variable is $`\sqrt{a_*}Y`$ and its derivative $`Y'/\sqrt{a_*}`$, so the scaled pair is identical.

In both past extensions include the nonnegative auxiliary mass term in the squared frequency, removing it from $q$, so that in the static past the positive frequency is exact and $q=0$. Write $\omega$ for this frequency in the time variable being used. In the overlap $\omega$ equals $\Omega$ in area units and $`\Omega/a_*`$ in chart units. For the history starting at launch, with time parameter $u$ in area units, we have
$$
 \omega(u)\ge c K\sqrt\tau,\qquad
 \left|\partial_u^l\omega(u)\right|/\omega(u)
      \le C_l(1+\max(u,0))^{d_l}
$$
on the entire history from the finite static start to the input slice, for all sufficiently large $\tau$. Indeed $a/\sqrt t$ is bounded below by a positive constant, and $|(2\pi n,2\pi j)|\ge K\sqrt\tau$. The derivative estimates follow by differentiating the squared frequency. A useful stronger bound for the construction is that for each finite number of derivatives
$$
 \frac{(1+\max(u,0))^d}{\omega(u)}
 \le C_d/K .
$$
This last inequality does **not** follow merely from the first lower bound for unrestricted $d$. For $n$ providing at least half the squared physical frequency one has $`\omega\ge K a_*/\sqrt2`$. Otherwise $|2\pi j|\ge K\sqrt{\tau/2}$ and $a(u)/\sqrt u$ eventually exceeds every polynomial. These alternatives also show that for all fixed $d$ and $N\ge1$

```math
 \int_{\rm history}\frac{(1+\max(u,0))^d}{\omega(u)^N}\,du
 \le C_{d,N}K^{-N}.
```

For the local reference history the corresponding estimates hold with bounded coefficients on a fixed chart interval. This split is important for a pulse placed arbitrarily late.

Set $z_\pm=(\sqrt\omega Y\pm iY'/\sqrt\omega)/\sqrt2$. The generator is $D+B$ with $D=\mathrm{diag}(-i\omega,i\omega)$, off-diagonal entries of order zero from $\omega'/\omega$ and $q/\omega$, and diagonal remainder of order minus one. Here order $-l$ means bounded by a polynomial in time times $\omega^{-l}$ with the same order under any fixed number of time derivatives. Use the following finite recursion.

1. If the current off-diagonal part is $B_o$ of order $-l$, set $`X_{ij}=-(B_o)_{ij}/(D_i-D_j)`$ for opposite signs and zero otherwise. It has order $-l-1$. Substitute $z=e^X\tilde z$.
2. The new generator is $e^{-X}(D+B)e^X-e^{-X}(e^X)'$. The term $[D,X]$ cancels $B_o$. The commutator with $B$, terms starting with $[[D,X],X]$, and the differentiated exponential all have order at most $-l-1$. This follows from the integral remainder for conjugation and the derivative integral of the exponential. All their multipliers are bounded by the supremum estimate above. The diagonal remainder stays of order minus one.
3. Iterate until the off-diagonal generator has order $-N$. All changes of basis are the identity in the static past. Evolution in the final basis differs by $O(K^{-N})$ from diagonal propagation, by variation of constants and the integral estimates. The diagonal phases have modulus one before the integrable order-minus-one terms are included. Their corrected moduli and inverse moduli are bounded independently of the read time.

Each step uses only instantaneous coefficients and their derivatives. It also commutes with constant changes of time unit and canonical rescaling, since both generator and frequency acquire the same time conversion factor. Thus the final basis matrices for the two histories **agree exactly** on their common free chart at the input. The relative map between the two static oscillator spaces obtained by evolving one forward and the other backward has off-diagonal blocks $O(K^{-N})$. It preserves the canonical form $\Sigma=\mathrm{diag}(1,-1)$.

If $U\Sigma U^\dagger=\Sigma$ with bounded $U$ and off-diagonal $O(K^{-N})$, then $UU^\dagger-I=O(K^{-N})$ by the block equations. The initial static vacuum has symmetric covariance proportional to the identity in this basis. Returning to the common input slice therefore gives the same difference estimate in scaled coordinates for every $N$. Undoing the coordinate scaling and taking any fixed number of spatial derivatives costs only a polynomial in $K$. With Fourier weights $1/V$ these estimates sum uniformly. Indeed the number of physical frequencies with $K\le L$ is bounded by $CV(1+L)^3$ for $L\ge1$. This proves the high-frequency part of the input lemma. It also explains why a crude instantaneous Gaussian vacuum, instead of the regular preparation, would leave a gap in this argument.

## 4. A fixed region suffices to estimate the reference response

To estimate the reference's own switched-minus-free stress we can use a **fixed auxiliary torus** large enough to contain the causal past of the entire affected region over the finite reference history. Its initial massive ground-state kernel differs from the large chart torus kernel there by a uniformly smooth term. Indeed both are image sums of the unit-mass flat vacuum. The zero image cancels. Choose the fixed sides larger than twice the diameter of all input sets. All further images are then a fixed distance from coincidence, with summable exponential decay for every derivative. This also handles the Cauchy velocities. Equivalently the position kernel away from zero is obtained by integrating the Gaussian heat kernel times $u^{-1/2}e^{-u}$, with spatial factor $\exp(-|X|^2/(4u))$. The velocities use spatial derivatives and the mass. The exponential tail follows by splitting the exponent and using $u+|X|^2/(4u)\ge |X|$.

Propagate the smooth difference on a slightly larger chart, inserting smooth cutoffs outside the required causal domains. The difference of its switched and free outputs is $O(|\theta|)$ in all fixed derivative norms by differentiating in $\theta$ and using hyperbolic energy estimates in each variable. The chart coefficients remain bounded in all derivatives and uniformly hyperbolic. Only the fixed-torus reference now requires a singular-kernel estimate.

## 5. Uniform smoothness after the two evolutions meet again

On the fixed torus use $Y$ rescaled by the transverse scale as before, with covariant velocity $D_sY$. Their first-order equations contain the same bounded rotation $\theta p h J$ acting on both entries. Use the positive diagonal Fourier frequency $\omega_n(s)$ obtained by adding a smooth positive low-frequency floor to the squared principal frequency, equal to the actual unit mass on the static past. One may use a constant floor of one and subtract the surplus in the residual. All $\omega_n$ are comparable to $\langle n\rangle=1+|n|$ and their derivatives bounded by constants times $\langle n\rangle$. The scaled positive and negative coordinates again give $D+B$. The perturbation is now a matrix of order zero in spatial frequencies. For example, multiplication by $h$ introduces the rapidly decaying coefficients $\widehat h(n-m)$ times a square root of a ratio of frequencies, bounded by a polynomial in $1+|n-m|$.

Here are the needed operator estimates. For $l\ge0$ call a matrix of order $-l$ one satisfying, with every fixed number of time derivatives and up to one parameter derivative,

```math
 |B_{nm}|\le C_{j,l}\,(1+|n|+|m|)^{-l}(1+|n-m|)^{-j}
```

for every $j$. Finite field and sign indices are implicit. Products add orders by convolution and the triangle inequality, absorbing polynomial weights in the rapid off-diagonal decrease. More explicitly for an intermediate index $r$, a factor $(1+|n|+|m|)^l$ on the first matrix can be moved to $(1+|n|+|r|)^l$ at a cost $(1+|m-r|)^l$, and conversely for the second matrix. For order-zero exponentials use the row and column absolute sum norms weighted by $(1+|n-m|)^j$. They are submultiplicative and finite for every $j$. Thus the exponentials are of order zero, and extracting their first factor proves $e^X-I$ has the order of $X$ for nonpositive order. Matrices of order $-l$ map $H^q$ boundedly to $H^{q+l}$ for every fixed $q$ by the same weighted estimates.

Use the recursion of §3 on the opposite sign blocks only. The divisor is now $\pm i(\omega_n+\omega_m)$, never a difference of nearly equal frequencies. Its reciprocal gains one order with derivatives. The order of $[D,X]$ is exactly controlled by the defining cancellation. The transformed same-sign remainders may stay of order zero, which suffices on this **finite** interval. The identities can first be differentiated on smooth data. Exponentials of the changes of basis preserve each Sobolev space. Conjugation of the unbounded diagonal uses the integral conjugation formula with the bounded first commutator. All estimates are uniform in the chart family and for the indicated range of $\theta$.

After $N$ steps omit the off-diagonal term. The remaining block propagators and inverses are bounded on every fixed $H^q$ by variation of constants about the diagonal Fourier phases. This holds also for first parameter derivatives, since the principal diagonal is independent of $\theta$. Restoring the off-diagonal term changes these maps by bounded operators $H^q\to H^{q+N}$, also with a parameter derivative, by Duhamel's formula. At the two ends the basis changes are identical between switched and free evolutions, as the pulse and all derivatives vanish there. At the static start they are the identity.

Write $P_\theta$ for the propagator from the static start through the final slice. Then $U=P_0^{-1}P_\theta$ takes switched data forward and then back by the free evolution. The common final changes of basis cancel in this product, so only terms with a smoothing remainder can contribute to the opposite-sign blocks. In the initial scaled basis its off-diagonal blocks are smoothing to arbitrary order with a bounded parameter derivative. They vanish at zero coupling and hence are $O(|\theta|)$ in each smoothing norm. The symplectic identity still holds because the covariant momentum is canonical, the connection is skew, and the initial and final data are in common free frames. Using $U\Sigma U^\dagger=\Sigma$ as before, the difference $UU^\dagger-I$ is smoothing and $O(|\theta|)$, including the diagonal blocks, where the correction is quadratic. In this calculation adjoints have all required Sobolev bounds by duality. This is the difference in the symmetric covariances up to the scalar factor $\eta/2$. Free propagation to the final slice preserves the estimate. Smoothing of arbitrary order gives all fixed kernel derivative bounds by taking $H^{-q}\to H^q$ for sufficiently large $q$ and applying to delta functions and their derivatives. This proves the reference estimate, and completes the lemma.
