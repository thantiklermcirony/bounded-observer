[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R138/Model/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A clock that passes the slow-motion test and fails the next one

**Daniel John Murray · Bounded Observer R138 · Local Hamiltonian model**

[Reproduce](../../../../papers/signal-2026-12-25/Inside-R138/Model/check.py) · [Saved numbers](../../../../papers/signal-2026-12-25/Inside-R138/Model/check.txt)

One time-independent Hamiltonian moves two kinds of bound pair, drives their relative phase and converts incoming particles into a different outgoing pair. A local measurement can see the phase. The same microscopic coupling enters all three calculations.

We can tune the model to match the relativistic clock rate **through the term in speed squared**. Even the two rest energies can be made to equal inertia times the same speed scale squared. The next coefficient fails by a factor exceeding 36,000. Rational bounds certify the mismatch. In a finite packet calculation the two predictions separate by **2.26 radians**, while the packet correction at the sampled times stays below 0.003 radians.

The point of this counterexample is to locate what a successful low-speed comparison leaves open. All data here are synthetic.

## 1. One local interaction

Use an infinite chain with lattice spacing, atomic hopping and $\hbar$ set to one. Four distinguishable atomic labels are $A,B,C,D$. A site can also carry either molecular level $m_1,m_2$. Write $s_x$ for the annihilation operator of label $s$ at site $x$ and $n_{sx}=s_x^\dagger s_x$. Put $\nu_1=8,\nu_2=5$, $g_1=g,g_2=1$. Use

```math
\begin{aligned}
H={}&\sum_{x,s=A,B,C,D}
\left[\Delta n_{sx}-(s_{x+1}^\dagger s_x+s_x^\dagger s_{x+1})\right]\\
&+\sum_{x,i=1,2}(2\Delta-\nu_i)n_{m_i x}\\
&+\sum_{x,i=1,2}\frac{g_i}{\sqrt 2}
\left[m_{ix}^\dagger(A_x B_x+C_x D_x)+\mathrm{h.c.}\right].
\end{aligned}
```

Here the last term includes its Hermitian conjugate. Work in the invariant space containing one $AB$ pair, one $CD$ pair or one molecule, including coherent superpositions of these alternatives. The formulas can equally use a two-state occupancy register per label. Each molecule counts as two atoms. The common shift $2\Delta$ multiplies the identity throughout this space. The bounded Hamiltonian restricted to this sector generates the evolution $e^{-iHt}$ and conserves its own energy. No external clock switches a gate.

The molecule has no direct hopping. It moves by dissociating and recombining. The moving bound levels and scattering states below arise in this **same sector**. Related lattice models of resonant pairs were studied by [Nygaard, Piil and Mølmer](https://arxiv.org/abs/0802.3808). We specify two open channels and two molecular levels here.

## 2. Derive the moving levels

For atoms at $x,y$ write $r=x-y$ and use the translation phase $e^{iK(x+y)/2}$. For a molecule at $x$ the phase is $e^{iKx}$. Adding the four atomic hops gives relative-coordinate hopping $T=2\cos(K/2)$. The symmetric pair $(AB+CD)/\sqrt2$ couples to both molecules at $r=0$. The antisymmetric pair propagates freely.

Seek a bound level $E=2\Delta-u$ below the free-pair band, with $u>2T$ and $|K|<\pi$. In the symmetric channel take

$$
R=\sqrt{u^2-4T^2},\quad
\rho=\frac{2T}{u+R},\quad f(r)=F\rho^{|r|},\quad
d_i=-\frac{g_i F}{u-\nu_i}.
$$

The free recurrence holds for $r\ne0$. At the contact the equation reduces to

$$
R=\sum_i\frac{g_i^2}{u-\nu_i},\qquad
Q=\sum_i\frac{g_i^2}{(u-\nu_i)^2},\qquad
F^{-2}=u/R+Q .
$$

The last identity normalizes the relative state including both molecular components. For $1\le g\le3$ there is exactly one root above 8 and one between 5 and 8. On each interval the left side increases and the right side decreases between opposite endpoint signs of the difference. Both levels lie below the continuum. Label the larger $u$ by $L$ for lower energy and the smaller by $H$.

**A spatial check.** The mean centre coordinate advances by half a site on an atomic hop. Its commutator with $H$ gives the signed drift in a bound mode,

$$
v=2\sin(K/2)\sum_r f(r)f(r+1)
=\frac{4\sin K}{u+RQ}
=\frac{dE}{dK}.
$$

For the middle step use $\sum_r f(r)f(r+1)=2T F^2/R$. The last equality follows by differentiating the contact equation. Thus motion measured by hopping agrees with propagation of phase packets. Both levels have an energy minimum at $K=0$. The calculation measures the centre of the two constituents. Equating this to a universally conserved energy current would require an additional argument.

## 3. Read the clock locally

Take equal coherent amplitudes in the two bound bands. Choose positive central wavenumbers $K_L,K_H$ near rest so the two measured velocities agree at $v$. Detect $A$ and $B$ together at one site. Both levels have nonzero coincidence amplitude $F_j/\sqrt2$, so this local probability contains an interference term with phase

$$
(E_H-E_L)t-(K_H-K_L)x.
$$

At $x=vt$ the angular rate is

$$
\Gamma(v)=E_H(K_H)-vK_H-E_L(K_L)+vK_L.
$$

One may sample at integer sites or account for the displacement $x-vt$ in the phase. The relative phase survives because both amplitudes lead to the same detected event. Preparation with a known initial phase and a calibrated record of sampling positions and lab times are still required. An energy eigenstate alone supplies no such beat.

In a second calculation replace the ideal modes by normalizable packets with amplitudes proportional to $\cos^2(\pi p/(2w))$ for $`|p|<w=0.02`$, where $p$ is displacement from each central wavenumber. At $v=0.02$ the two supports are disjoint. The mean drifts differ from target by less than $10^{-6}$. At 151 times through $t=10000$, using the nearest integer site and subtracting the predicted carrier phases, the largest residual phase is 0.002957 rad and the minimum visibility exceeds 0.90. Doubling the quadrature from 128 to 256 nodes changes the reported diagnostics by less than $10^{-8}$. These are numerical checks. A sparse set of samples alone would not determine the unwrapped frequency.

## 4. Match two orders and withhold the next

An isolated atom has dispersion $\Delta-2\cos k$ and maximum group speed $c=2$. Use this independently available speed as a comparator. The lattice does not imply a relativistic causal cone. At rest put

$$
M=\frac{u+RQ}{4},\qquad
S=\sum_i\frac{g_i^2}{(u-\nu_i)^3},\qquad
B=\frac{Q^2+2RS-1}{8M}.
$$

Here $M=1/E''(0)$ is the inertia of a band. The coefficient of $K^2$ in $(u+RQ)/4$ is $B$. To see this, the corresponding coefficients of $u,R,Q$ are $-1/(2M), Q/(2M), S/M$ by the contact equation. Expand the measured velocity and invert near zero to obtain

$$
E(K(v))-vK(v)=E(0)-\frac{M}{2}v^2+
\beta v^4+O(v^6),\qquad
\beta=-\frac{M^3+6M^2 B}{24}.
$$

Equivalently the derivative of the left side with respect to $v$ is $-K(v)$. Put $G=E_H(0)-E_L(0)=u_L-u_H$. Agreement of $\Gamma(v)$ with $G\sqrt{1-v^2/4}$ through second order requires $M_H-M_L=G/4$.

The script brackets a solution in $`2.27536<g<2.27538`$. Each rest root is enclosed by rational bisection, checking the sign of the right side before squaring. The lower-energy root increases with $g$ and the higher-energy root decreases, by implicit differentiation. Endpoint enclosures therefore cover the interval. The inertia mismatch changes sign, so continuity gives existence. No uniqueness assumption is needed.

At one numerical solution $g=2.2753682646$, the inertias are about 23.00408 and 23.87935, with $G=3.50110222$. Taking $2\Delta=u_L+4M_L$ then gives $E_j(0)=4M_j$ for both levels. This last adjustment uses a freely chosen charge offset that cancels from the entire experiment.

| Coefficient of $v^4$ in the angular rate | Certified interval |
|---|---:|
| Local Hamiltonian, $\beta_H-\beta_L$ | $(-1040,-1034)$ |
| Relativistic comparator, $-G/128$ | $(-0.028,-0.027)$ |

The enclosures use rational interval operations on the rest roots. The full dispersions give $\Gamma/G=0.9998854442$ at speed 0.02 against 0.9999499987. After 10,000 time units this is a carrier phase difference of −2.2601 radians. With a separate coupling $g=1$ the same reaction graph even gives a faster moving beat at speed 0.005.

## 5. Verify that the same interaction converts particles

In the open band put $z=E-2\Delta=-2T\cos q$. Eliminating the molecular amplitudes gives a potential $U(z)=\sum_i g_i^2/(z+\nu_i)$ at zero separation in the symmetric channel. Matching an incoming wave and its reflection to a transmitted wave at zero gives

$$
r_b=\frac{U(z)}{2iT\sin q-U(z)},\qquad t_b=1+r_b .
$$

The antisymmetric channel transmits unchanged. An incoming $AB$ pair therefore has outgoing $CD$ amplitude $r_b/2$ on **each** side. The total conversion probability is $|r_b|^2/2$. This process changes particle labels without changing the total translation eigenvalue or the Hamiltonian energy. The two stable bound states are below the scattering band. Free scattering does not capture a bound state without another energy carrier.

For the tuned Hamiltonian at $K=K_L(0.02)$, propagate an incoming $AB$ packet centred at separation −76 with width 9 and relative wavenumber $\pi/2$. The code evolves the two open channels and molecular amplitudes directly on 341 relative sites. At $t=40$ the $CD$ probability is **0.02286422**, agreeing with the spectral average to $10^{-8}$. The numerical integrator takes 200 steps of length 0.2 with a degree-22 Taylor polynomial. Norm and mean energy change by less than $10^{-10}$. These time steps approximate one static generator.

## What remains

An actual Hamiltonian, propagating bound bodies, local interference and nonzero reactions can coexist and still leave the full clock law undetermined. The example has a preferred lattice, degenerate open channels and tuned parameters. It does not implement all seven R137 labels, their splitting graph or an autonomous observer reading the clock. A stronger selection principle must constrain how the entire dispersion changes between connected levels. The next measurement after matching the rest gap and inertia difference is the fourth-order response, or a direct finite-speed phase comparison held out of the calibration.

Run **python -B check.py** with the standard library. The proof of the coefficient separation uses exact rational brackets. The packet and scattering replays use floating point. This section has no Lean verification or human observations.
