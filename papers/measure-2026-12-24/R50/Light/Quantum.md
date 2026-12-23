# Quantum access to the two bits

**R50 · Maxwell field on the common classical metric**  
[Classical construction](README.md) · [Blank states and norms](../Receiver.md) · [Packets](../Counts/README.md) · [Checks](../receiver.py)

Keep the scale history of the [six-beam solution](README.md) prescribed. Give the observer the same two finite windows and access only to the ball, with the apparatus distributed over the torus. Use the material direction $\mathbf e_y$ and two independent pointer pairs. Quantize only the radiation and pointers. There is **no** replacement of the Einstein source by a fluctuating operator in this part.

## Gauge constraint and local response

Let $g_j=G_j/b$, $P=\mathbf e_y\sum_j g_j p_j$, where $p_j$ is pointer momentum per $d\mu$. In the measured field the canonical electric displacement is $\mathbf D=\mathbf E-P$, with $\nabla\cdot\mathbf D=0$ by the scalar potential constraint. The Hamiltonian in conformal time is the integral of
$$
 \tfrac12\left(|\mathbf D+P|^2+|\mathbf B|^2\right).
$$
It retains the longitudinal part of the squared term. Varying it on transverse canonical modes, or varying the unconstrained action first, gives
$$
 \mathbf D'=-\nabla\times\mathbf B,\quad
 \mathbf B'=\nabla\times\mathbf E,\quad
 \mathbf E'=-\nabla\times\mathbf B+P',\quad
 X_j'=g_j E_y,\quad p_j'=0 .
$$
There is no elliptic instruction to a distant terminal. The local Maxwell energy balance has flux of magnitude at most the energy density. Integrating on shrinking balls proves finite propagation for differences with vanishing sources there. A longitudinal electric response from $P$ is included. Restricting the whole electric field to transverse noise during switching would incorrectly discard this contribution.

## Conditional signal and covariance

In each fixed preparation use the transverse conformal vacuum displaced by the classical beam data. For each nonzero wavevector there are two transverse oscillators of frequency $k=|n|$. Each real canonical momentum and the corresponding $k$ times canonical coordinate have variance $k/2$ and zero symmetric covariance. Equivalently the electric and magnetic free data have symmetric covariance bounded by $(k/2)$ times the identity on the combined mode space. This follows by diagonalizing the two quadratic oscillator energies, since curl divided by $k$ is an isometry on transverse data. The periodic profiles have finite energy, no mean flux and finite coherent norm. Use zero uniform electric displacement and magnetic flux, with no measurement of a global holonomy. All other fields can be included independently.

The early regional states agree exactly across the two late choices for fixed $d$. Their free local field means agree there and their covariance is common. Hence all expectations of the local Weyl operators agree, including products by the Weyl relations. Causality and initially independent apparatus leave these states indistinguishable by any early local measurement of the gauge-invariant fields in this algebra. This statement excludes remote loops and source labels. With $e$ independent of $d$, the best predictive success for $e$ from such an early record is exactly $1/2$.

Use the [same blank covariances](../Receiver.md) as for the scalar receiver. The conditional mean of the disturbed field is the free classical solution because pointer momenta are centered. Each frozen coordinate divided by $I$ has mean density of the desired sign throughout the ball with magnitude at least $950/R^2$ and at most $1200/R^2$ everywhere.

Each homogeneous Maxwell mode evolves by an isometry on $(\mathbf E,\mathbf B)$ including the stationary longitudinal subspace. A unit pointer momentum enters its forced equation with strength $g_j'$. Its integrated absolute value is at most two. Indeed $0\le G_j\le1$ rises once and falls once, and $1/b$ is positive decreasing. The positive variation of $G_j/b$ is at most the positive variation of $G_j$, which is one. The endpoints are zero. The readout weight has $\int g_j/I\le1$.

Thus the squared response of the output to one momentum is bounded by four in each mode. The free contribution to the variance for real test $h$ is at most $\tfrac12\sqrt{S_0 S_1}$. Adding the two disturbances and the blank gives, with the notation of [the scalar calculation](../Receiver.md),

```math
 \mathrm{Var}\, Z_j(h)
 \le\tfrac12\sqrt{S_0 S_1}+8\nu S_0+
 \frac{S_0+2S_1/L^2+S_2/L^4}{4\nu I^2}.
```

The two frozen records commute by equal-time canonical evolution, first at finite cutoff and then in the limit on the stated tests. The same summability bound gives excess switching energy relative to the unforced coherent solution at most $4wS/b$ in $H_0$ units for the measured field. This is an energy expectation on a prescribed metric. The Gaussian blank and pointer preparation and the amplifier require separate physical accounts.

## What the receiver can establish

Use the [30-bit network](../Counts/README.md). Its error arithmetic applies to either desired sign in either slot. The probability of overflow is below $3\cdot10^{-38}$. Without overflow the absolute rounding error summed over the two scaled observables is below 5.423. The deviation required to lose even one sign exceeds $(950-5.423)/54.90>17$ standard deviations. Thus the joint error, counting all overflows as failures, is below
$$
 3\cdot10^{-38}+2e^{-17^2/2}<3.1\cdot10^{-38}.
$$
This is a conservative mathematical guarantee **conditional on the hardware assumptions**, not a measured bit error rate. It uses an extremely bright signal. The decoder, gaps and bandwidth have been specified separately from the local field coupling.

The oracle that knows only the geometry can never choose between the four classical labels. Information about the late bit reaches the receiver through an incoming polarization. This separates gravitational from direct electromagnetic access in an explicit example. It cannot select the field content of our universe.
