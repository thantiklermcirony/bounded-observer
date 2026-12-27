# What the three readings miss

**Daniel John Murray · The Bounded Observer · R242 · Selection inside a wider positive family**

[Guide](README.md) · [Mixture](Mixture.md) · [Three readings](Bridge.md) · [Test calculation](selection.py)

The three-way comparison looks restrictive. It is worth trying to break that impression. There are infinitely many stable models with the same blank response, curvature combination and leading conversion into four specified material quanta. A further test distinguishes them.

## 1 · Allow different tensions inside the square roots

Keep the [mixture notation](Mixture.md). For $D>0$ set $V_D(C)=\sqrt{\det(DI-C)}$. Replace the two signal terms by an arbitrary finite sum

$$
 \sum_j (\lambda_j+\mu_j b)D_j
 -\sum_j\left[\lambda_j V_{D_j}(C)
             +\mu_j b V_{D_j}(C_\parallel)\right],
$$

with nonnegative coefficients and

$$
 \sum_j\lambda_j=\lambda,\qquad\sum_j\mu_j=1-\lambda,\qquad
 \sum_j\mu_j D_j\le T .
$$

Keep $`-a\,{\rm tr}M/2-T b`$ as before. Discard terms of zero weight. Inactive roots need no positivity test. On the common positive domain the proof of [Mixture §§2–3](Mixture.md) applies term by term. The leftover rod-area weight is $T-\sum\mu_j D_j\ge0$. Use the balanced frame of the longitudinal signal gradients, where the time norm is below each active projected tension. For signal-only roots a stricter common time bound may be needed when transverse gradients are present. Take the branch with $|t|^2<\min_j D_j$ in that frame. It includes unrestricted static tilts. In particular it contains the unit-density vacuum and the aligned tests below.

Every term has the same first signal derivative per unit weight at the vacuum. Consequently the entire blank functions $\beta(A)$, $B(A)$ and the clock and twist potentials are unchanged. In the matched flat sector, expansion of a projected term at area $A$ gives a joint determinant with coefficient $\mu_j D_j$, with gradient weights $1/H$ for each material field and $1/(B D_j)$ for each normalized signal. Its contribution to $d_{ij}$ in the mixed channel of [Bridge](Bridge.md) is $\mu_j/(BH)$. Its contribution to $e_{ijk}$ for one signal and two material labels is $\mu_j/(BH^2)$. The $D_j$ cancel exactly. Thus the three readings in that paper do not select a tension distribution. The finite biased-trajectory formula of [Clock §5](Clock.md) need not survive a distribution of distinct speeds.

## 2 · A single biased event selects one tension

At one aligned event let the signal derivatives in the time and axial directions be internally orthogonal, with squared norms $E,Z>0$. Let $E<\min_j D_j$. For an axial probe the signal block decouples from the transverse label variations since $J=0$ and the probe is longitudinal. Choose signal axes in the time and axial derivative directions. The squared speeds in a single determinant are both

$$
 r_j=\frac{D_j-E}{D_j+Z}.
$$

For the second polarization the positive coefficient of frequency squared is

$$
 w_j=(\lambda_j+\mu_j b)\frac{D_j V_{D_j}(C)}{(D_j-E)(D_j+Z)}.
$$

Indeed the differentiated principal form is proportional to $`V_{D_j}(C)\,v^{\mathsf T}(D_jI-C)^{-1}v`$ times the common wave factor. That factor has time coefficient $D_j/(D_j-E)$ and negative spatial coefficient $D_j/(D_j+Z)$. The first polarization therefore has time coefficient $w_j/r_j$. Adding the quadratic forms gives two observable squared speeds,

$$
 c_1^2=\frac{\sum w_j}{\sum w_j/r_j},\qquad
 c_2^2=\frac{\sum w_j r_j}{\sum w_j}.
$$

One is a weighted harmonic mean. The other is the corresponding arithmetic mean. With $p_j=w_j/\sum w_i$,

```math
 \boxed{\frac{c_2^2}{c_1^2}-1
 =\sum_{i<j} p_i p_j\frac{(r_i-r_j)^2}{r_i r_j}.}
```

Every summand is nonnegative. The speed function is strictly increasing in $D$ since its derivative is $(E+Z)/(D+Z)^2$. Consequently one exact agreement at one nonzero bias forces a **single** tension $D$ for all active terms. Its value is

$$
 D=\frac{E+c_1^2 Z}{1-c_1^2}.
$$

This need not equal the material tension $T$. Recovering the specific action of [Mixture](Mixture.md) requires agreement of this additional scale with $T$. A measured common speed at another bias then tests the inferred function. The argument extends to positive measures with the necessary finite integrals by using half the double integral of the same pair expression.

## 3 · What finite precision can exclude

Suppose two groups have at least normalized *time-kinetic* weights $p,q$ for the second polarization. If their squared speeds are respectively below $u$ and above $v$ with $`0<u<v`$, then the excess ratio is at least $pq(v-u)^2/(uv)$. This uses monotonicity of $r/s+s/r-2$ with the ratio $r/s\ge1$. Thus a small upper error bar restricts the product of the weights across any proposed gap. Very light tails can still evade the measurement. At zero bias every root has speed one and the entire test is blind.

Take $T=1$, $\lambda=1/2$, and an even division of each term between $D_1=3/4$ and $D_2=5/4$. All three [bridge](Bridge.md) readings agree with those of the single unit-tension model. At $E=Z=1/2$ the two constituent squared speeds are $1/5$ and $3/7$. The combined speeds differ as the [calculation](selection.txt) shows.

## 4 · What this establishes

Within a broad but expressly chosen class of positive actions, exact coincidence of both polarizations is a powerful selector. No physical principle used here requires that coincidence. Signed corrections, additional dynamical fields and a general smooth dependence on all contractions fall outside this argument. One must measure both polarizations independently. Measuring their mean and then fitting one tension could conceal the spread.
