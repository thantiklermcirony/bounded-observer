# Can the apparatus run itself?

**Daniel John Murray · Bounded Observer · R188 · A finite autonomous construction**

[Guide](README.md) · [Lower bound](Rigidity.md) · [Original phase circuit](Carrier.md) · [Design calculations](autonomy.py)

**Yes, if the interaction law can be engineered.** One time-independent, positive Hamiltonian can run a finite program, apply the R187 square-root phase to within a prescribed error and return its clocks and working registers. It uses three synchronized clocks, interactions on neighboring sites and a fixed initial state. No external sequence of switches or stopping time depending on the sources is needed.

For $L=\log(1/\epsilon)$ the required integrated source operator norm still has order **$\Theta(L)$**. The construction below also bounds the dimension of each clock and the total Hamiltonian norm by $O(L\log L)$ at fixed cycle time. The worst spectral width must be at least $\Omega(L)$ in this class. There is a logarithmic gap in the spectral cost. The constants in the construction are very large.

The model assumes an ordinary unitary time evolution with an internal device controlling its own operation. It does not derive time, the clock state, the gate list, the source law or gravity. Its three finite sites give locality of interactions. Unlike the wave links in [Carrier](Carrier.md), a finite graph Hamiltonian here carries no exact relativistic signal cone.

Finite autonomous clocks and small clock disturbance have substantial precedent, including [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591). The argument below makes the estimates explicit for this source-dependent task. It is a mathematical construction, with no priority or hardware claim.

## 1. What is being approximated?

Use dimensionless time with a cycle of length 2 and $\hbar=1$. For a physical cycle of duration $2\tau$, multiply all displayed energies by $\hbar/\tau$. Let $x_1,x_2,x_3\in[-1,1]$ be static source labels, with $s=\sum_i x_i$. The desired transformation on an initially fixed apparatus state $\Omega$ is

```math
 e^{-2iH(x)}\Omega \simeq e^{i\phi(s)}\Omega,\qquad
 \phi(s)=-6(768768)\int_0^1
       \left(\sqrt{1+[4t(1-t)]^3s/108}-1\right)\,dt .
```

The joint vector error is at most $\epsilon$ for $0<\epsilon\le1$, uniformly over the cube. One may use commuting source observables with these spectra, since the dynamics preserve each source sector and the uniform bounds extend to superpositions. The finite apparatus dimension excludes the source systems themselves. Fix $\epsilon$ once when building the apparatus.

The Hamiltonian has the form $H_{\rm fixed}+\sum_i x_i V_i$. We charge the exposure

```math
 \mathcal A=2\sum_i\|V_i\| .
```

Here and throughout, $`\|\cdot\|`$ on operators is the spectral norm. The factor 2 is the full duration, including the read window. All preparations and matrix entries are fixed independently of the realized source values. At intermediate times the clocks can interact with the system. No coupling is chosen by feedback.

## 2. A list of local operations

Take the finite junction circuit in [Carrier, §5](Carrier.md), with the wave mechanism for its rotations replaced here by transport of a register. Put

```math
 P=1024,\quad \kappa=\pi/12,\quad
 M=\lceil2\log_2(24P/\epsilon)\rceil,\quad
 \ell=-768768(16/35)/36 .
```

For clarity, the circuit approximates $\exp(i[\phi(s)-\ell s]/P)$ by a trigonometric polynomial $p(s)=\sum_{j=-M}^M c_j e^{-ij\kappa s}$ to $\delta\le\epsilon/(12P)$, with $\sum|c_j|\le2$. The coefficient and error bounds are proved by the arcsine expansion in Carrier. Use the diagonal integer operator $K_0$ with eigenvalues $-M,\ldots,M$ and two extra zero levels. The rotation $W=\exp(-i\kappa s K_0)$ between two fixed unitaries gives a unitary $U$ with blank amplitude $p/2$. With $R$ reflection about the complement of the blank, the sequence $-URU^\dagger RU$ then has blank amplitude $(3-|p|^2)p/2$ and orthogonal norm at most $|1-|p|^2|$. This gives vector error below $5\delta$ for one corrected block. After $P$ repetitions the error is below $5\epsilon/12$, by telescoping on the ideal blank trajectories.

Place one register of dimension $2M+3$ at each of three sites in the order $1,2,3$. All start blank. One block contains three signed rotations $W,W^\dagger,W$ separated and bracketed by four fixed gates at site 1. Adjacent fixed unitaries, including signs and reflections, can be combined. For a rotation with sign $\sigma=\pm1$, use the following seven operations in time order.

1. Apply the local phase gate at site 1.
2. Swap the registers at 1 and 2.
3. Apply the local phase gate at site 2.
4. Swap the registers at 2 and 3.
5. Apply the local phase gate at site 3.
6. Swap the registers at 3 and 2.
7. Swap the registers at 2 and 1.

At site $i$ the phase gate is $\exp(-iG_j)$ with

```math
 G_j=x_i(\sigma\kappa K_0-\ell I/(3P)).
```

Thus the working register returns home and the two others return to their blanks. Every rotation also supplies $\exp(i\ell s/(3P))$. Over the $3P$ rotations these scalar factors restore the linear part of the target, including during inverse rotations. They are charged to the sources. All other gates, including swaps, use fixed Hermitian logarithms of norm at most $\pi$ by diagonalization.

In total use $J=25P$ operations. Each site has a clock that controls its own phase gates. Clock 1 also controls the fixed gates and the swap on the first edge, clock 2 controls the swap on the second edge. Let $i(j)$ denote the clock of operation $j$. Define

```math
 G=4+\lceil M/3\rceil,\qquad S=JG,\qquad B=12JG .
```

All $G_j$ have norm at most $G$, since $\kappa<1/3$ and $|\ell|/(3P)<4$. Each depends on at most one source and has source derivative norm at most $G$. The integer $P$ stays fixed as $\epsilon$ decreases.

## 3. Build the profiles once

The following circular coordinate is a clock hand, with length 2 per turn. Integration uses ordinary length measure. A box of width $a$ is the density $1/a$ on $[-a/2,a/2]$ and zero elsewhere, continued with period 2. Write

```math
 N=\lceil\log_2(96B/\epsilon)\rceil,\qquad
 H_N=\sum_{r=1}^N 1/r,\qquad K=32J H_N .
```

Let $f_a$ be the circular convolution of a width-$`a`$ box with $N$ additional boxes of widths $a/(rH_N)$ for $r=1,\ldots,N$. It has integral one, support in $[-a,a]$ and supremum at most $1/a$. For the pulse of gate $j=1,\ldots,J$ use

```math
 w_j(y)=f_{1/(4J)}(y-(j-1/2)/J).
```

Use the same real initial wavefunction $`\psi=f_{1/(16J)}/\|f_{1/(16J)}\|_2`$ for each clock. The three preparations are independent copies with matched starting positions. This synchronization is a resource.

For $0\le r\le N$ the weak derivatives satisfy

```math
 \|w_j^{(r)}\|_1\le K^r r!,\qquad
 \|\psi^{(r)}\|_2\le\sqrt2 K^r r! .
```

Differentiate one each of the first $r$ additional boxes. The derivative of a width-$`b`$ box is a signed pair of point masses of total variation $2/b$. Convolution with the remaining boxes gives the first estimate. For the second, the base box has $L^2$ norm $1/\sqrt a$, and the smoothed function has norm at least $1/\sqrt{2a}$ by its support and integral. This finite-order construction controls spectral leakage without assuming a nonzero compactly supported analytic pulse.

## 4. A comparison evolution with an exact clock hand

First work in three full circular wave spaces. Define the multiplication operator

```math
 V(y;x)=\sum_{j=1}^J w_j(y_{i(j)})G_j(x),\qquad
 H_\infty=\sum_{i=1}^3(-i\partial_{y_i})+V(y;x).
```

The argument $y$ is an operator coordinate. The Hamiltonian is time independent. Pulses tied to one clock have disjoint supports, so $`\|V\|\le B`$ and $`\sum_i\|\partial_{x_i}V\|\le B`$. The latter follows by grouping the local phase gates by source clock. This intermediate clock has spectrum extending downwards without bound. Only its finite compression in §5 is used as the device.

For initial position $y$ the solution at position $y+t\mathbf1$ is the initial packet times the working-register evolution with generator $V(y+t\mathbf1;x)$. This follows by differentiating along the translated coordinate. Each initial offset obeys $|y_i|\le1/(16J)$. Each pulse traverses its whole unit area in its assigned time slot, since its radius plus offset is at most $5/(16J)<1/(2J)$. Thus all gates occur in order with no overlap on the occupied paths. The solution for every $1\le t\le2$ is exactly the freely translated packet times the same program output. This claim includes any working input. The approximate part so far is the algebraic synthesis of the intended target phase.

**Uniform frequency tail.** Denote the comparison solution by $\Psi(t)$. In one initial coordinate $y_i$ and any real $y$,

```math
 \int_0^t\|\partial_{y_i}^r V(y+u\mathbf1;x)\|\,du
 \le S K^r r!,\qquad 1\le r\le N,\quad 0\le t\le2 .
```

This uses at most one full period of each profile. Let $U_t(y)$ denote the working evolution along that path. Take its Taylor coefficients in one initial coordinate up to degree $N$, weighting order $r$ by $h^r$ for a positive $h<1/K$. In the interaction picture of the unperturbed real path, the zeroth-order factors are unitary. Expanding the difference of the generators in the ordered integrals gives

```math
 \sum_{r=0}^N\frac{h^r}{r!}\|\partial_{y_i}^r U_t(y)\|
 \le \exp\left(S\sum_{r=1}^N(hK)^r\right).
```

Indeed the norm sum for one insertion is bounded by the sum of the generator derivative norms with these weights. Integrating the product over ordered times is bounded by the corresponding power of the integrated sum divided by the factorial. Only finite-order coefficients are used. One may smooth all boxes by a common approximate identity and take the limit in the weak derivative bounds to justify the calculation at break points.

Put $h=N/[K(S+2N)]$. Then $hK\le1/2$ and the exponential is at most $e^N$. The product with the initial packet contributes at most $2\sqrt2$ in the weighted derivative sum in $L^2$, by §3 and the product rule. Translation preserves these norms. Hence

```math
 \|\partial_{y_i}^N\Psi(t)\|_2\le 2\sqrt2\,e^N N!h^{-N}.
```

Let $\Pi$ retain Fourier modes $e^{i\pi m y}/\sqrt2$ with $|m|\le D$ on each clock, where

```math
 D=\lceil2K(S+2N)\rceil .
```

By Parseval, summing the squared tails of the three coordinates and using $N!\le N^N$,

```math
 \|(I-\Pi)\Psi(t)\|
 \le 2\sqrt6\,\left(\frac{e K(S+2N)}{\pi D}\right)^N
 \le 6\,2^{-N}=:\eta\le\frac{\epsilon}{16B}.
```

The bound holds throughout the cycle. Estimating leakage at the endpoint alone would not control the compressed dynamics.

## 5. The actual finite Hamiltonian

On the retained subspace define

```math
 C=D+\lceil4S/3\rceil+1,\qquad
 H(x)=\Pi H_\infty(x)\Pi+3\pi C I .
```

This is an explicit finite matrix. In one clock the kinetic term is $\pi m$. For each pulse, its $(m,n)$ entry is half the integral of $w_j(y)e^{-i\pi(m-n)y}$. The integral is a translation phase times the product of sinc factors for the boxes, with $\mathrm{sinc}(v)=\sin(v)/v$ and argument $\pi(m-n)b/2$ for each width $b$. No dependence on propagation time or the source values is hidden in the projection. The matrix remains affine in the three sources. Each term couples only a single site or adjacent sites. Projection is a tensor product of local projections.

Start in the normalized projection of the comparison input, with all registers blank. This is a product of truncated clock packets, fixed before any source choice. Remove the constant energy phase temporarily. The projected comparison solution obeys the finite equation with residual $\Pi V(I-\Pi)\Psi(t)$, because the free derivatives preserve the projection. Its norm is at most $B\eta$. Dividing throughout by the **initial** projection norm, greater than $1/2$, and integrating with the finite unitary bounds the state discrepancy by $4B\eta$ for $t\le2$. During the read interval the normalized projected comparison solution factors exactly into the freely translated finite clocks and the program output. At $t=2$ the clocks return and the shift phase is one. Therefore

```math
 \boxed{\|e^{-2iH(x)}\Omega-e^{i\phi(s)}\Omega\|
 \le4B\eta+5\epsilon/12<\epsilon .}
```

For an internal indication of readiness use the first clock's positive effect given by compressing the position indicator of $[9/8,15/8]$. For $5/4\le t\le7/4$ the ideal packet lies entirely inside that arc. At launch it lies outside. The actual vector differs from the corresponding unprojected comparison by at most $(4B+2)\eta$, up to the common shift phase. Hence the probability of a wrong indication in these two cases is at most $((4B+2)\eta)^2$. This statement concerns a possible read. The return estimate assumes the unmeasured evolution. Irreversibly recording the indication requires an additional store. The calculation does not give a perpetual sequence of undisturbed reads.

## 6. Costs and a lower bound independent of the energy zero

The finite durations and source norms give $\mathcal A\le2B=24JG$. Each clock and its assigned interactions have spectrum between $\pi(C-D)-4JG$ and $\pi(C+D)+4JG$ by the operator norm bound. In particular

```math
 0<H(x)<6\pi C I .
```

The free kinetic expectation on each initial packet is zero by conjugate symmetry. The unprojected launch packet sees no pulse, so the initial mean energy differs from $3\pi C$ by at most $4B\eta$ in the specified energy convention. Mean energy is conserved. Adding a scalar offset alone has no observable significance. This construction specifies the full spectrum bound, the initialized clocks and their exposure. It does not assign a thermodynamic cost to building the device.

Each clock has $2D+1$ levels. The total apparatus dimension is $[(2D+1)(2M+3)]^3$. Since $M,N,S=O(L)$ and $H_N=O(\log L)$, the clock levels and energy bound grow as $O(L\log L)$. The exposure grows as $O(L)$. The [lower bound](Rigidity.md) applies unchanged to the path $x_1=x_2=x_3=-q$. Thus **autonomy and positivity do not increase the order of the necessary source exposure** in this class.

There is also a lower bound on the total spectral width. For any such affine autonomous fit of duration 2 put $`W_*=\sup_x\mathrm{diam}\,\mathrm{spec}\,H(x)`$. On a signed ray $q\sigma$, the derivative $V_\sigma=(H(\sigma)-H(-\sigma))/2$ has spectral diameter at most $`W_*`$ by the variational bounds on the extreme eigenvalues. Subtract $\langle\Omega,V_\sigma\Omega\rangle I$ from it. The subtracted scalar is linear in signs and cancels in the connected product of [Rigidity, §1](Rigidity.md). Each remaining derivative has norm at most $`W_*`$. Summing over eight signs gives connected action at most $`16 W_*`$. Vector error $\epsilon$ gives at most $2\epsilon$ error in each overlap and $8\epsilon$ in their product. The connected lower bound therefore implies $`W_*=\Omega(L)`$ at fixed duration. This applies to the combined device. No lower bound on mean clock energy alone follows from it.

| Joint error budget | Levels per local clock | Levels per register | Exposure ceiling |
|---|---:|---:|---:|
| $10^{-3}$ | 7,538,235,870,989 | 103 | 12,902,400 |
| $10^{-6}$ | 10,569,253,870,139 | 143 | 17,203,200 |

These are **sufficient** sizes from conservative bounds. The [script](autonomy.py) checks the design inequalities and separately evolves a small one-clock, two-gate example with noncommuting rotations. At cutoffs 12 and 24 the two-gate vector errors are about 0.144 and 0.088. It does not allocate the large matrices in this table. The large-system guarantee comes from the estimates above.

The main lesson is an ambiguity. Even an internally timed, energy-bounded apparatus can encode a chosen nonlinear law with increasing accuracy. Explaining **why** the law should be selected requires additional restrictions on how the clock, sources and interactions arise.
