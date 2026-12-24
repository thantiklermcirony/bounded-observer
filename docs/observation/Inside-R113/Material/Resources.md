[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R113/Material/Resources.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# How small can a clock be if the other clock gives no help?

[Material](README.md) · [Clock preparation and readout](../Read/README.md) · [Slope calculation](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/check.py) · [Rational checks](../../../../papers/observation-2026-12-24/Inside-R113/Material/resources.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R113/Material/resources.txt)

**A two-register reader needs at least 33 binary degrees of freedom per consecutive ladder to resolve both durations throughout the full-load family.** This holds for any packet and any joint measurement under the encoding below. The demonstrated shaped design uses 36 per ladder. The lower bound uses a continuum of physically modelled inputs on which one clock stays fixed while the other changes. It is stronger than the two-point energy bound in the readout chapter.

The accuracy requirement is absolute error $\delta=10^{-10}$ in each stored duration and total failure at most $p=10^{-8}$ for every allowed history. The reader gets one prepared element after stopping. Its two phase shifts, and no other history-dependent data, are available to the measurement. A separate question is how cheaply one could decide just two histories or estimate one chosen parameter with a weaker error criterion.

## 1. An attainable one-clock calibration

Use the two-clock model at full load. Let $\eta\in[0,12]$ be the matter coupling and $|\xi|\le5\cdot10^{-5}$ the initial shear perturbation with its constraint adjustment. The inputs here are the following [interval bounds](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/results.txt), in the order of the [slope checks](../../../../papers/observation-2026-12-24/Inside-R113/Trigger/check.py).

| Duration | $-\partial_\eta J$ | $-\partial_\xi J$ |
|---|---|---|
| $J_1$ | $[1.09,1.23]\cdot10^{-8}$ | $[0.0714,0.0716]$ |
| $J_2$ | $[2,3]\cdot10^{-7}$ | $[0.164,0.165]$ |

Start at $(0,0)$. Hold $J_2$ fixed by varying $\xi$ with $\eta$. The implicit derivative is $-J_{2,\eta}/J_{2,\xi}$. Over the entire coupling interval the displacement is at most $12(3\cdot10^{-7})/0.164<5\cdot10^{-5}$. Thus the curve cannot reach the shear boundary. The shear derivative stays away from zero, giving a unique continuation. On this curve

$$
\frac{dJ_1}{d\eta}\ge
0.0714\frac{2\cdot10^{-7}}{0.165}-1.23\cdot10^{-8}.
$$

This supplies a continuous interval of width greater than $8.9\cdot10^{-7}$ in $J_1$. Conversely, hold $J_1$ fixed. The shear displacement is at most $12(1.23\cdot10^{-8})/0.0714$. The decrease of $J_2$ per unit coupling is at least $2\cdot10^{-7}-0.165(1.23\cdot10^{-8})/0.0714$. Its span exceeds $2.05\cdot10^{-6}$.

Each interval therefore contains $M=4000$ equally spaced durations with spacing $h>2\delta$ arbitrarily close to $2\delta$. The second register along each test is a fixed phase operation. The argument allows a fixed ancillary system and entanglement with it. It assumes the same preparation on all histories. A read of additional matter or geometry, or an independently varying third phase, would change the inference problem.

## 2. A lower bound from many separated inputs

On either line of input durations the states have the form

```math
 |\psi_j\rangle=e^{-ijhG}|\psi_0\rangle,\qquad
 0\le j<M,\qquad G\ge0.
```

A mixed state may be purified with the generator acting trivially on the added factor. The known initial phase is absorbed in the state. Disjoint accuracy intervals give disjoint decision outcomes. Any measurement can be represented by an isometry into orthogonal outcome spaces, by stacking the square roots of its effects, including the leftover effect. In that common representation write $\psi_j=g_j+b_j$ for the correct component and the rest. The $g_j$ are mutually orthogonal and $`\|b_j\|^2\le p`$.

For $`0<a<\pi`$, form the auxiliary vector polynomial

$$
 \Psi(y)=M^{-1/2}\sum_{j=0}^{M-1} e^{ij(y-a)}\psi_j,\qquad 0\le y<2\pi.
$$

This is a proof device. It costs no additional experimental inputs. With measure $dy/(2\pi)$, the squared norm integrates to one. The good part has constant squared norm at most one by orthogonality. The bad part has integrated squared norm at most $p$ by Fourier orthogonality. Test the sum against $y-\pi$. The good part contributes zero, the bad square costs at most $\pi p$ and Cauchy–Schwarz bounds the two cross terms using the mean square $\pi^2/3$ of $y-\pi$. Hence

```math
 \int y\|\Psi(y)\|^2\frac{dy}{2\pi}\ \ge\
 \pi\big(1-2\sqrt{p/3}-p\big).
```

The isometry preserves inner products. By spectral decomposition of $G$ the same probability density is a mixture of translated kernels

$$
 K_M(t)=\frac1M\left|\sum_{j=0}^{M-1} e^{ijt}\right|^2
       =\frac{\sin^2(Mt/2)}{M\sin^2(t/2)} .
$$

For generator value $g\ge0$, draw $t$ in $[-\pi,\pi]$ with density $K_M(t)$ against $dt/(2\pi)$. The reduced angle $y=(hg+a+t)\bmod 2\pi$ is at most $`hg+a+t+2\pi\,\mathbf 1_{t<-a}`$. Positive wrap can only decrease the angle. Symmetry gives zero mean for $t$. The upward correction costs at most

```math
 \int_a^\pi K_M(t)\,dt\le \frac{2\cot(a/2)}M\le\frac4{Ma}.
```

Combining bounds yields, independently of the dimension and packet,

$$
 h\langle G\rangle\ \ge\
 \pi\big(1-2\sqrt{p/3}-p\big)-a-\frac4{Ma}.
$$

With $a=1/32$ and $h\downarrow2\delta$ the mean generator exceeds **$1.538\cdot10^{10}$**. For the separate calibration task on $[0,0.31]$, taking $M=10^9$ and $a=1/16000$ gives **$1.5705\cdot10^{10}$** as a strict lower bound.

For the clock spectrum $G=2\pi\mathrm{diag}(0,\ldots,D-1)$, reverse the order of inputs. The generator can then be taken as $2\pi(D-1)I-G$ because the additional phase is global. Both bounds apply, so $2\pi(D-1)>2(1.538\cdot10^{10})$ in the coupled case. Thus $D>4.89\cdot10^9>2^{32}$. This is a bandwidth result for a consecutive ladder. A sparse ladder with freely chosen large gaps would require its own dimension argument. For a collective measurement of several identically encoded elements, the generator is the sum over elements, so the bound applies to that sum.

For a pair readable on its own at full load, $N\langle G\rangle=\mu B$, where $N$ is the coordinate pair density, $\mu=10^{-3}$ and $B=1/4096$. Therefore $N<1.59\cdot10^{-17}$. The [launch cone calculation](README.md) then gives fewer than $2.4\cdot10^{-18}\chi$ pairs in the initial section of any past cone through $t=0.60$. This includes redesigned packets with the same rate functions and mean load. It does not constrain clock architectures that change the underlying equations.

## 3. A third duration without extra mean stress

Let $w_3=1/40=w_1/2$, $`f_j=(1-s/w_j)_+^2`$ and $`J_j=\int f_j\,dt`$ through the stopping event. Give three independent registers of equal dimension the rates

$$
 g_1=f_1-f_3/4,\qquad g_2=f_2,\qquad g_3=f_3/4.
$$

With $h_1=1/w_1$ and $`s<w_3`$, $g_3=(1/2-sh_1)^2$ and $g_1=3/4-sh_1$. Above $w_3$, $g_3=0$ and $g_1=f_1$. Both pieces join with matching first derivatives. All rates are nonnegative, decreasing while active and convex. Use the same total baseline $m_0$ per active element as in [Material](README.md), divided equally if desired. Symmetric level probabilities in every register give mean energy $m_0+\pi(D-1)(f_1+f_2)$. Its density derivative is exactly the original one too. The three stored phases are

$$
 Q_1=J_1-J_3/4,\qquad Q_2=J_2,\qquad Q_3=J_3/4 .
$$

Recover $J_1=Q_1+Q_3$, $J_2=Q_2$, $J_3=4Q_3$. The pressure and energy agree in expectation. Their fluctuations can change.

**A finite precision allowance for the split.** Let $d=2^{36}$ and take $D=4d=2^{38}$ on each active ladder. Prepare level $4m+r$ with amplitude $a_m/2$ where $a_m$ is the normalized [shaped packet](../Read/README.md) of length $d$ and $0\le r<4$. This is symmetric. In the tensor decomposition by quotient and remainder, the final state factors into that packet with phase $4Q_j$ and an independent two-bit packet with phase $Q_j$. Read only the quotient. Since $0\le Q_j\le J_2<0.09$ on the stated expanding histories, $4Q_j<0.36$ fits the signed principal interval without clipping. The bound follows from the width estimate in Material with $\theta_0>0.482$.

A systematic phase displacement up to $6.25\cdot10^{-12}$ per $Q_j$ becomes at most $2.5\cdot10^{-11}$ on the quotient. The readout bound gives error at most $10^{-10}$ there, hence $2.5\cdot10^{-11}$ on each $Q_j$. The resulting errors on $(J_1,J_2,J_3)$ are bounded by $(5,2.5,10)\cdot10^{-11}$. Using the stated two-register failure bound conservatively for each marginal gives joint failure below $4.5\cdot10^{-11}$. This uses the ideal preparation and measurement assumptions in Read. The mean load is maintained by recalculating $N$ and $m_0$ for the enlarged $D$.

## 4. Partial loading and characteristic speeds

Let a fraction $0<\lambda\le1$ of the original $N$ elements be active. Give each inert element constant mass $\mu/N$, the launch mean of an active element. For common comoving expansion, the density of active elements is $\lambda N/V$ and their rate calibration uses their own launch density $\lambda N/6$. Equivalently each can sample the total density of a single co-moving medium with composition held fixed. The combined energy and pressure are

```math
 u_\lambda=\mu\,[1+B\lambda(f_1+f_2-2)],\qquad
 r_\lambda=u_\lambda/V,\qquad p_\lambda=-u_\lambda'/V.
```

In particular the launch energy remains fixed, including for the split. The limit $\lambda=0$ is a dust solution on which one may integrate hypothetical rates. No active element is there to store them. It is a mathematical control for an absent instrument. The full-load slope table above cannot automatically be applied to arbitrary $\lambda$.

For a **single constrained fluid** at fixed composition, $c_s^2=(u_\lambda''-u_\lambda')/(u_\lambda-u_\lambda')$. Inert mass adds a positive denominator. For **separate freely moving fluids**, the two components may share a homogeneous geodesic flow, but their longitudinal perturbations have the active sound speed and a dust mode. The derivative of a homogeneous mixture does not describe both. A mechanism enforcing common motion away from homogeneity would have to be supplied.

The split also respects the original speed and energy bounds for all level populations. Each rate has coefficient in $[0,2]$ in the normalized energy, and the sums of $g_j,-g_j',g_j''$ are the unsplit sums wherever derivatives exist. Thus on expansion the same upper bound $c_s^2<0.493$ holds. For arbitrary compression the extra linear piece requires another check. Write $A=1-2B$ and $S_2=w_1^{-2}+w_2^{-2}$. Below $w_3$ the active linear rate satisfies $g_1\ge1/4$, $g_1'=-h_1$, $g_1''=0$. Applying the square completions in Material to the two quadratic rates gives, for active material,

```math
\begin{aligned}
 (u+u')/\mu&\ge A+2B(1/4-h_1-S_2)>0,\\
 (3u+2u'-5u'')/\mu&\ge 3A+2B(3/4-2h_1-34S_2/3)>0 .
\end{aligned}
```

The bounds above $w_3$ follow from the unsplit calculation. The dominant energy condition and $0\le c_s^2<3/5$ thus survive, interpreting the speed one-sidedly at cutoffs. This is a local fluid statement. The dust degeneracy and possible caustics remain.

## 5. A finite local count

Use the length scale $L$ and $\chi=\kappa L^2/\kappa_{\rm phys}$ of [Material](README.md). In a launch ball of proper radius $0.10L$ that fits inside the periodic cell, the expected count in the continuum allocation is

$$
 \mathcal N_{\rm active}=\chi\lambda\frac{2\mu B(0.10)^3}{9(D-1)} .
$$

Take $\chi=10^{30}/\lambda$. This gives over **789 million** active elements for $D=2^{36}$ or **197 million** for the three-clock design with $D=2^{38}$. For the alternative $D=2^{60}$ uniform design a finite choice $\chi=10^{36}/\lambda$ gives over **47 million**.

These elements can lie in a common causal neighbourhood. Through $t=0.60$ every scale grows by at most $e^{0.484(0.60)}<1.34$, allowing the stated shear. The clocks have stopped by $t=0.26$. A path straight in the initial comoving frame from any point in that ball at $t=0.30$ to its centre at $t=0.60$ needs proper speed at most $1.34(0.10)/0.30<1$. This proves causal room for collection. It supplies no collection apparatus and budgets none of its stress.

Large $\chi$ requires a corresponding physical length and a rescaled matter model. The continuum counts give no microscopic construction of discrete, synchronized clocks, no bound on their local gravitational fluctuations and no guarantee that their records can be compared without disturbance. For fixed $\chi$ the number of active elements vanishes with $\lambda$.

## Replay

Run **python -B resources.py**. The [standard-library checks](../../../../papers/observation-2026-12-24/Inside-R113/Material/resources.py) use exact rational inequalities, taking the stated slope intervals and packet guarantee as inputs. They check the accessible spans, constants in the Fourier bound, split, speed limits and count estimates. See [resources.txt](../../../../papers/observation-2026-12-24/Inside-R113/Material/resources.txt).
