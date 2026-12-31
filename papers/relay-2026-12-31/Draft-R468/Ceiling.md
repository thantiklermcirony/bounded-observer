# How many records must disappear?

**R468 · [Selector construction](Selection.md) · [Finite algebra](ceiling.py) · [Output](ceiling.txt)**

Consider any fixed implementation with a two-state input and any number of internal states. Each successful branch, including any fixed decoding, must have amplitudes of Fourier order at most one per coordinate. It may have a separate record saying that it succeeded. This covers every one-shift-per-axis unitary device with constant ancillas and a fixed choice of success outputs. All physical branches are included, regardless of which records are shown to the observer. Angle-dependent resampling or a free angle-dependent decoder is outside the assumption.

**Exact bound.** If the device gives the [target](Pair.md) on successful runs at all phases, its worst-case success probability is at most **4%**, attained by the [four-way selector](Selection.md). In fact success at zero alone is bounded by 4%. The upper bound already follows from checking eleven specified settings with a maximally entangled input.

**With imperfect fidelity.** Use the squared overlap of the normalized accepted Bell output with the target as fidelity, averaged over branches by their conditional probabilities. At these eleven settings let the conditional infidelity against the desired entangled output be at most $h^2<1$. With $p_0$ the full herald probability at zero,
$$
 \boxed{\quad p_0(1-h^2)\le(1/5+11.28 h)^2.\quad}
$$
At infidelity at most $10^{-4}$ this gives success below 9.8%. This is a bound on population probabilities. Estimating an infidelity that small in a laboratory would require separate confidence intervals.

## Proof by three lines

Use a normalized maximally entangled input. In the resulting four-dimensional system and reference space the operations $I,iX,iY,iZ$ on the system give an orthonormal basis. For each basis coefficient collect all successful branches in a complex vector $K_0,K_1,K_2,K_3$, respectively. Purifying any fixed private randomness and retaining a success label for each discarded environment basis vector gives this representation. The probability of success is $`\sum_\nu\|K_\nu\|^2\le1`$. Infidelity multiplied by success probability equals the squared norm outside the target ray, summed over those labels. It is therefore at most $h^2$, and is zero on a branch of zero probability.

Follow the path
$$
 (0,0,0)\to(\pi,0,0)\to(\pi,\pi,0)\to(\pi,\pi,\pi).
$$
On leg $j$ vary just angle $t$ on the corresponding full circle. For the three legs take $a=0,-2,-4$ respectively. The two nonzero target coefficients before normalization are $(a+\cos t,\sin t)$ in positions $0,j$. Write
$$
 K_0(t)=u+v\cos t+w\sin t,\qquad K_j(t)=d+e\cos t+f\sin t.
$$
All six vectors are constant on that leg. The failed-alignment vector

```math
 W(t)=(a+\cos t)K_j(t)-\sin t\,K_0(t)
```

has norm at most $h\sqrt{1+a^2+2a\cos t}$ by projection onto a unit vector perpendicular to the target. For $`0<t<\pi`$ its odd part gives an affine function of $c=\cos t$,
$$
 J(c)=\frac{W(t)-W(-t)}{2\sin t}=(af-u)+c(f-v).
$$
Algebra at the endpoints gives
$$
 \frac{K_0(0)}{a+1}-\frac{K_0(\pi)}{a-1}
 =\frac{2J(-a)}{a^2-1}.
$$
The argument $-a$ on the right is evaluation of a known affine polynomial. It need not be a physical cosine.

* On the first leg use the two settings $t=\pm\pi/2$. Their contribution to the norm bound is at most $2h$.
* On each of the next legs use $t=\pm\pi/4,\pm3\pi/4$. Interpolate $J(-a)$ from the two values with cosine $c=\pm1/\sqrt2$ using weights $(1-a/c)/2$. After the endpoint factor the coefficient on each measured residual in the error bound is
$$
 \frac{|1-a/c|\sqrt{1+a^2+2ac}}{2|a^2-1|\sqrt{1-c^2}} .
$$
The bounds for positive and negative cosine are 1.330 and 1.206 on the second leg, 1.057 and 1.045 on the third. Each counts twice for the two signs of $t$. [Exact comparisons](ceiling.py) verify a total below 11.28, including the first leg.

The endpoint quotients agree where the legs meet, so the three differences sum to $K_0(0,0,0)+K_0(\pi,\pi,\pi)/5$. The norm of the last numerator is at most one. Therefore $`\|K_0(0,0,0)\|\le1/5+11.28h`$. The eleventh setting is the origin, where the desired output is the unchanged entangled state. Its measured squared overlap including the success flag is at least $p_0(1-h^2)$. Combining proves the bound.

The calculation uses no bound on the number of accepted branches. [The algebra check](ceiling.txt) includes seven-component complex coefficient vectors. The [next result](Depth.md) explains why the shift allowance still matters.

## Stronger consequence for exact data on the full torus

Under the exact condition for all settings, every one-shift implementation has the **entire** success curve

```math
 p(k)=c\,r(k)^2,\qquad 0\le c\le1/25 .
```

In particular the selector maximizes success at every setting at once. This is a claim about probabilities. It does not identify unique internal gates.

To see this, write $A_\nu$ for the four real coefficients of the target numerator. The successful vectors must obey $K_\nu=A_\nu\lambda(k)$ with one common vector of amplitudes across success labels, since every accepted entangled output lies on the desired ray. This includes settings with zero success by taking the vector to be zero. The vector is continuous, given by $\sum_\nu A_\nu K_\nu/r^2$.

Fix a coordinate $j$ and generic values of the other angles, at least one of whose sines is nonzero. Divide the corresponding $K_i$ by that fixed nonzero sine. This makes $\lambda$ a Laurent polynomial in $e^{ik_j}$ of degree at most one on the chosen line. Now $K_j=\lambda\sin k_j$ must also have degree at most one. The two extreme coefficients at orders $2,-2$ force both nonconstant coefficients of $\lambda$ to vanish. By continuity it is constant along all such lines, including exceptional ones. Doing this in each coordinate makes $\lambda$ a single constant vector. Consequently $`c=\|\lambda\|^2`$, and at $(\pi,\pi,\pi)$ normalization requires $25c\le1$. The eleven-setting argument above is still needed when exact agreement over the full torus is unavailable.
