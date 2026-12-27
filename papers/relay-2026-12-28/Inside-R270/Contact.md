# When a one-site detector misses a moving clock

**R266 · The two-clock contact theorem · Mathematical draft**

*Dependency from the R268 edition. Source references outside this selection are named in plain text. See the [verification guide](Checks.md).*

[Guide](README.md) · [Base law](Meet.md) · Local clock (R268, Stay.md) · One clock (R268, contact.py) · Two clocks (R268, twin.py)

## 1 · The result

A tiny change in each step of a moving wave can operate an internal clock. If the change permits a pause, a detector that only registers simultaneous occupation of the same site can lose a finite fraction of events. An apparatus that also accepts a separation of one site recovers the original large-distance law. The extra events carry a specific part of the clock reading.

Take two distinguishable walkers with arbitrary normalized joint directions $\xi$ at $-L,+L$ on the line. Coin parameters $`0<a,b<1`$ are fixed and need not coincide. Each carrier has a clock qubit, initially the equal superposition of two controls with signs $\epsilon_i=\pm1$. For fixed real $h_i$ let carrier $i$ use the local step (R268, Stay.md) at

$$
\lambda_i=\epsilon_i h_i/(2L).
$$

The particles propagate freely until first detection. After each tick test the signed separation $d=x_2-x_1$. A hit is removed into a fresh orthogonal record with both directions and both clocks kept. Freeze the clocks there. The **wide** detector accepts $`d\in\{0,1\}`$. A step can close at most two sites, so it never skips that set from the right. The **vertex** detector accepts only $d=0$. It allows crossings and records any later first coincidence. These are separate experiments. In either case measure both clock qubits in the Pauli X basis. Use scaled coordinates $\tau=t/L$, $X=m/L$ with $m=x_2$.

Use the unperturbed free velocity measure $\nu_\xi$ of [Meet §1](Meet.md). Keep inward velocities $u>v$ and define $P$ by depositing weight

```math
K(u,v)\,d\nu_\xi,\qquad K(u,v)=\frac{2(u-v)}{(1+u)(1-v)}
```

at $(\tau,X)=(2/(u-v),(u+v)/(u-v))$. Thus $u=(X+1)/\tau$ and $v=(X-1)/\tau$. Set $u_1=u,\ u_2=v$ and

$$
\delta_i=h_i\tau\sqrt{1-u_i^2}/2,\qquad
p_i(+)=\cos^2\delta_i,\qquad p_i(-)=\sin^2\delta_i .
$$

**Theorem.** For the wide detector the unnormalized measure of each readout $(s_1,s_2)$ converges weakly to

```math
p_1(s_1)p_2(s_2)\,P .
```

The sign product is $(-1)^d$ exactly, even at finite separation. For the vertex detector only the two equal-sign outcomes occur. Each has the same weak limit as for the wide detector. The statement includes total mass and fixed scaled deadlines. At zero limiting mass no conditional reading is asserted.

* The wide detector retains the full scaled base law. At a given limiting event the two readings are independent with means $\cos(2\delta_i)$, even for entangled initial directions. Averaging over velocities can correlate them.
* The vertex detector retains only the fraction $(1+\cos(2\delta_1)\cos(2\delta_2))/2$ at that event. Conditioning on a vertex hit can create a strong apparent clock correlation.
* Set $h_2=0$. The vertex detector always reports a positive first clock. Its limiting hit measure is $`\cos^2\delta_1\,P`$. The adjacent channel of the wide detector carries the missing $`\sin^2\delta_1\,P`$ and a negative first clock.

These are weak limits. They need neither uniform convergence at individual sites nor a universal continuum limit. There is no assertion that a later return has small amplitude on each microscopic path.

## 2 · Exact parity accounting

For one walk the two steps satisfy $J U_\lambda J=-U_{-\lambda}$, where $J$ multiplies site $x$ by $(-1)^x$. The survival and detector projections commute with each positional parity. Switching the sign of one control therefore multiplies the first-hit amplitude at a given tag by $(-1)^{t+x_i-x_i(0)}$. Commute $J$ through the surviving factors and evaluate it at both endpoints. The superposition on each clock is an X eigenstate of exactly that sign. The initial separation is even, so their product equals $(-1)^d$. This identity holds for any control strength of this walk. It does not compute the masses on those parities.

## 3 · Renewal at the detector

Compare the **free traces** with the first records. This handles returns after a crossing. Use normalized Fourier measures. Let $p=k_1+k_2$, $k=k_1$, $k_2=p-k$. With forward convention $e^{ikx}$ the fibre at fixed $p$ has symbol

$$
W_\lambda(p,k)=U_{a,\lambda_1}(k)\otimes U_{b,\lambda_2}(p-k).
$$

Let $B$ restrict a fibre vector to detected separations, retaining all four directions at each. The component at gap $d$ is the integral against $e^{ikd}$. The launch has transform $e^{iL(p-2k)}\xi$. Denote the free trace generating function at $B$ by $F_L$, summing $t\ge0$ with multiplier $q^t$. Denote the first-detection transform by $Y_L$. For $|q|<1$,

```math
F_L=\Gamma_\lambda Y_L,\qquad
\Gamma_\lambda=B(I-qW_\lambda)^{-1}B^\dagger,\qquad
\|\Gamma_\lambda^{-1}\|\le2 .
```

Split the free evolution at its first visit, inserting survivor and detector projections. The remainder is unrestricted free propagation from that visit, giving this convolution. This is the operator renewal method of [Bourgain, Grünbaum, Velázquez and Wilkening](https://arxiv.org/pdf/1302.7286#page=6). For any spectral value $z$ of the unitary, the real part of $(1-qz)^{-1}$ exceeds $1/2$. The compression uses $BB^\dagger=I$, giving the inverse bound. First detection as a map to the whole time sequence is also a contraction, by summing the probability removed at each step.

At zero control separation parity is conserved. The return matrix for the wide detector is block diagonal with two identical blocks, each the vertex return matrix. The blocks agree by translation in gap. This equality need not hold at nonzero control.

## 4 · No concentration on omitted frequencies

Take boundary values $q=e^{i\theta}$ in mean square for $Y_L$. At zero control the regular band charts of [Meet §3](Meet.md) omit critical values of the free map to $(p,\theta)$ and images of product degeneracies. These images have area zero and zero free joint spectral mass. The momentum law has bounded density in each band, the exceptional sets in momentum space have zero area by analyticity, and the regular map is locally diffeomorphic. This includes equal coins.

An estimate makes the cutoffs uniform for controls tending to zero. Let $S$ translate both walkers one site to the right and $W$ denote the free step on the full line. For any fixed Laurent polynomial $f$, apply $f(W,S)$ to the launch before monitoring. For large $L$ every preparatory step and its inverse lie beyond detector range. Starting with $W^j$ times the source shifts the first-hit series by $q^{-j}$, including negative $j$, with no nonzero terms cut off. Translation multiplies by $e^{ip}$. By contraction and Parseval,

```math
\int |f(e^{-i\theta},e^{ip})|^2\|Y_L\|^2
\,\frac{dp\,d\theta}{(2\pi)^2}
\le \|f(W,S)\psi_L\|^2 .
```

The right side tends to the integral of the same squared polynomial against the zero-control free joint spectral measure. The launch phase drops out and the finite powers vary continuously in operator norm. Uniform approximation of square roots of nonnegative continuous tests by Laurent polynomials implies that every weak subsequential limit of the detector spectral measures is dominated by that free law. This bounds the mass lost by smooth cutoffs to compact regular patches, uniformly in the limit. It works for all four control choices and their finite linear combinations by Cauchy–Schwarz. In particular no extra mass can hide in a shrinking neighbourhood of a threshold.

## 5 · The two lifts of a contact

On a compact regular patch the free trace at gap $d$ is

```math
\int e^{iL(p-2k)+ikd}(I-qW_\lambda(p,k))^{-1}\xi\,\frac{dk}{2\pi}.
```

Take radial boundary values. At zero control a product eigenphase $\omega$ satisfies $\theta+\omega=0$ modulo $2\pi$, with $\omega_k=u-v$ at fixed $p$. On inward branches this is positive. For $q$ just inside the disk those poles move below the real $k$ axis. Shrink the patch if necessary. Moving the contour down a fixed small distance isolates precisely the inward poles. The determinant is a Laurent polynomial with simple roots on the circle here. Other roots stay away from the strip by compactness. The same deformation therefore works for sufficiently small real controls. The shifted integral is exponentially small in $L$ for fixed $d$. Clockwise residues from simple poles contribute

```math
e^{iL(p-2k)+ikd}\,\Pi_\lambda\xi/(\partial_k\omega_\lambda)
```

at each pole, with $\Pi_\lambda$ the product eigenprojector. The same contour for the fixed Fourier indices of $\Gamma_\lambda$ gives smooth local boundary values including the shifted integral. The inverse bound persists by continuity. With no inward pole the transfer tends to zero on the patch.

By [Meet §3](Meet.md) there is just one regular inward mode modulo the simultaneous lift $(k_1,k_2)\mapsto(k_1+\pi,k_2-\pi)$. At zero control the two representatives have the same projector and velocities. Each individual eigenvalue changes sign. Each derivative $r_i=\partial_{\lambda_i}\arg\lambda_{\rm band}$ of its phase changes sign as well, by the parity relation in §2. Stay (R268, Stay.md) gives $r_i^2=1-u_i^2$.

At fixed $(p,\theta)$ implicit differentiation gives $\partial_{\lambda_i}k=-r_i/(u-v)$. Thus the two phases $L(p-2k)$ change by opposite amounts, up to $O(L^{-1})$,

$$
\pm z,\qquad z=\epsilon_1 z_1+\epsilon_2 z_2,\qquad
z_i=h_i\tau r_i/2 .
$$

All nonoscillating factors change by $O(L^{-1})$. For $d=0$ the two residues add with factor $\cos z$ relative to the unperturbed trace. For $d=1$ the lift also contributes a minus sign from $e^{ikd}$, giving factor $i e^{ik}\sin z$. By §3 the return inverse tends to two identical uncoupled blocks. Consequently, writing $Y_0$ for the unperturbed *vertex* first-hit vector at the same $L$,

```math
Y_{\epsilon,\mathrm{wide}}=
\binom{\cos z\,Y_0}{i e^{ik}\sin z\,Y_0}+o(1),\qquad
Y_{\epsilon,\mathrm{vertex}}=\cos z\,Y_0+o(1).
```

The error is uniform on each compact regular patch. The vertex formula includes the full free return matrix for this detector. Deleting the odd tags after a wide run need not give the vertex answer at finite $L$.

## 6 · Read both clocks

The initial superposition and final X projection assign coefficient $1/4$ per control pair, with a factor $\epsilon_i$ for each negative outcome, up to an irrelevant overall sign. Expand the sine and cosine of $z$. With $C_i=\cos z_i,\ S_i=\sin z_i$ the factors multiplying $Y_0$ are

| X outcomes | Gap zero | Gap one |
|---|---|---|
| Both positive | $C_1C_2$ | 0 |
| First positive | 0 | $i e^{ik} C_1 S_2$ |
| Second positive | 0 | $i e^{ik} S_1 C_2$ |
| Both negative | $-S_1 S_2$ | 0 |

For the vertex experiment keep only the gap-zero column. For the wide experiment the squared factors give exactly the products in §1. These products are independent of the choice of lift.

To pass from spectral weights to tags, apply Parseval to two copies of the transform shifted by $(\Delta\theta,\Delta p)=(w/L,y/L)$ relative to one another, as in [Meet §4](Meet.md). On compact regular patches the new smooth factors contribute just their squared moduli in the limit. The common phase $L(p-2k)$ supplies $e^{i(w\tau+yX)}$, since the derivatives of $p-2k$ with respect to $(\theta,p)$ are $(2,u+v)/(u-v)$. The unperturbed transfer contributes $`K\,d\nu_\xi`$ by the inward change of variables there. For cutoffs, first approximate each transfer in mean square by its smooth regular part using §4. Translation preserves that error, so Cauchy–Schwarz controls the product. Remove the cutoffs after taking the limit. Convergence of characteristic functions including the mass proves the asserted weak limits. Fixed scaled deadlines follow since $P$ assigns no mass to a single time. This finishes the proof on paper.

## 7 · Checks that could have failed

Take $a=0.6,b=0.8$, launch $RR$ and stop at $3L$. The numbers are probabilities per launch. The two detectors are simulated separately, including surviving paths after a crossing. The scaled targets use velocity integration.

| Controls | Detector | $L=96$ | Large-distance target |
|---|---|---:|---:|
| $h_1=\pi/2,\ h_2=0$ | Wide | 0.1002582 | 0.0993279 |
| Same | Vertex | 0.0148364 | 0.0145271 |
| $h_1=\pi/2,\ h_2=\pi/3$ | Wide | 0.1000907 | 0.0993279 |
| Same | Vertex | 0.0559979 | 0.0558528 |

The single-clock run (R268, contact.txt) includes a second strength, zero control and tag moments. The joint run (R268, twin.txt) checks all four X masses, the product constraint, small direct four-arm evolutions and the scaled moments. At $L=96$ the largest absolute discrepancy across the four wide joint masses is below 0.000595. There is no rate claim. The two simulations are numerical checks of ideal dynamics. No physical data enter.

**Selection example.** At a fixed inward ray choose the two $h_i$ so both $\delta_i=\pi/4$. The wide detector gives all four outcomes equally often in the limit at that ray. The vertex detector keeps half the mass. Among its hits the two readings always agree and each is individually unbiased. This is a testable selection effect, even with initially independent clocks. Use shrinking velocity bins after taking the large-distance limit, at a point with positive limiting density.

This theorem concerns the X measurement with a specified launch and record. The implementation proof (R268, Implementation.md) extends the weak-control result to a wider class. It still assumes a fixed direction basis, contact apparatus and initial preparation. The clock comparison (R268, Scale.md) states what can actually be inferred from the agreement of speed scales.
