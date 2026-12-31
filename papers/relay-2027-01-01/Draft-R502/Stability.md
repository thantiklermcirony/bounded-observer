# What a small error says about an unknown clock

**R502 · Quantitative supplement to [the order theorem](Order.md)**

Exact agreement identifies a common time unit with an exception for whole periods. Can the same experiment give a useful guarantee when the error is small? It can certify the joint prediction along the sampled history. Separating clock error from motion error needs extra information.

## A guarantee for the combined prediction

Assume the tested Hermitian signs $A_1,\ldots,A_m$ are orthonormal in normalized trace and span an invariant space for the candidate commutator. For example, test the full Pauli basis of the visible factor. The candidate acts by a real skew matrix $B$, with $D_j=\sum_i A_i B_{ij}$. Let $`b=\|B\|_{\rm op}`$ and $S=\sum_j S_{A_j}$. Use the path vectors defined in [the proof](Order.md) and regard the list $`F(u)=(v_{q(u)}(A_j))_j`$ as columns. Write $`F_0=(v_0(A_j))_j`$ for the reset columns and use the sum of column squared norms for the squared Hilbert–Schmidt norm. The reset may be nonstationary.

The exact integral score says $`r(u)=F(u)-F_0-\int_0^u F(s)B\,ds`$ has squared integrated norm $S$. Thus the prediction error $E(u)=F(u)-F_0 e^{uB}$ satisfies

```math
E(u)=r(u)+\int_0^u E(s)B\,ds
=r(u)+\int_0^u r(s) B e^{(u-s)B}\,ds .
```

The last identity follows by substitution and changing integration order. Orthogonality of the exponential bounds the integrand norm by $`b\|r(s)\|`$. Cauchy–Schwarz and $`\int_0^1u\,du=1/2`$ give

```math
\int_0^1\|E(u)\|^2\,du\le(1+b/\sqrt 2)^2 S.
```

Neither the mark quantile nor its derivative needs to be known. Projection onto the time-zero space gives the same bound for the operators in the reset-state norm. In particular the fraction of quantiles at which the combined error exceeds $d>0$ is at most $(1+b/\sqrt2)^2 S/d^2$. This is a statement about tested histories, with no uniform-in-time conclusion.

## A calibrated rotating reference

For a known spin turning at nonzero rate $a$ and candidate turn $k$ over the quantile interval, the tracial plane is represented by the single complex phase $z(u)=e^{ia q(u)}$. The derivative proposal for the first sign corresponds to $ikz$. The scalar form of the same argument needs just the first sign's score $S_A$ and gives

```math
\int_0^1 |e^{ia q(u)}-e^{iku}|^2\,du\le (1+|k|/\sqrt2)^2 S_A .
```

Writing $d_{2\pi}$ for distance to the nearest multiple of $2\pi$, the chord bound $d_{2\pi}(x)\le(\pi/2)|e^{ix}-1|$ gives an explicit mean-square estimate for the wrapped clock error. This use of a calibrated reference is an extra assumption.

For two calibrated rotations of nonzero rates $a_1,a_2$ in irrational ratio, suppose the proposed angles are $k_i=a_i T$ for a common $T$ and the physical error $x=q(u)-Tu$ lies in $[-M,M]$. For $`0<d\le M`$ define
$$
c(d,M)=\min_{d\le|x|\le M}\sum_{i=1}^2 |e^{ia_i x}-1|^2 .
$$
This is strictly positive by compactness and absence of a common nonzero period. The fraction with $|x|\ge d$ is at most
$$
\frac{\sum_{i=1}^2(1+|k_i|/\sqrt2)^2 S_{A_i}}{c(d,M)} .
$$
A fixed cutoff $M$ is substantive. Letting it grow admits arbitrarily close returns by rational approximation to the rate ratio. The denominator can then become arbitrarily small. Exact identifiability is compatible with poor time resolution.

[Calculations](stability.py) test the wrapped estimates on model clocks, including long gaps hidden near common returns. The bounds above concern exact means. An experimental use would require upper confidence limits for the scores.
