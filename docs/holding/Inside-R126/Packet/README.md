[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R126/Packet/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A clock comparison entirely at positive volume

**Daniel John Murray · Bounded Observer R126 · 25 December 2026 · Research draft**

[Constraint](../Cell.md) · [Apparatus](../Device/README.md) · [Rational bounds](../../../../papers/records-2026-12-25/Inside-R126/Packet/bounds.py) · [Output](../../../../papers/records-2026-12-25/Inside-R126/Packet/bounds.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R126/Packet/Travel-log.txt)

## 1. The statement

Take the specified matrix $G(a)$, including the reading and reporting gates, in the physical Hamiltonian
$$
 H=\frac1{4P}\partial_a^2+P G(a),\qquad P=2^{40}.
$$
Use a Dirichlet wall at $a=0$ and either a half-line or another Dirichlet wall at 128. The bounded Hermitian matrix potential preserves self-adjointness on the Dirichlet Laplacian domain. The sign of the kinetic term follows from the gravitational constraint. It is not a positive nonrelativistic kinetic energy.

Let $v_0=\sqrt2$ and launch a compact state

```math
 \psi_0(a)=e^{-2iPv_0 a} h(a-1)\,\xi,\qquad
 h(x)=C\cos^{20}(\pi x)\;\; (|x|\le1/2)
```

with zero extension, normalized on the line. The internal input $\xi$ has norm one. The Gaussian-like bump is chosen for its exact finite derivative estimates. Project onto the spectral band $|H|\le1024$ and normalize. This is the physical launch for the band-limited calculation. It can have tails. Neither an exactly compact band-limited wave nor a zero-cost preparation is presumed.

**Positive-volume result.** For every $74\le T\le76$, the evolved state lies within **$5\times10^{-9}$ in Hilbert norm** of

```math
 e^{-2iPv_0a}\,h(a-1-v_0T)\,U_{\rm ideal}\xi ,
```

where $U_{\rm ideal}$ is the ideal controlled phase with the known bank-only diagonal, and the chosen preparation, calibration, readout and memory gates in their actual order. The comparison state is entirely beyond $a=100$. For an answer that the ideal apparatus gives with certainty, **wrong or absent** therefore has probability below $2.5\times10^{-17}$. For a general distribution use the norm bound as a total variation bound, without squaring. The statement holds with a spectator system and hence for mixed inputs by purification. The input here is fixed before band projection. If the projection is implemented as an actual filter its rejection probability must also be counted.

## 2. Controlling the launch

For $j\le20$, $`\|h^{(j)}\|\le(20\pi)^j`$. The finite Fourier series of $\cos^{20}(\pi x)$ uses integer frequencies at most 10 on an interval of length one. Extension by zero creates no boundary distributions through order 20 since the function and its derivatives through 19 vanish at the ends. In particular this input belongs to the domain of $H^{10}$, since $G=2I$ in a neighborhood of the support. On removing the carrier, $H$ acts there as $-iv_0\partial_a+\partial_a^2/(4P)$. By the spectral theorem the norm outside $|H|\le Q=1024$ is at most
$$
 b=\left[\frac{v_0(20\pi)+(20\pi)^2/(4P)}Q\right]^{10}.
$$
The normalized projection changes the state by at most $2b<6\times10^{-11}$, at all later times by unitarity. The discarded probability is at most $b^2$. This is a preparation estimate, independent of what happens at the switches.

For the propagation estimate one can do better than the largest Fourier frequency. Integrating powers of the cosine, or using $\int\cos^{m}=(m-1)\int\cos^{m-2}/m$ on these endpoints, gives for $n=20$

```math
 \|h'\|^2=\frac{\pi^2 n^2}{2n-1},\qquad
 \|h''\|^2=\frac{\pi^4 n^3(3n-4)}{(2n-1)(2n-3)} .
```

In particular use 10.1 and 175 as norm bounds.

## 3. A moving solution with a computable error

On each interval diagonalize $G$ in one **fixed** basis there. The basis can change between intervals. Include free stretches. Work in one component, suppressing its label. Put

```math
 v=\sqrt{G},\quad \beta=v_0/v,\quad A=\sqrt\beta,\quad
 D(a)=\int_l^a(\beta-1)\,db,\quad
 S(a)=2P\int_l^a(v-v_0)\,db .
```

Here $l$ is the interval's left endpoint and $G$ in this formula is the eigenvalue. Let $F$ be the incoming vector envelope at that endpoint, beginning with $`h\,\xi`$. The trial solution on this interval is
$$
 u=e^{-2iPv_0a-iS(a)} A(a) F(a-1-v_0T+D(a)).
$$
At the right endpoint $r$ pass the outgoing profile $`e^{-iS(r)}F(\,\cdot+D(r))`$ into the next interval, applying any fixed change of basis. Each component has its own phase and translation. This procedure is isometric on the full vector profile and on each of its derivatives. No common eigenbasis is needed across gates.

The pulse joins are flat through second order. The matching above gives a function in the domain of $H$. Through $T=76$ its support stays away from both possible walls. Indeed all partial sums of absolute shifts are less than 0.001, even ignoring cancellation, by integrating $`|\beta-1|\le z_*/(1-z_*)^2`$ over at most 100 units, where $`z_*=2.52\times10^{-6}`$. At time zero the construction agrees exactly with the compact launch.

Write $W=A F$ with the argument as above. The derivative of the carrier phase is $2Pv$. In $Hu$ its square cancels $PG$. The terms linear in phase derivatives are $-iv W_a-iv'W/2$. The identities $v\beta=v_0$ and $2vA'+v'A=0$ reduce these to $i\partial_T W$. Consequently
$$
 (i\partial_T-H)u=-e^{-2iPv_0a-iS(a)}W_{aa}/(4P),
$$
$$
 W_{aa}=A\left[\frac{A''}A F+
   (2A'\beta/A+\beta')F'+\beta^2 F''\right].
$$
This is an exact residual of a trial state. No term has been dropped from the evolution being compared.

### Why a large apparatus does not inflate the estimate

Let $x_b=b-1-v_0T$. For each derivative order $j$, substitute $`dy=\beta\,da`$ in each component. The squared norm of $AF^{(j)}$ on $[l,r]$ equals

```math
 \int_{-\infty}^{x_r}\|F_{\rm out}^{(j)}(x)\|^2 dx
 -\int_{-\infty}^{x_l}\|F_{\rm in}^{(j)}(x)\|^2 dx.
```

Endpoint phase factors and constant changes of basis preserve these norms. Summing telescopes to $`\|h^{(j)}\|^2`$ for the whole apparatus. One can thus handle noncommuting gates without multiplying an error bound by the number of internal states.

For $G=2(1+z)$,
$$
 A''/A=-z''/[4(1+z)]+5(z')^2/[16(1+z)^2],
 \qquad 2A'\beta/A+\beta'=-\beta z'/(1+z).
$$
The [rational certificate](../../../../papers/records-2026-12-25/Inside-R126/Packet/bounds.py) bounds their magnitudes by $c_0,c_1$ and $\beta^2$ by $c_2$. Integrate the residual in the unitary interaction picture from 0 to $T$. This gives

```math
 \|e^{-iHT}\psi_0-u(T)\|
 \le \frac{T}{4P}(c_0+10.1c_1+175c_2)<3.1\times10^{-9}.
```

Every intermediate state in the projected experiment is therefore within $5\times10^{-9}$ of a state supported on $|a-1-v_0T|\le0.501$. This is used in the [finite-clock bound](../Finite/README.md).

## 4. Removing the remaining delays

In the free final region the envelope is a sequence of constant matrices and componentwise translations. Removing a group of translations of maximal magnitude $d$ costs at most $`d\|h'\|`$, by integrating the translation derivative, summing squared component norms, and using the preserved derivative norm. The two opposite pulses are one group since they use the same basis. A Taylor estimate for $(1+z)^{-1/2}$ yields, with $`g_*=\max|z|`$ on the ordinary gates, $\delta$ the echo amplitude and $J_2=\int s^2$,

```math
 \sum d \le
 \frac{8\pi}{2\sqrt2 P(1-g_*)^2}
 +\frac{3J_2\delta^2}{8(1-\delta)^3}
 <5.8\times10^{-11}.
```

The linear delay cancels in the echo because the two shapes have equal and opposite areas. This leaves an order-one mixed phase even though the residual delay is tiny. The clock can acquire a distinguishable record of the branches in other designs.

The [gate proof](../Device/README.md) bounds phase errors. By telescoping the product of unitary factors and adding the errors we obtain the following conservative budget.

| Source | Upper bound in state norm |
|---|---:|
| Projection and normalization | $6\times10^{-11}$ |
| Transport residual | $3.1\times10^{-9}$ |
| Eight ordinary controls | $2\times10^{-10}$ |
| Mixed echo phase | $3\times10^{-10}$ |
| Net branch delays | $5.858\times10^{-10}$ |

The [exact rational additions](../../../../papers/records-2026-12-25/Inside-R126/Packet/bounds.txt) are tighter. The target has zero component in the wrong or missing subspace whenever the ideal answer is certain. Applying that projector and squaring proves the failure bound.

## 5. Two clocks and one event

Take a fixed permanent report effect $0\le E\le I$ on the internal registers. After $a=100$ the potential is scalar. The exact state $\psi$ satisfies

```math
 \int_0^T j_E(100,t)\,dt=
 \langle{\bf1}_{a>100}E\rangle_T-\langle{\bf1}_{a>100}E\rangle_0,
 \qquad
 j_E=-\frac{\mathrm{Im}(\psi^\dagger E\partial_a\psi)}{2P}.
```

The derivative of the exterior mass is the inward current by direct integration of the Schrödinger equation. The outer Dirichlet boundary gives no flux. On the half-line the same identity follows by a cutoff at infinity, using the square integrability of the state and derivative. Thus the material-clock probability of finding a particular record beyond the scale mark and the integrated net current through that scale mark are two descriptions of the same comparison, after including any initial exterior mass. For the compact launch that initial term vanishes. For the normalized band projection it is at most $(2b)^2$.

On the positive interval the current can temporarily reverse. This identity alone defines neither a positive arrival density nor the first time an actual detector fired. The [separate exterior calculation](../Time/README.md) addresses a positive timestamp convention with different preparation and boundary data. The simple forward square-root equation omits reflected waves. The full constraint controls its accuracy here. It need not be exact.
