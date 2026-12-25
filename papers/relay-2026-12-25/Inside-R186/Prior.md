# Earlier assumptions used by the locality tests

[Guide](README.md) · [Sharing the scale](Cells.md) · [Reference rotations](Echo.md)

The R185 comparison uses the flat scale $a$, the expanding branch of the homogeneous constraint and two logical registers. Return.md and Readout.md in Bounded-Observer-R185.zip give the full construction. The following inputs are sufficient to identify the calculation.

## Free levels and charges

Each of three scalar species has two equal-coefficient modes. The conserved total charge is the same in $\ell=(729,1000)$ and $h=(1,1728)$. The words $(\ell,h,\ell)$ and $(h,\ell,h)$ are used as zero and one. The three energy scalings are $a^{-q}$ for $q=1,2,3$, with mode energy proportional to charge to the power $1+q/3$. Their calibrated positive coefficients give, for $l$ ones across two registers,
$$
 M_l=g(q_0+l d)/a,\quad
 q_0=2\left(\frac{16561}{4176}+\frac{159049}{29928a}
 +\frac{1531441}{727272a^2}\right)+6/a,\quad
 d=(a-1)(a-2)/a^2 .
$$
The reduced generator in units of $\hbar$ is $\lambda\sqrt{q_0+l d}$ with $\lambda=165325$ on $1\le a\le2$. The common-rate comparison uses a tangent of that spectral function at the instantaneous mean.

## Local operations

In the original apparatus local counterterms cancel detunings for preparation and copying. On a plateau $Q$ every Hermitian unitary $I-2P$ can be implemented by adding $(g/a)(2\sqrt Q r+r^2)P$ to the matter energy, with $r$ a nonnegative smooth pulse of area $\pi/\lambda$. The new reduced generator is $\lambda(\sqrt Q I+rP)$. Its relative phase is $\pi$. The common-rate phase has fractional error bounded by $\max r/(2\sqrt Q)$ by comparing the tangent at any allowed population. The two sides are operated sequentially. Correlating opposite-axis Pauli signs with a fair independent joint setting gives an ideal separable ceiling of 75% by Cauchy–Schwarz on the two Bloch-vector projections.

The original comparison uses a distinct $N$ convention, logical basis and scale from the density-controlled apparatus. The local operations act on specified tensor factors. Physical realization of the original controls by spatially local fields was left open.
