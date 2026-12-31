# Certifying an untimed read window on a finite ring

**R474 · [Main argument](Main.md) · [Three-state calculation](packet.py) · [Strip calculation](finite.py) · [Rebuild](README.md)**

A stationary wave is not a finite record. We use a different calculation for the two finite claims. It retains the original unitary, including interference around the ring. The proof bounds a measurement taken once, with the exact sampling tick unknown inside a specified interval.

## 1. The exact two-column evolution

Use the invariant double ring from [Main](Main.md) or [Strip](Strip.md). Let $m$ denote its length. Keep one conserved spin sector on the one-dimensional carrier, leaving two spin components per site. The physical state has the form
$$
 \Psi_t=V F_t+S V G_t.
$$
The two columns have Gram matrix with identity diagonal and off-diagonal $H=V^\dagger SV$. Since $T_1=T_2=I$, $`\|H\|\le (2+1+1)/8=1/2`$. Thus

```math
 \tfrac12(\|F_t\|^2+\|G_t\|^2)\le\|\Psi_t\|^2\le
 \tfrac32(\|F_t\|^2+\|G_t\|^2).
```

We prepare states in this invariant subspace. Other initial states need not lie in it. Multiplying by $W$ gives the exact coefficient step

```math
 \binom{F_{t+1}}{G_{t+1}}=
 \begin{pmatrix}a+H&b-iH\\-a&b\end{pmatrix}
 \binom{F_t}{G_t},\quad a=(1-i)/2,\quad b=(1+i)/2 .
```

All entries commute. Its determinant is one and trace is $1+H$. Equivalently
$$
 \boxed{G_{t+2}=G_{t+1}+H G_{t+1}-G_t,\quad F_t=iG_t-(1+i)G_{t+1}.}
$$
Tracking two arrays of integers is enough. In particular $`\|G_{t+1}\|\le(\|F_t\|+\|G_t\|)/\sqrt2\le\sqrt2\|\Psi_t\|`$. This holds also for a reconstructed pair before its next approximate update.

For $G=(u,v)$, the two components of $8HG$ are $d_z u_z+B_z v_z-v_{z+1}$ and $B_z u_z-d_z v_z-u_{z-1}$ as in [Resonance](Resonance.md). The **physical** weight at site $z$ is

```math
 p_z=\|F_z\|^2+\tfrac78\|G_z\|^2+
        \tfrac18(|u_{z-1}|^2+|v_{z+1}|^2)+2\,\mathrm{Re}\, F_z^\dagger (H G)_z .
```

Only the third moving route shifts location. The incoming neighbour terms in this formula matter. [A separate full-state replay](direct.py) compares 41 steps including launch in each of two small rings, using all 20 components and every possible memory string, with no two-column reduction in the reference dynamics.

## 2. Finite preparations

[prepare.py](prepare.py) defines two pairs of integer arrays $G_0,G_1$. The preparation is the corresponding $\Psi_0$ divided by its exact norm. All subsequent bounds are for the integers generated, so they do not depend on the accuracy of an ideal pulse approximation. The algorithm uses integer square roots and a binary grid of step $2^{-100}$ to choose a reproducible tapered envelope. It takes the real and imaginary parts separately.

| Input | Three-state recorder | One stationary bit |
|---|---:|---:|
| Physical ring length | 7,180 | 1,920 |
| Packet centre, sites numbered from zero | 2,560 | 640 |
| Taper half-width $n$ | 512 | 128 |
| First device site or strip start | 3,584 | 896 |
| Detector sites or bit boundary | 3,584, 3,591, 3,592, 3,594, 3,595 | 855 to 856 |
| Incident wave number | $\pi/2$ | $\arccos(3/4)$ |
| Spin sector $s$ | $+1$ | $+1$ |
| Integer amplitude scale | $2^{37}$ | $2^{29}$ |
| Centre time $t$ | 46,080 | 13,708 |
| Guard $r$ | 256 | 64 |

The seed is a cosine-squared taper on $`|z-z_0|<n`$ times a right-moving plane-wave spinor. Its second array approximates multiplication by $e^{i\theta(E/8)}$. The one-site extension of the support in $SV G_0$ still lies wholly in the common incident lead. Thus the full normalized launch is independent of the alternative field. All detector and source initializations are in basis states in the one-dimensional examples.

## 3. Integer errors and overflow

Write $\widehat H$ for the coefficient approximation used for updates. With $Q=23184$, $P=51841$, we have $P^2-5Q^2=1$. Thus $`0<P/Q-\sqrt5<1/(4Q^2)`$. The three-state calculation uses $d=\pm P/(3Q)$ on active sites, giving $`\epsilon=\|\widehat H-H\|\le1/(96 Q^2)`$. All other terms are exact. For the strip set $D=2^{25}$. The [interval routine](strip.py) bounds sines and cosines by repeated half angles and complex products. Each rounded coefficient differs by at most $2/(3D)$. The Pauli matrices multiplying the two coefficient errors anticommute and square to identity, so $\epsilon\le1/(8D)$.

Each update rounds $H G_{t+1}$ to the integer grid after applying the approximate coefficients. There are $4m$ real entries. A half-unit per entry gives Euclidean norm at most $\sqrt m$. If $`\|G_{t+1}\|\le C`$, then the error in $G_{t+2}$ is at most $\sqrt m+\epsilon C$. This changes the reconstructed next state only through the first column by a factor of modulus $\sqrt2$. Thus with
$$
 \delta=\tfrac32\left(\lceil\sqrt m\rceil+\epsilon C\right)
$$
the unnormalized state error is at most $t\delta$ by unitarity and telescoping. We deliberately allow more than $\sqrt2$.

For any region, the weight formula evaluated with $\widehat H$ is in error by at most $\epsilon$ times the summed local squared norms of $F,G$. Indeed only an onsite cross term has changed. These comparisons use unbounded Python integer sums and rational arithmetic. Let $u$ be an upper bound on the initial squared norm. For the three-state case $C=2^{45}$, for the strip $C=2^{35}$. Both programs check

```math
 2(\lceil\sqrt u\rceil+t\delta)^2<C^2 .
```

The coefficient norm inequalities now close the induction through the last time. Each signed array entry is smaller in absolute value than the cap. The largest scaled stencil including rounding allowance is bounded by $10QC+24Q$ and $5DC+4D$ respectively. These and the additions of previously stored arrays fall inside signed 64-bit range. The proof is in unscaled integer units. No accumulated floating-point trajectory is used. [Selected inequalities](Mirror.lean) cover reconstruction budgets, linear drift and the angular approximation.

## 4. One calculation certifies many possible reading times

For each answer choose the lifted position region in which the intended mark is present. In the tape test choose only sites beyond **all** the detectors or before **all** of them on the appropriate sheets. For the bit choose the appropriate half of its double ring. Remove a guard of $r$ sites at each end before summing. Each of $W,W^\dagger$ moves by at most one site. Over $r$ ticks in either direction the guarded subspace therefore maps inside the correct region. For a unitary, the projection onto the whole correct region dominates the transported projection onto the guarded subspace. Interference from the complement cannot invalidate the lower bound.

If $l$ is a nonnegative integer lower bound on the approximate guarded norm, then for each tick between $t-r$ and $t+r$ the success probability of the normalized state is at least
$$
 \frac{(l-t\delta)^2}{u},\qquad l>t\delta .
$$
The programs compare this rational value to the stated thresholds before formatting any decimals.

| Test | Window, inclusive | Conservative joint or bit lower bound |
|---|---:|---:|
| Five cells, positive input | 45,824–46,336 | 0.97108550 |
| Five cells, negative input | 45,824–46,336 | 0.97151779 |
| One bit, full turn | 13,644–13,772 | 0.99868332 |
| One bit, return | 13,644–13,772 | 0.99333865 |

[Three-state transcript](packet.txt) · [Strip transcript](finite.txt) · [Direct replay](direct.txt)

An independent random time in the interval has the same lower bound. This does not say that a sequence of invasive readings leaves the subsequent probabilities unchanged. An apparatus that reads only at an arbitrary unknown tick outside this interval is not certified. No laboratory noise, decoherence or preparation error is included in the numbers.
