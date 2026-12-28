# Where the missing error goes

**Daniel John Murray · The Bounded Observer · R319 · Exact detector calculation**

[Guide](README.md) · [Interactive detector](index.html) · [Construction](Parity.md) · [Spectrum check](legendre.py) · [Output](legendre.txt)

The parity construction has an exact sum rule. For a weak clock pattern of wave number $k$ and $d$ fields, write $P_d$ for the Legendre polynomial of degree $d$. On **one affected tangential type** the sum of the $P^2$ excesses of any complete real orthonormal set of channel detectors is

```math
 \boxed{\mathrm{tr}\,H(k)=1-P_d(\cos(k/2))^2.}
```

The other affected type gives the same number. The remaining two tangential types have zero excess in the construction. This is a statement about a static energy response as a function of a supplied profile. It is exact in $k$ for the weak-source coefficient. The appearance of a Legendre polynomial here comes from a finite combinatorial identity. It supplies no evidence of an underlying physical sphere.

## 1. One omitted direction

Use [the notation of the construction](Parity.md), with $n=0,2,\ldots,2d$ on the affected grid. The $d+1$ dimensional space contains the $d$ real orthonormal columns of the sampling isometry $U$. Let $w$ be the last unit column, perpendicular to them, with entries $`\sqrt{p_n/2}\,L_d(n)`$. The matrix $Z=\mathrm{diag}(e^{ikx_n})$ applies the phase of each sample. For each real unit detector $u$,

$$
 u^\top H(k)u=|w^\top Z Uu|^2 .
$$

Completing the orthonormal basis gives $`\mathrm{tr}\,H=1-|w^\top Zw|^2`$. The characteristic function of the single missing direction determines the total.

By the factorial definition of the binomial coefficients, for $n=2j$,

```math
 \binom{2d}n[t^d]\,(1-t)^n(1+t)^{2d-n}
 =\binom{2d}d[t^n]\,(1-t^2)^d .
```

One can check this by counting two subsets of sizes $n,d$ in either order with sign $(-1)^{\text{intersection size}}$. Thus

$$
 w_{2j}^2=4^{-d}\binom{2j}j\binom{2d-2j}{d-j}.
$$

The offsets are $j-d/2$. Summing the generating series of $w^\top Zw$ over $d\ge0$ gives

```math
 \frac{1}{\sqrt{1-t e^{ik/2}}\,\sqrt{1-t e^{-ik/2}}}
 =\frac{1}{\sqrt{1-2t\cos(k/2)+t^2}} .
```

The first equality uses the binomial series. The last expression is the [Legendre generating function](https://dlmf.nist.gov/18.12.E11). Extract the coefficient of $t^d$ to prove the sum rule. For $`0<k<\pi`$ the modulus is strictly less than one because all the weights are positive and adjacent phases are different.

## 2. A fixed detector and a tuned detector are different experiments

Put $a=U^\top Zw$. The real and imaginary parts of $a$ are orthogonal because

$$
 a^\top a=w^\top Z^2w-(w^\top Zw)^2=P_d(\cos k)-P_d(\cos(k/2))^2
$$

is real. Also $`a^\dagger a=\mathrm{tr}\,H`$. The real response matrix is the sum of the outer products of these two real vectors. Its only possible nonzero eigenvalues, counting absent directions as zeros, are

$$
 \lambda_{\rm re}=\tfrac12[1+P_d(\cos k)]-P_d(\cos(k/2))^2,\qquad
 \lambda_{\rm im}=\tfrac12[1-P_d(\cos k)].
$$

At $d\ge3$ one can therefore select a real detector orthogonal to both at **any one chosen wave number** and miss the error completely at this order. Fix the detector first and test arbitrary sufficiently long patterns and the [dimension theorem](Parity.lean) prevents perfect concealment. This order of choices matters in an experimental design.

## 3. Exactly what each detector reads

For the polynomial basis use $C=\binom{2d}d$ and define $a_j$ for $`0\le j<d`$ by

```math
 a_j=\sqrt{\frac{2C}{\binom{2d}j}}\,
 [t^j]\left[t\cos(k/2)-\tfrac i2(1+t^2)\sin(k/2)\right]^d .
```

To derive this expression put the polynomial generators at $t$ and $z$ inside the phase-weighted binomial mean. With $\theta=k/4$ the full mean is

```math
 [\,\cos\theta(1+tz)-i\sin\theta(t+z)\,]^{2d}.
```

Its parity-signed counterpart exchanges the constant and linear coefficients in $z$. Their middle coefficients at degree $d$ are therefore identical. Adding them selects the even nodes with doubled weights. Dividing by the two normalization factors gives the displayed formula. The error of detector $j$ is $|a_j|^2$. This gives a stable way to calculate the first channel even when it is too small to recover by subtracting nearly equal quantities.

For fixed $d$, expanding the formula shows that the first channel loses order $k^{2d}$ and the last loses order $k^2$. Reading more channels reveals exactly where the missing leading coefficient is. The [interactive plot](index.html) compares the individual terms and their sum. A comparison across $d$ changes the number of fields and the sampling radius. This tests mathematical models. No physical measurement has been made.
