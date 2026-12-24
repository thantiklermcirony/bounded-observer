[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R121/Latch/Many.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Any finite number of readers for the same angular record

[Pointer model](README.md) · [One-reader estimates](Proof.md) · [Scaling checks](../../../../papers/records-2026-12-25/Inside-R121/Latch/many.py) · [Different mechanism for parity records](../Copies/README.md)

The conserved-charge obstruction in the parity study matters. Two states can have identical charge populations and still have visibly different angular densities. The position gates here depend on the angle itself, hence they can exchange individual angular charges. They preserve the simultaneous shift of the two angles defining the difference. This gives a separate route from the original R120 scattering family to many readable records.

**Claim.** For every positive integer $n$ there is one time-independent material design with $n$ pairs of pointers. At each preselected $u\ge350n^2$, with probability above 0.97, **every** pair gives exactly one crossing and agrees with the same simultaneous angular sign. Each individual pair retains the two coupling bounds from the one-reader test. The $n$ records share a common event. They do not supply $n$ independent trials.

## Scale the detector and its gravitational load together

Use the original vacuum and current construction, with one term of $M$ for each of the $2n$ lanes. Keep $QV_0$, the scalar scale and the gate parameters adjustable as follows.
$$
 k_n=2000n^2,\quad L_n=200000n^3,\quad
 m_n=n(2+k_n),\quad z_n=m_n/2002,\quad
 \lambda_n=8192z_n,\quad D(0)=128z_n,\quad U_n=72n .
$$
Keep $R$, $\delta$, the spectrum in $q$, $`m_*/Q`$ and the two proposed couplings unchanged. Widen each original envelope by $n$, replacing $y$ there by $y/n$ with the normalizing factor $n^{-1/2}$. Use carrier $e^{ik_n y}$. There is no new time-dependent switching rule. Each pair is controlled by the very same material angle.

* **Early.** $n\le z_n\le n^3$. The initial support is $[-120n,-100n]$. Before $U_n$ the translation is at most $93.6n$. The derivative norms of the envelopes are $p_j/n^j$. Thus the linear momentum error has norm at most $2p_1$, the omitted quadratic correction at most $2p_2/(4000n^3)$. The squared energy error is treated in the paragraph after the three estimates.
* **Position.** The ratios of $\lambda_n,m_n,D(0)$ are fixed. The infinite displacement, the dimensionless bandwidth and the filtered mass are unchanged. The omitted displacement tail only decreases. The Fourier derivative and angular smoothing contribution to the RMS width decreases by $1/z_n$. The same two side bounds apply.
* **Late.** The angular derivatives of the potential grow at most by $n^4$. Including $\lambda_n^2$, the bound $H(t)$ grows at most by $n^{14}$. The $M$ and $M^2$ norms on the transition state are at most $2003 n^3$ and $5\cdot10^6 n^6$. Since $e^{72(n-1)}\ge n^{72}$, $D(U_n)>10^{33} n^{72}$. Thus the same integrated late error bound works, uniformly over the number of readers.

For the early squared error use the individual centered terms $\delta_i=l_i+l_i^2/(2k_n)$ with $l_i=P_i-k_n$. Write $d_1=p_1+p_2/4000$, $d_2=p_2+2p_3/4000+p_4/4000^2$. Each term acting once or twice on its own packet has norm at most $d_1/n$ or $d_2/n^2$ respectively. Use the product structure for each ordered cross term. Then

```math
 \|\Delta^2G\|\le 2d_2/n+(4-2/n)d_1^2
 = (2d_2+2d_1^2)/n + (1-1/n)4d_1^2 <0.44 .
```

Both endpoints satisfy the bound by the original derivative estimates. The translation speed error integral is unchanged after scaling $D$ by $z_n$. The quadratic correction integrated to $72n$ decreases by $1/n^2$. Thus every integrated early term is bounded by its one-pair value.

## Simultaneous success

Write $s'=C(u-U_n)>250n^2$. At each fixed angle outside the same transition strip one lane per pair is free. Its miss probability satisfies
$$
 \left(\frac{10n+0.285s'/(2000n^3)}{s'-110n-1}\right)^2
 \le \frac1{n^2}\left(\frac{10+250(0.285)/2000}{250-111}\right)^2
 <0.006/n^2 .
$$
The ratio decreases with $s'$. The other lane has mean energy below $1002 n^2$ and costs $200000n^3$ to cross, giving probability below $0.006/n$. Sum over the $n$ pairs. Count the angular strip and state error once each. The probability of even one failure is below
$$
 0.006/n+0.006+0.0066+0.011<0.03 .
$$
This is one joint event on the full quantum state. It makes no independence assumption across readers. It copies a coarse angular decision, not an arbitrary unknown state. Energy, accessible volume, incident field scales and the number of modes grow with $n$. The apparatus is homogeneous, so no claim of separated laboratories or unrestricted copying at a fixed energy follows.
