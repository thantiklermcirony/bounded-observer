[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Pointer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The record that prevents the return

[Storage](Storage.md) · [Unknown wait](Memory.md) · [History theorem](History.md) · [Independent clock controls](../Control/README.md) · [Rational checks](../../../../papers/records-2026-12-25/Inside-R123/Crossing/history.py) · [Output](../../../../papers/records-2026-12-25/Inside-R123/Crossing/history.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Transit-log.txt)

One change to the material law in the [two-history example](History.md) turns exact recovery of interference into a durable, widely shared binary record. The new spin couples to the density. Its material energy is additive with that of the source spin. The mixed phase comes from putting both energies inside the same square root. The new degree of freedom has a prescribed response to the density history. It is a physical reference for order.

**Conditional result.** A particular 50,000-register model has probability above 0.9999922 that every register read in its optimal basis identifies the source sign correctly. The model also has a completely blind reading of the very same spins. One missed informative register suffices to limit recovery of a complementary input bit from everything else to less than 50.00125% success. The registers are mathematical tensor factors in one homogeneous cell. No 50,000-body experiment was performed.

## 1. Add a witness without a direct source coupling

Let $Z_0$ have the source eigenvalue $j=\pm1$. Use $N_b$ distinct two-state registers with eigenvalues $c_i=\pm1$ of $Z_i$. Factorization, addressability, axes and calibration are assumed. In the one-occupation internal construction replace the scalar load function by
$$
 M(a)=I+q(a)\left(4Z_0+s\sum_{i=1}^{N_b} Z_i\right),\qquad
 s=182012220447/10^{18}.
$$
Use $\rho=P_0\nu^{4/3}M$, the same $q$, $P_0=2^{40}$, $\kappa=3/P_0$, and $|P-P_0|\le2^{20}$. Prepare every witness in the positive $X$ state, independently of the source and clock. This is a prepared resource. The norm of the combined extra load divided by $P_0$ is at most $N_b s/64$ in the rescaled load $\mu$. At 50,000 this is below 0.000143, and every $|4j+s\sum c_i|<4.01$. The pressure and derivative checks in [History](History.md) hold on the entire joint spectrum.

At $a=2$ the phase in a sector with coefficient $k$ is

```math
 \phi(k,r)=2P_0\int_1^2\sqrt{r+kq(a)}\,da,\qquad r=1+P/P_0 .
```

Reflection makes $\phi$ even in $k$. For one witness define
$$
 D(k,r)=\phi(k-s,r)-\phi(k+s,r).
$$
At fixed $P$, up to a common phase the joint evolution at the endpoint is $\exp(iD(4,r)Z_0 Z_1/2)$. For $j=+1$ the $Z_1=+1$ component has the smaller unwrapped phase in $\exp(-i\phi)$. Hence $\langle Y_1\rangle=-\sin D(4,r)$. The sign reverses for $j=-1$. Read $-Y_1$ as the estimate of $j$. After $a=2$ all spin-dependent loads vanish. Every spin effect commutes with the later generator and can be queried at any later volume. Reading here means a specified final observable. No fast intervention on the travelling signal is required.

Replacing the square root by a known affine response with a common time-dependent coefficient makes the joint generator a sum of single-spin terms at each fixed momentum. If the clock distribution is initially independent of $j$, no witness can then distinguish the sign. This comparison isolates the role of the nonlinear generator in this construction. Other interactions could also create an effective controlled phase.

## 2. Error over a continuum of clock energies

Write $I_n=\int_1^2 q(a)^n da$. All odd moments vanish and $I_2=1/180180$. The absolutely convergent expansion is
$$
 D(4,r)=2P_0\sqrt r\sum_{n=1}^{\infty}
 {1/2\choose 2n}
 \frac{[(4-s)^{2n}-(4+s)^{2n}]I_{2n}}{r^{2n}} .
$$
Every term is positive and strictly decreasing in $r$. The [Lean file](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean) gives a separate proof by reflecting the integrand. It also establishes that the **unwrapped** integrated root at fixed nonnegative momentum and positive $P_0$ agrees for coefficients bounded in magnitude by 64 exactly when they have equal magnitude. This does not exclude a single-frequency phase wrap.

Only the two band edges need checking. The [integer and rational calculation](../../../../papers/records-2026-12-25/Inside-R123/Crossing/history.py) integrates powers of the polynomial exactly to degree 20 in $q$. The remaining absolute error is at most $8P_0(1/25)^{21}(25/24)$ since $|(4\pm s)q/r|<1/25$. Integer square roots enclose $\sqrt r$ and the alternating series for Machin's formula encloses $\pi$. The full band satisfies
$$
 |D(4,r)-\pi/2|<1.2\times10^{-6},\qquad
 \Pr(\text{one witness wrong})=\mathbb E_P\frac{1-\sin D(4,r)}2
 <3.6\times10^{-13}.
$$
The inequality uses $1-\cos x\le x^2/2$. This probability applies to the single-register design. The next calculation keeps the couplings of all the other registers.

## 3. A large set of correlated records

For a marginal of register $i$, trace the other witnesses in their $Z$ basis. Their squared expansion coefficients give uniform independent signs, so $S=\sum_{l\ne i}c_l$ has mean zero and second moment $N_b-1$. For $j=+1$ the conditional phase difference is $D(4+sS,r)$. Reflection gives the reversed difference for $j=-1$ after exchanging spectator signs. This averaging is valid even though the final $Y$ answers can be correlated.

A uniform derivative bound follows directly from differentiating the root twice,

```math
 \partial_kD(k,r)=\frac{P_0}{2}\int_{k-s}^{k+s}\!\int_1^2
 \frac{q(a)^2\,da\,dz}{(r+zq(a))^{3/2}}
 \le\frac{P_0 s}{180180(1.9)^{3/2}}<0.43 .
```

All denominators before exponentiation exceed 1.9. Using $(x+y)^2\le2x^2+2y^2$ therefore gives
$$
 \epsilon_i\le\frac{(1.2\times10^{-6})^2+(0.43)^2s^2(N_b-1)}2 .
$$
At $N_b=50000$ this is below $1.55\times10^{-10}$. The probability of even one wrong record is below $7.8\times10^{-6}$ by summing these bounds. No independent voting assumption is used. For a superposed source the same estimate bounds the probability of a mismatch in a joint final measurement of $Z_0$ and all $-Y_i$.

The family scales. Let $P_0$ grow, take bandwidth $\sqrt{P_0}$ and retune $s$ so $D(4,2)=\pi/2$. Such a positive $s=\Theta(1/P_0)$ exists for all sufficiently large $P_0$ by the positive derivative in $s$ at zero of $D(4,2)/P_0$, independent of $P_0$. Its band variation is $O(P_0^{-1/2})$ by bounded derivatives of the integrand and $P_0s=O(1)$. The same argument then gives any-error probability $O(N_b/P_0+N_b^2/P_0^2)$. For $N_b=o(P_0)$ this vanishes along with the fractional load perturbation. The absolute energy scale grows, $\kappa$ is rescaled, and a growing prepared internal space is supplied. This limit offers no cost-free amplifier at fixed resources.

## 4. Which question does the apparatus answer?

After averaging over the clock and spectators, each witness has the two conditional states
$$
 \rho_j=\tfrac12(I+xX-jyY),\qquad y=1-2\epsilon_i>0 .
$$
This follows from equal $Z$ populations and the reflection symmetry. Thus $\rho_+-\rho_-=-yY$. With equal priors a binary decision effect $E$ scores $(1+\mathrm{Tr}[E(\rho_+-\rho_-)])/2$. The positive eigenspace uniquely maximizes this expression because neither eigenvalue vanishes. The best binary sign reader is $-Y$, up to relabeling. Reading $Z$ produces a perfectly balanced, stable bit with zero information. Both choices give the same evolution on the source when the witness readout is ignored. The calibration criterion selects which observable is informative. The dynamics alone has not forced an observer to use it.

There is also a restriction on **what anyone else can recover**. Consider any isometry writing two orthogonal source alternatives as $|\Psi_+\rangle,|\Psi_-\rangle$ with a witness $B$ and everything else $A$. Purifications may be included in $A$. Suppose one binary measurement on $B$ makes errors $e_+,e_-$ with average $\epsilon\le1/2$. Then for equiprobable inputs $(|+\rangle\pm e^{i\beta}|-\rangle)/\sqrt2$ the best decision from $A$ satisfies
$$
 p_{\rm comp}(A)\le\tfrac12+\sqrt{\epsilon(1-\epsilon)} .
$$

**Proof.** Split the witness coherently into the two measurement outcomes by applying the square roots of its effects with an outcome label kept on the witness side. The cross operator $`C=\mathrm{Tr}_B|\Psi_+\rangle\langle\Psi_-|`$ is unchanged. By trace-norm duality each term in that split has trace norm bounded by the product of the two vector norms. Hence

```math
 \|C\|_1\le\sqrt{(1-e_+)e_-}+\sqrt{e_+(1-e_-)}
 \le2\sqrt{\epsilon(1-\epsilon)}
```

by Cauchy–Schwarz. The reduced difference for the complementary inputs is a phased $C$ plus its adjoint. The binary trace-distance formula gives the bound. Equality is attainable in a simple isometry retaining the source and two pure witness states with exchanged amplitudes $\sqrt{1-\epsilon},\sqrt\epsilon$ on orthogonal labels.

Even access to the source, all the clock and radiation, and 49,999 witnesses cannot give success 0.5000125 for the complementary sign if the remaining witness is inaccessible. The bound uses the *available* sign measurement on that witness. Nobody has to perform it. In contrast, if every witness is accessible the isometry preserves the complementary inputs' global orthogonality. This argument distinguishes inaccessibility from actual destruction of coherence.

For a source eigenstate the conditional spin density law and the mapping of its eigenvalue to a record have been specified. In a superposition the unitary retains both terms. The calculation explains selective, redundant storage in a chosen apparatus. A preferred universal coupling, physical factorizations in realistic matter, the apparatus reading its own readout, resilience to environmental loss, the probability rule and the occurrence of an individual outcome require further arguments.

## Context

The proliferation of records in spin environments and the restriction of many observers to shared classical information have established precedents in [Blume-Kohout and Zurek](https://arxiv.org/abs/quant-ph/0408147), [Zurek](https://arxiv.org/abs/0903.5082) and [Brandão, Piani and Horodecki](https://arxiv.org/abs/1310.8640). The particular question here is whether the same reduced constraint that permits an exact return can also prevent it with an additive density response, at finite bandwidth and with all witness loads included. We make no claim of priority for the general interference or redundancy principles.

[Return to the research map](../README.md) · [Calculation boundaries](../Checks.md)
