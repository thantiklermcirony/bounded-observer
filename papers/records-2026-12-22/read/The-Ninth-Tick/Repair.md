[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Repair.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A finite walk with a single low-frequency cone

**Bounded Observer · Constructive alternative [D] · 20 December 2026**

The [original four-component step](Wave.md) leaves gapless modes near $(\pi/2,\pi/2,\pi/2)$ even after opening a mass gap at zero momentum. Changing the spatial gates can remove **every** unwanted zero and zone-edge mode on an open range of parameters. No momentum filter or global normalization is needed.

The price is measurable. The modified walk mixes chiralities away from the origin, permits a component to stay put, and has a smaller long-wave speed in lattice units. It predicts different finite-angle clock readings. These are two competing microscopic rules. The existence of a repair does not explain why a universe would select it.

[Independent numerical checks](../../collection/The-Ninth-Tick/repair.py) · [Algebraic checks](../../collection/The-Ninth-Tick/Repair.lean)

## 1. A specific choice of local gates

Use $\alpha_j=\tau_z\otimes\sigma_j$, $\beta=\tau_x\otimes I$ as in the original walk, with $j=x,y,z$. All four are Hermitian involutions and pairwise anticommute. Fix one angle $\phi$ for all three directions. Put $v=\sin\phi$, $w=\cos\phi$. For momentum $k_j$ define

```math
\begin{aligned}
S&=e^{-i\phi\beta/2},\qquad K_j=\sin k_j\,\alpha_j-\cos k_j\,\beta,\\
W_j&=S e^{-i\phi K_j} S,\qquad
U=W_z W_y W_x e^{-i\mu\beta}.
\end{aligned}
\tag{1}
```

Since $K_j^2=I$, the middle exponential is exactly $w I-i v K_j$. Multiplying out,

$$
W_j=d_j I-i(a_j\alpha_j+b_j\beta),\qquad
u_j=1-\cos k_j,\quad
d_j=1-v^2u_j,\quad a_j=v\sin k_j,\quad b_j=vw u_j .
\tag{2}
$$

Indeed $S\alpha_jS=\alpha_j$ and $S$ commutes with $\beta$. Here $d_j^2+a_j^2+b_j^2=1$. The added term $b_j\beta$ is a Wilson term in the same mass direction on every spatial leg. It vanishes quadratically in $k_j$ at the origin. At $\phi=\pi/2$ the original walk is recovered. That endpoint lies outside the safe region proved below.

**Real-space implementation.** Define $R_j=(-\beta+i\alpha_j)/2$. Then $K_j=e^{-ik_j}R_j+e^{ik_j}R_j^\dagger$. The algebra gives $R_j^2=0$ and

$$
R_j^\dagger R_j=(I+i\alpha_j\beta)/2,\quad
R_j R_j^\dagger=(I-i\alpha_j\beta)/2.
$$

These are orthogonal complementary rank-two projectors. Along direction $j$, pair the first subspace at each site with the second at its positive neighbour. On each pair $K_j$ interchanges the two subspaces via $R_j$ and its adjoint. Distinct pairs use disjoint internal channels. Their independent rotations by $\phi$ implement the middle gate in one bond layer. Equivalently one may colour the bonds into separate layers if a machine can touch a site only once per layer. Combining consecutive on-site rotations gives three bond layers and four on-site layers under the disjoint-channel convention. There are only four internal components throughout, and the completed step moves at most one site per coordinate.

**Relation to earlier work.** [Arnault](https://arxiv.org/abs/2105.12314) develops unitary Wilson fermions in a quantum automaton. [Gupta and Short](https://arxiv.org/pdf/2601.15885#page=7) use pairs of projectors, including a stay amplitude, to modify the conventional three-dimensional walk. Their displayed Weyl factors use rotated Pauli directions. Here every spatial leg directly mixes the two chiral blocks through the same $\beta$. The argument below concerns this particular product and gives quantitative spectral bounds on its full momentum cube. We make no priority claim for Wilson terms or split steps.

## 2. The gap theorem

For principal momenta $-\pi\le k_j\le\pi$ take

$$
\boxed{0<\phi<\pi/6,\qquad 0\le\mu<\pi-6\phi.}
\tag{3}
$$

The eigenphases of $U$ are in $[-(6\phi+\mu),6\phi+\mu]$. At $\mu=0$ the only point with eigenvalue $+1$ is $k=0$, where $U=I$. For $\mu>0$ there is no eigenvalue $+1$ anywhere. No sector has eigenvalue $-1$ throughout (3). This includes both signs of every energy and every spin component.

### The zone edge

Let $\psi$ be any unit vector. Its angle to $W_j\psi$ in the real inner product $`\mathrm{Re}\,\langle\cdot,\cdot\rangle`$ is $\arccos d_j\le2\phi$, since $d_j\ge1-2v^2=\cos(2\phi)$. The mass gate changes the angle by $\mu$. The triangle inequality on the unit sphere applied to the successive state vectors gives the claimed eigenphase bound by taking $\psi$ to be an eigenvector of $U$. In particular,

$$
\sigma_{\min}(U+I)\ge2\cos((6\phi+\mu)/2)>0.
\tag{4}
$$

The margin is sharp. At $(\pi,\pi,\pi)$ every spatial factor equals $e^{-2i\phi\beta}$, so equality holds. The first boundary $6\phi+\mu=\pi$ gives $U=-I$. The theorem does not classify every disconnected parameter region beyond it.

### The zero-frequency edge

Let $\psi$ be a unit spinor at the input of $W_x$. Multiplying by unitaries on the two sides preserves the singular values of $U-I$, so study

$$
D=W_yW_x-W_z^\dagger e^{i\mu\beta}.
$$

A useful test is $`-\mathrm{Im}\,\langle\psi,\beta D\psi\rangle`$, which is bounded above by $`\|D\psi\|`$. Expanding (2) gives

```math
\|D\psi\|\ge b_xd_y+b_yd_x-|a_xa_y|
           +d_z\sin\mu+b_z\cos\mu.
\tag{5}
```

For detail, $\beta\alpha_j$ is anti-Hermitian, so the terms $-i\beta\alpha_j$ have real expectation. The mixed second products containing one spatial generator and one $\beta$ also become Hermitian after left multiplication by $\beta$. The only uncontrolled imaginary term in the first product is proportional to $\beta\alpha_y\alpha_x$, of norm one. The second product contributes the last two displayed terms with positive signs after subtraction.

Because $v^2<1/4$, we have $2d_j\ge 2-u_j$. Thus

$$
a_j^2=v^2u_j(2-u_j)\le(2v/w)b_j d_j .
$$

Take the square root of the product for $x,y$ and use the arithmetic-geometric mean inequality to obtain $|a_xa_y|\le(v/w)(b_xd_y+b_yd_x)$. The remaining term in (5) interpolates between two sines. With $\gamma=v(w-v)(1-2v^2)>0$ we get the global certificate

$$
\boxed{\displaystyle
\sigma_{\min}(U-I)\ \ge\
\gamma(u_x+u_y)+(1-u_z/2)\sin\mu+(u_z/2)\sin(\mu+2\phi).}
\tag{6}
$$

Both sine terms are strictly positive for $\mu>0$ in (3), and at $\mu=0$ the last term is $vwu_z$. Therefore

$$
\sigma_{\min}(U(k,0)-I)\ \ge\ \gamma\sum_j u_j
\ \ge\ (2\gamma/\pi^2)|k|^2.
\tag{7}
$$

The final inequality follows from the chord bound on $\sin(|k_j|/2)$. Singular values here measure distance to a pole on the unit circle. For a phase $\omega$, the corresponding distance to $+1$ is $2|\sin(\omega/2)|$. All bounds are uniform over continuous momenta. Their force is stronger than the absence of a crossing on a finite grid.

## 3. One Dirac sector and an open mass neighbourhood

Put $H=v\sum_j k_j\alpha_j+\mu\beta$ and $E=\sqrt{\mu^2+v^2|k|^2}$, so $H^2=E^2 I$. There is an explicit error estimate,

```math
\|U-I+iH\|\le (2+1/(2v))E^2 .
\tag{8}
```

In fact $W_j'(0)=-iv\alpha_j$ and $`\|W_j''(k_j)\|=v`$ by (2). Hence the first-order remainder on each leg is at most $v k_j^2/2$, and the mass remainder is at most $\mu^2/2$. Subtracting the individual first differences from a product of unitaries minus identity costs at most the sum of pairwise products of the individual distances to identity. To see this, telescope using unitary prefixes, then subtract the same sum with each prefix replaced by identity and bound each prefix distance by telescoping again. The four individual distances are bounded by $v|k_x|,v|k_y|,v|k_z|,|\mu|$. The sum of pair products is at most $3E^2/2$, proving (8).

For $E\le v/(1+4v)$ every singular value of $U-I$ lies between $E/2$ and $3E/2$, by the triangle inequality on every unit vector. The leading Hermitian generator is the four-component Dirac matrix. The antiunitary formed by complex conjugation followed by $\tau_z\otimes i\sigma_y$ commutes with (2) and the mass gate, so phases come in opposite pairs. All four absolute phases are $E+O_v(E^2)$. The massless crossing therefore has two positive and two negative linear branches of the same isotropic speed $v$.

At fixed $v$, a sequence with $\mu\to0$ and phases of order $a\to0$, where $|\mu|=O(a)$, must approach $k=0$ by (7) and $`\|U(k,\mu)-U(k,0)\|\le|\mu|`$. Then (8) forces $|k|=O(a)$. There are no other low-energy momentum sequences in that scaling. A parameter sent to zero along with $a$ could destroy the uniform bound, so $v$ is held fixed.

**Both signs of a small mass.** Set $\kappa=1/[2(1+4v)]$ and

```math
\mu_*=\min(v\kappa,\gamma\kappa^2/\pi^2,\pi-6\phi)>0.
```

For $`|\mu|<\mu_*`$ and $|k|<\kappa$, the linear estimate applies. Outside this ball (7) minus $|\mu|$ gives a gap at least $\gamma\kappa^2/\pi^2$. The zone-edge argument uses $|\mu|$ unchanged. Thus the isolated cone has an open signed-mass neighbourhood with no extra poles. This extension avoids inferring stability from the single massless point.

**Continuum error.** For fixed $K,m$, substitute $k=aK,\mu=am$. Let $H_0=v\sum K_j\alpha_j+m\beta$. Equations (8) and the second-order remainder bound for $e^{-iaH_0}$ imply

```math
\|U(aK,am)^n-e^{-inaH_0}\|
\le n a^2(5/2+1/(2v))(m^2+v^2|K|^2).
```

This tends to zero for fixed elapsed time $na$ and bounded physical momenta and masses. The long-wave speed in lattice units has changed from one to $v<1/2$. Physical units may be calibrated by the measured spacing and tick period. Treating several ticks as an unseen single step can fold the spectrum and would require a new pole check. The $v$ dependence is a cost of this construction.

## 4. A clock and measurements that distinguish the alternatives

At rest $U=e^{-i\mu\beta}$ exactly, so an interference measurement of the two rest eigenphases gives relative phase $2\mu$ modulo a full turn. A calibrated rest branch and variation near zero can fix the phase convention. On one axis with momentum $t$, multiplication gives

$$
\cos\omega=\cos\mu-v\sin(\phi+\mu)(1-\cos t).
\tag{9}
$$

A massless axial scan fixes $v$ through the slope at the origin, or by $(1-\cos\omega)/(1-\cos t)=v^2$. This calibration leaves finite momentum and nonzero mass predictions to test. For example the response $d_\mu=\partial_\mu\omega$ of a pair of slightly different mass settings at fixed momentum and the group velocity obey

```math
\begin{aligned}
d_\mu&=(d_x\sin\mu+b_x\cos\mu)/\sin\omega,\\
1-d_\mu^2-(\partial_t\omega/v)^2
&=\frac{[v^2-\sin^2(\phi+\mu)]\sin^2 t}{\sin^2\omega}.
\end{aligned}
\tag{10}
```

Here $x$ labels the active axis and $\sin\omega\ne0$. The identity follows by squaring (9), using $1-d_x^2-b_x^2=v^2\sin^2 t$. It tends to the continuum clock relation in the joint small-angle limit. At finite settings even its sign can differ from the original walk. A spectator with identical dynamics shares this calibration. A conservation rule alone would also allow two sectors with different $\phi$ and different limiting speeds.

An independent mean-phase test uses $`C=\mathrm{Re}\,\mathrm{Tr}\,U/4`$ and $`J=\mathrm{Re}\,\mathrm{Tr}[(\tau_z\otimes I)U]/4`$. The trace kills every term containing only one or two distinct spatial generators. The three-generator term contributes to the signed trace. Thus

```math
C=\mathrm{Re}\left[e^{-i\mu}\prod_j(d_j-i b_j)\right],
\qquad J=\cos\mu\,v^3\prod_j\sin k_j .
```

Use a coherent reference path as in [the original test](Wave.md). At $k=(\pi/2,\pi/2,\pi/2)$ these traces predict $w^3\cos(3\phi+\mu)$ and $v^3\cos\mu$ respectively. The original predicts zero and $\cos\mu$. At fixed lattice units the difference is detectable without resolving a tiny mass.

## 5. Checks and remaining restrictions

Run [repair.py](../../collection/The-Ninth-Tick/repair.py) with Python and NumPy. The code multiplies independent real-space bond rotations on a seven-site ring for each axis and checks the resulting Fourier action against (2). It separately constructs the four-component matrices from the bond generator. It tests the pole and continuum bounds at 2,400 seeded points in the parameter interval and 500 signed-mass cases, checks exact high-symmetry modes, and verifies the first zone-edge closing at 19 values of $\phi$. [Repair.lean](../../collection/The-Ninth-Tick/Repair.lean) verifies selected polynomial and scalar steps. The matrix and spectral arguments are written proofs.

| Mode for $v=1/3$ | Positive phases at $\mu=0$ | Positive phases at $\mu=0.12$ |
|---|---:|---:|
| Origin | 0, 0 | 0.120000, 0.120000 |
| $(\pi,0,0)$ | 0.679674, 0.679674 | 0.799674, 0.799674 |
| $(\pi/2,\pi/2,\pi/2)$ | 1.035753, 1.193899 | 1.127208, 1.295851 |
| $(\pi,\pi,\pi)$ | 2.039021, 2.039021 | 2.159021, 2.159021 |

At $v=1/3,t=0.37,\mu=0.12$ the axial phase is 0.185753, the mass response is 0.757645 and the residual in (10) is $-0.329125$. For $K=(0.34,-0.51,0.72)$, $m=0.41$, $a=1/n$ the operator error fell from 0.028199 at eight ticks to 0.001778 at 128. These are synthetic predictions for a prescribed walk.

The proof concerns one-particle eigenvalues near phases zero and $\pi$. It permits high-energy degeneracies elsewhere. It does not establish a many-particle vacuum, suppression of low-frequency differences between populated high-energy states, stability under interactions, chiral gauge matter, continuous boosts or a universal clock for all materials. A separate completion register or a second physical copy enlarges the spectrum and requires its own test. Restoring exact microscopic chirality would also change the premises, since $\beta$ deliberately mixes the two chiral sectors even at zero mass away from the origin.
