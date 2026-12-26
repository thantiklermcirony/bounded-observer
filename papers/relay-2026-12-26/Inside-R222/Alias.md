# Separate clocks and mixed durations

**R222 · Counting exact aliases without an energy ceiling**

[Guide](README.md) · [One clock](Ticks.md) · [Numerical examples](ticks.py)

Take at most $r$ distinct visible energies for the [port](Port.md). Write $R(t)=\sum_E e^{-itE}M_E$ with Hermitian residual weights $M_E$ summing to zero. A zero passive flag at $t$ means the whole matrix $R(t)$ vanishes. We want a test for all real times. There is no upper bound on the largest energy here.

## 1 · How many energies can hide from separate clocks?

Choose $L$ ticks $\tau_l>0$ whose angular frequencies $\omega_l=2\pi/\tau_l$ are linearly independent over the rationals. Pairwise irrational ratios alone are insufficient for this independence when $L>2$. Test each tick separately through $\lfloor r/2\rfloor$ steps. By [Ticks](Ticks.md), the residuals sum to zero in each class of energies modulo each $\omega_l$.

**Either the residual is identically zero or at least $2^L$ distinct energies have nonzero residual weight.** To see this, group the energies by cosets of the integer span of the $\omega_l$. In any one coset use the unique integer coordinates after choosing an origin. We have a finitely supported matrix array on $\mathbb Z^L$ whose sum along every axis-parallel line is zero. A nonempty one-dimensional array needs two entries. In higher dimensions at least two nonempty slices along the final coordinate are required, and each satisfies the lower-dimensional conditions. Induct. At equality there are just two slices with pointwise opposite weights. Recursion gives a rectangular box of corners with alternating signs.

This is sharp. Use two labels with uniform weights respectively on even and odd subset sums of the $\omega_l$. The two return amplitudes differ by $2^{1-L}\prod_l(1-e^{-it\omega_l})$. Every separate tick misses the difference forever. Generic ages reveal it. In particular $L>\log_2 r$ suffices in this protocol and the strict inequality matters.

## 2 · Two clocks suffice if the observer can combine durations

Take $\tau/\sigma$ irrational. For $r\ge2$ use the following finite list of times $p\tau+q\sigma$.

* At $q=0$ take $p=1,\ldots,\lfloor r/2\rfloor$.
* At each $q=1,\ldots,\lfloor r/2\rfloor$ take $p=0,\ldots,\lfloor r/(2q)\rfloor-1$.

If all these flags vanish then $R$ vanishes identically. The number of tested durations is $O(r\log r)$.

Group energies by the first phase $z=e^{-i\tau E}$. Within each group the second phases $w=e^{-i\sigma E}$ are distinct, since equality in both would make the ratio rational. Write $A_z(q)=\sum_{E\text{ in }z} w^q M_E$. At $q=0$ all these matrices vanish by the one-grid result. Inductively suppose they vanish through $|q'|\le q-1$, using the adjoint for negative indices. A group with at most $2q-1$ members has already vanished coefficient by coefficient by Vandermonde inversion in $w$. There can be at most $\lfloor r/(2q)\rfloor$ remaining groups. The prescribed readings give $\sum_z z^p A_z(q)=0$ at enough consecutive $p$ to invert in $z$. Take adjoints again. At the end $2\lfloor r/2\rfloor+1\ge r$ and every group is resolved. The test uses the count ceiling but neither the energies nor the partition.

## 3 · Why exact arithmetic matters

Any fixed finite list of real times admits arbitrarily large nearly invisible energy separations. For $m$ times, place the fractional parts of $j(t_1,\ldots,t_m)/(2\pi)$ for $0\le j\le Q^m$ in $Q^m$ equal small cubes in the unit cube. Two share a cube. Their integer difference gives a positive energy gap with phases within $2\pi/Q$ of unity at every reading. As $Q$ grows these gaps are unbounded or there is an exact common period whose multiples work. A two-label split by that gap has a certain flag at half its beat period. Thus finite precision requires further scales or probabilistic sampling. [Sampling](Sampling.md) supplies a different finite-horizon certificate.
