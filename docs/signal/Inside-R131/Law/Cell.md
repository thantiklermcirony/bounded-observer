[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Law/Cell.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# From a mass profile to a sign

[Sign proof](README.md) · [Echo](../Echo/README.md) · [Adaptive readout](../Echo/Zoom.md) · [Replay](../../../../papers/signal-2026-12-25/Inside-R131/Law/check.txt)

The tested quantity is a difference of scaled round-trip times. Use $P=W^4$ with $W\ge2^{20}$ in the [wave calculation](../Echo/README.md). Keep the center $8.5W$ on the unloaded side for all runs. Nothing in the launch carrier needs to be retuned to the unknown background.

## Six physical settings in the assumed scalar model

Let $K_D(a)$ be one up to $D$, zero above $8D$, and between these positions set
$$
 t=\frac87(1-D/a),\qquad K_D=1-10t^3+15t^4-6t^5 .
$$
Use separate bias and profile controls
$$
 g_{n,j}(a)=1+n K_W(a)+\frac{j}{3}K_{W/8}(a),
 \qquad n=0,1,2,\qquad j=0\text{ or }n+1 .
$$
The broad bias is constant over the entire narrower profile. In all settings $1\le g\le4$. The two ramps are joined with zero first and second derivatives. On the scale $D$, for a load of amplitude up to three the derivative magnitudes are at most $7/D,40/D^2$ by direct differentiation. Nonconstant parts of the two profiles have disjoint interiors, so the bounds used by the echo follow.

The R129 homogeneous material check survives. With dot denoting the log-scale derivative, put $m=g+q/(2P)$. The density is $2Pm/a^4$, pressure $2P(m-\dot m)/(3a^4)$, and their derivative ratio is $(4m-5\dot m+\ddot m)/(3(4m-\dot m))$. Each ramp has a constant base above 0.99 and amplitude between zero and three. The [rational calculation](../../../../papers/signal-2026-12-25/Inside-R131/Law/check.py) checks positivity of $2m+\dot m$, $4m-5\dot m+\ddot m$ and $8m+2\dot m-\ddot m$ on the full interval at base 0.99 and both endpoint amplitudes using Bernstein coefficients of degree 120. Coefficients of a polynomial in this basis bound its range by positivity and partition of unity. Affinity handles intermediate amplitudes and raising the base is favourable. As $\dot m\le0$, the density falls, $`0<p<\rho`$ and the derivative ratio lies in $(0,1)$. This checks the prescribed homogeneous lines. The wall at zero scale, large densities near it, material realization, and inhomogeneous perturbations remain limitations.

## Extraction without measuring eigenvalues

The normalized time is $`\ell=(2/W)\int_0^{8.5W}g^{-1/2}\,da`$. Write $I(c)=\int_1^8(1+cK_1(y))^{-1/2}dy$. Direct subdivision yields
$$
 \ell_{n,j}=1+2I(n)+
 \frac{1}{4\sqrt{1+n}}\left[(1+s)^{-1/2}+I(s)\right],
 \qquad s=\frac{j}{3(1+n)} .
$$
Thus off runs use $s=0$, and all on runs use $s=1/3$. The three time savings satisfy the matched square-root rule. For the example the first lies between 0.0689797 and 0.0689801. Even retaining just the constant inner eighth gives $A\ge(1-\sqrt3/2)/4>0.033$, so all three exceed 0.019.

For the replay, elementary derivatives bound the second derivative of each ramp integrand by 57. The composite trapezoid error on $N=65536$ panels is at most $57\cdot7^3/(12N^2)$. Each reciprocal square root is enclosed by integer square roots on a $10^{-15}$ mesh. The transcript displays rounded versions of the exact enclosures. A separate floating-point replay uses their midpoints, adding deterministic perturbations to the echo magnitudes. It checks the full analytic time intervals against the recovered centers. This is a test of the algorithm, separate from the proof of statistical coverage. A further 1,028 synthetic timing and perturbation cases test the narrowing rule.

| Bias repetitions | Off time recovered | On time recovered | Difference |
|---|---:|---:|---:|
| 0 | 17.000003 | 16.931018 | 0.068984 |
| 1 | 15.718385 | 15.669611 | 0.048774 |
| 2 | 15.032222 | 14.992397 | 0.039825 |

Values shown are rounded independently. With time radius $10^{-5}$ the adaptive example gives **$`1.93012<R<1.93335`$**. The log-family floor remains above 1.96039 even with half a percent bias variation. This is separation in a proposed test. The displayed values came from the square-root cell.

The result survives every time error in the budget. Even the wider fixed-width radius $\epsilon=0.00002$ moves each observed difference by at most $2\epsilon$, and the subsequent enclosure adds another $2\epsilon$. Thus even the upper reported ratio is at most
$$
 \frac{1+\sqrt3}{\sqrt2}\cdot\frac{1+f}{1-f}
 \quad\text{where}\quad f=4\epsilon/0.019 ,
$$
which is below 1.94821. This calculation presumes the generating apparatus above. An actual measurement would need an independent error envelope and must use the measured intervals. It cannot assume the generating values or the target sign.
