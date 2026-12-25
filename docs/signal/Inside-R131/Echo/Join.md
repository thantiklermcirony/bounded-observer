[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Echo/Join.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Put the comparison in the cell

[Echo experiment](README.md) · [Clock](Clock.md) · [Spatial filter](../Gate/README.md) · [Junction checks](../../../../papers/signal-2026-12-25/Inside-R131/Echo/join.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R131/Echo/join.txt)

The echo initially asked the observer to measure a joint clock and marker observable. Here is an alternative. Put the two launch packets on adjacent patches and put a relative clock delay at their join. The final detector then reads an ordinary marker in a fixed basis. The delay must still be supplied. A choice of coordinates alone cannot measure a transit time.

## Move the reference half a packet

For the long trip, replace the incident center $8.5W$ by $x_i=8.25W$ and the outgoing reference center by $x_o=8.75W$. Use the same widths as before on both branches. For the short trip use $x_i=5/8,x_o=7/8$ and width $1/4$. In each carrier subtract its own center. The supports are disjoint up to a common zero. Both centers are in the free region on the correct side of the load.

Launch the same reflected trial solution with $X_i,\Phi_i$ in place of $X_0,\Phi_0$. Its outgoing overlap with the reference is now centered at $\sqrt2 T=X_i+X_o$, and its phase is $-e^{-i(\Phi_i+\Phi_o)}$. Both sums are unchanged since the centers move equal and opposite distances in the free region. At and before that time the leading edge stays within the available region. Even at contact the envelope and its first derivative vanish. The long-trip error bounds are unchanged. The short-trip bandwidth estimate now uses $80\pi$ in place of $40\pi$ and the continuous comparison error before the junction is below $2\cdot10^{-9}$.

## A spatial connection

Use the same continuous clock and its constant profile. Let $f(x)$ be zero below the midpoint between the two centers and one above it. Define, on the two marker components,
$$
 V(q,x)=e^{iqT f(x)},\qquad
 U(q,x)=V(q,x)\mathrm{diag}(1,e^{-iqT}).
$$
The first factor acts equally on both components. The second is independent of position and commutes with the original operator. Thus
$$
 C_T=U C U^\dagger=V C V^\dagger .
$$
The sharp version is defined by its transported domain. Across the join both value and first derivative acquire the same phase $e^{iqT}$ in the increasing direction. For a smooth $f$ the kinetic derivative is simply replaced by
$$
 \partial_x-iqT f'(x).
$$
No new potential depending on unknown energies is used. This is a different momentum coupling from the unmodified scalar constraint. It preserves the spectrum at each $q$ since it is a unitary conjugation and preserves Dirichlet exterior walls.

For the sharp join $U\Psi=\Psi$ on the unprojected launch. Group averaging gives $\delta(C_T)=U\delta(C)U^\dagger$, so the physical state is exactly the transported old state. At every location,
$$
 U^\dagger |1\rangle\langle0| U=e^{iqT}|1\rangle\langle0|.
$$
The ordinary two marker axes therefore recover the echo, without observing $q$, $x$ or the direction of travel. There is no restriction to a small successful region. Equivalently, in the original coordinates with no connection the two launch regions must have the prescribed relative timing. If the source is transformed along with the common coordinate change $V$, the delay disappears from the answer. The prediction requires holding the source preparation and marker basis fixed while adjusting the join.

## Smoothing in a continuous clock

Small norm error at each clock energy separately would not by itself bound the sum over all roots. The following estimate avoids a mode count.

Let $0\le f\le1$ interpolate smoothly within distance $\rho w$ of the join, where $\rho=1/(10000W)$. A quintic smoothstep suffices. At most a fraction $200\rho^5$ of either packet's mass is on the affected edge of its support. For the cosine squared envelope use $|\sin(\pi t)|\le\pi t$ near the edge. For the twentieth power use $\sin^{40}\le\sin^4$ and its squared normalization integral per unit width $\binom{40}{20}/2^{40}>1/10$.

On each marker component of $U^\dagger\Psi-\Psi$, the multiplier has the form $e^{\pm iqT h(x)}-1$ where $h=f$ or $1-f$. On the corresponding launch it vanishes except on the edge. Write

```math
 e^{\pm iqT h(x)}-1=\int_0^1\mathbf1_{\{h(x)>s\}}(\pm iqT)e^{\pm iqTs}\,ds .
```

For each $s$ the spatial mask is the same at every root. Project it onto all retained energies, use orthogonality in the sum of squared norms and bound the scalar factors by $1024 T$. The triangle inequality for the integral then gives a physical norm error at most

```math
 d=1024 T\,\sqrt{200}\,\rho^{5/2}.
```

The exact comparison state has norm $\sqrt p$ before normalization, greater than 0.99 in these examples. The normalized vector error is at most $2d/\sqrt p$ by the reverse triangle inequality. Each bounded marker mean changes by at most $4d/\sqrt p$. For $T\le17W/\sqrt2$ the combined complex change is below $10^{-11}$.

This smoothing estimate assumes the continuous physical inner product. For the finite alternative one can conjugate the whole clock history and its constraint by the same $U$. Residual norm and marker predictions are preserved exactly. This still requires preparation of that transformed history. Neither construction derives a coherent source, relative delay, repeated trials or a physical detector from the gravitational law. A tiny transition width can require a very large connection. Those costs are visible in the displayed derivative.
