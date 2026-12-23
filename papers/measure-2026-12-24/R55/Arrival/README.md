# A finite arrival window for every share

**R55 · Return transport in a prescribed geometry**  
[Exact checks](check.py) · [Results](results.txt)

The original trajectories make both deadlines. They have **zero tolerance for an early departure** because both first contacts sit exactly at the end of a live gate or sensing pulse. Moving the encounters slightly later fixes that problem at the same momentum. A second problem is localization. The classical launch specification, read as a narrow quantum momentum band, fails dramatically at the example mass $10^6$. A constructive packet estimate works at $10^{13}$.

Two different statements follow. The first bounds imperfect classical paths, including a metric perturbation. The second bounds free quantum packets and an explicit finite-aperture exchange channel on the unperturbed background. The classical trajectory bound alone cannot certify a quantum channel.

## 1. Schedule and finite ports

Distances are comoving in units $H_0^{-1}$ and masses in units $H_0$, with $c=\hbar=1$. On a cubic three-torus of period $L=1/5$, let $b$ increase from 1 and use

```math
 z=(b^3-1)/3+2\log b,\qquad
 d\zeta=\frac{b\,db}{b^3+2}=\frac{b^2\,dz}{(b^3+2)^2}.
```

The light speed in conformal time $\zeta$ is one. Stop at $z=11/2$, where $\zeta<1/3$ and $b<7/3$. A massive free carrier of fixed comoving momentum per mass $q=5/4$ has speed $\beta=q/\sqrt{b^2+q^2}$ between $0.47$ and $25/32$. Write

```math
 D(x,y)=\int_{z=x}^{z=y}\beta\,d\zeta.
```

Each of two hubs serves the grid $\ell j$, $`j\in\{-8,\ldots,8\}^3`$, $\ell=1/400$. One share stays at the center. Noncentral distances $d$ range from $\ell$ to $`\sqrt 3/50<R=0.03465`$. Outgoing carriers start in flight, with positions at $z=0$ chosen by tracing back from the first contact. A fresh incoming carrier returns each outer receiver share. The sender stays put after delivery. There are $3(4913-1)=14736$ flights and 29472 exchanges. Private channels specify which partners can interact. Unrelated crossings have no effect, even at a crowded hub.

| Leg | Permitted passage interval $(a,b_f)$ in $z$ | First center crossing $c$ | Lower bound $D(a,c)$ | Lower bound $D(c,b_f)$ |
|---|---|---|---|---|
| Hub to station | $(0.30,0.93)$ | $3/8$ | 0.00608 | 0.04079 |
| Station to hub | $(3.04,4.96)$ | $31/10$ | 0.00161 | 0.03628 |

This clears the end of preparation at $1/4$, the beginning of the sender pulse at 1, the end of receiver sensing at 3 and decoding at 5. Each of these four boundaries can move **toward transport by 0.03 in $z$** without overlap. This is a timing margin for exchange only. It does not bound the phase error of a mistimed measurement.

Let a port be a ball of radius $r=\ell/4=0.000625$. Lift the nominal trajectory to the cover as $X_0=X_c+eD(c,z)$, with unit route direction $e$, using signed travel before $c$. The two centers have longitudinal coordinates $0,d$. Assume that for each designated port the relative trajectory differs from its nominal lift by at most
$$
 E=0.00025,\qquad \left|\frac{d}{d\zeta}(\text{relative position error})\right|\le 0.001 .
$$
These are Euclidean norm bounds in the stated coordinates on the whole interval. Include any port drift and recoil in this budget. Put $H=r+E=0.000875$.

* At each nominal center crossing the carrier is inside the port. Contact requires nominal axial distance at most $H$. Since $D(a,c)>H$, $D(c,b_f)>R+H$ and $2H<\ell$, both passages fit strictly inside the designated interval and occur in order.
* Each passage is connected. The actual axial coordinate increases at speed above $0.47-0.001$. On the spherical boundary the axial distance is at least $\sqrt{r^2-E^2}$, while the transverse position and velocity have norms at most $E$ and $0.001$. Since $(0.47-0.001)\sqrt{r^2-E^2}>0.001 E$, the derivative of squared radius has the sign of the axial coordinate. An entrance can occur only before crossing the center plane and an exit only after. A port still needs a single exchange per passage.
* For torus images, each component of the route displacement has magnitude at most $0.02$. Before $c$ use $`D(0,c)+0.02+H<L`$. After $c$ use $`\max(D(c,11/2),0.02)+H<L`$ because the directed displacements subtract. Thus no component can approach a nonzero period within the port radius after errors. The component bound matters. Using the corner norm instead of $0.02$ would lose the return certificate.

The original first contacts at $1/4,3$ reach the corners by $3/4,19/4$ but an early exchange can touch active dynamics. Waiting too long also fails. $D(3.125,4.875)<0.034397$ misses the corner **center**. Simply increasing speed can produce an extra collision. At $q=3/2$ the inbound axial route of length 0.02 traced back from $c=3.1$ covers over 0.18195 before its first intended exchange. On the lift it crosses a periodic image of the hub before reaching the site. An always-active port would see the wrong passage. Time-selective ports could reject that visit.

### Time inside a port

For a stronger relative error $E_f=0.00005$, reserve a conformal half-duration $0.00070$ on each side of the nominal center crossing. Each endpoint may slip independently by $10^{-5}$ in $\zeta$ (a $z$ error of at most $0.00009$ suffices). Throughout, the carrier is within

```math
 E_f+(25/32)(0.00070+0.00001)<r.
```

With a stationary center a signal at coordinate speed 0.95 from any allowed entry position can reach the center and a reply can reach any assigned exit position. Each half has more than $0.000032$ left after subtracting $r/0.95$. This establishes causal room for a private handoff with known routes. It grants neither tracking of an unknown position nor a physical SWAP with that duration.

## 2. A metric tolerance for trajectories

In the fixed conformal chart take the metric

```math
 ds^2=b^2[-(1+\nu)^2d\zeta^2+
 (dX-u\,d\zeta)^T(I+G)^{-1}(dX-u\,d\zeta)].
```

For symmetric $G$, bound $`|\nu|,|u|,\|G\|`$ and each of their first spatial directional derivatives in unit directions by $\eta=0.000015$ using Euclidean and operator norms. Smooth coefficients suffice. Speeds up to 0.95 remain causal since $(0.95+\eta)^2<(1-\eta)^3$. This condition controls gradients as well as amplitudes. It is chart dependent and is an input to the estimate.

Writing $p$ for canonical momentum per unit mass, the future mass shell gives Hamiltonian per unit mass
$$
 {\cal H}=u\cdot p+(1+\nu)U,\qquad U=\sqrt{b^2+p^T(I+G)p}.
$$
Allow initial momentum error $e_p=0.00003$ and combined initial position and fixed port placement error $e_x=0.00001$. While $|p|\le1.26$, $1\le U<2.7$, so Hamilton's equation gives
$$
 |p'|\le\eta(1.26+2.7+(1+\eta)1.26^2/2)<5\eta .
$$
Since $q+e_p+5\eta/3<1.26$, continuity closes this bound. For $U_0=\sqrt{b^2+|p|^2}$, $U/U_0\ge\sqrt{1-\eta}>0.99$ and $|U/U_0-1|\le\eta/1.99$. Thus $|X'-p/U_0|\le[1+(2+\eta+1/1.99)/0.99]\eta<4\eta$. The map $p\mapsto p/U_0$ is 1-Lipschitz. Integration yields
$$
 |\delta X'|\le e_p+(4+5/3)\eta<0.001,\qquad
 |\delta X|\le e_x+(e_p+4\eta)/3+5\eta/18<0.000045 .
$$
The stronger port margin follows for fixed coordinate centers. The same proof works for an initially resting pilot with $q=0$. For two drifting slots add their individual errors and reduce the initial and metric budgets accordingly. Any additional impulses on trajectory slots need separate bounds. Exchanging only internal labels leaves the free slot momenta unchanged.

## 3. An exact finite packet calculation

Here use single-particle $L^2$ wavefunctions on the unperturbed torus with normalized spatial mean, and the prescribed positive-frequency Hamiltonian
$$
 E_b(P)=\sqrt{M^2 b^2+|P|^2},\qquad P=\kappa m,\qquad \kappa=2\pi/L,\quad m\in\mathbb Z^3.
$$
A mode accumulates phase $-\int E_b(P)d\zeta$. This is an assumed one-body dynamics in a preferred chart. It does not establish a relativistic local quantum field theory of carriers.

**Obstruction at the original mass.** If $M=10^6$ and every occupied mode has $|P/M-qe|\le3\times10^{-5}$, each Cartesian component lies in an interval of length 60. Since $\kappa=10\pi>30$, at most eight modes occur. Cauchy–Schwarz for the Fourier sum bounds the probability of any one port by
$$
 8\frac{4\pi r^3}{3L^3}<1.1\times10^{-6}.
$$
If the out-of-band norm is $\delta$, add $\delta$ to the square root of this bound before squaring. The obstruction is to simultaneous narrow momentum support and localization. A wider momentum distribution could still work.

**Construction.** Set $`P_*=Mqe`$ for a mover or zero for a rest slot. Round $`P_*/\kappa`$ componentwise to an integer vector $m_0$. At the launch center $X_i$ use the normalized packet proportional to
$$
 e^{i\kappa m_0\cdot(X-X_i)}
 \prod_{j=1}^3\left[\frac1{2n+1}\sum_{l=-n}^n
 e^{i\kappa l(X_j-X_{i,j})}\right]^p .
$$
Here $p$ is a positive integer exponent. Write $h=np$, and $c_l$ for the $p$-fold convolution of the uniform weights on $[-n,n]\cap\mathbb Z$. These coefficients sum to 1, vanish outside $[-h,h]$ and have $\ell^2$ norm at least $(2h+1)^{-1/2}$. The three-dimensional normalization divides by $`\|c\|_2^3`$. Every momentum satisfies

```math
 |P-P_*|/M\le 32(7/4)(h+1)/M
```

using $\kappa<32$ and $\sqrt3<7/4$.

At any chosen time define $`X_*=X_i+\int\nabla E_b(P_*)\,d\zeta`$. This is exactly the nominal moving or stationary center. Put $a=1/40000$. We bound the **norm**, rather than just the mean position, outside the cube of torus coordinate distances $\le a$ from $`X_*`$. The cube fits inside radius $0.00005$.

### Proof of the packet tail

In one coordinate fix the other two mode indices in their support. Use the centered integer mode $l$ in the selected coordinate, with $P=\kappa(m_0+\mathbf l)$. In coordinates relative to $`X_*`$ the phase multiplier, up to a constant of modulus one, is

```math
 m(l)=\exp\left[-i\int\big\{
 E_b(P)-E_b(P_*)-\nabla E_b(P_*)\cdot(P-P_*)\big\}\,d\zeta\right].
```

For complex continuation use the bilinear square $P\cdot P$. Take a Cauchy disk of radius $R_c$ around any real index of magnitude at most $h+p$. Define

```math
 u_c=32 R_c/M,\qquad
 \rho=32[(7/4)(h+p+1)+R_c]/M,\qquad
 B=(32 R_c/3)\,1.01\rho .
```

Write $P=C+i y e_j$ on that disk with real $C$, $|y|\le32 R_c$, $`|C-P_*|\le M\rho`$. The real part of the radicand is positive for $u_c<1$. On the principal branch,

```math
 \sqrt{1-u_c^2}\,E_b(C)\le \Re E_b(P)\le E_b(C),\qquad
 \Im E_b(P)=y C_j/\Re E_b(P).
```

The lower bound uses the real part of the radicand. For the upper bound, its modulus is at most $E_b(C)^2+y^2$ since $C_j^2\le E_b(C)^2$. The real gradient of $E_b$ is $1/M$-Lipschitz for $b\ge1$. Hence the absolute imaginary part of the integrand is at most
$$
 |y|[\rho+u_c^2/(1-u_c^2)]\le1.01|y|\rho
$$
for both parameter sets below. Because $\zeta<1/3$, $|m|\le e^B$ on the disk. Cauchy's estimate bounds the $`j`$th real derivative by $j!e^B/R_c^j$. The same bound holds for a unit-step $`j`$th finite difference by integrating that derivative over a unit $j$-cube, whenever all real evaluation points lie in $[-h-p,h+p]$.

Let $\Delta$ be the forward difference. For $0\le j\le p$, $`\|\Delta^j c\|_1\le[2/(2n+1)]^j`$ by differentiating $j$ distinct convolution factors. The finite-difference product rule and $j!\le p^j$ give

```math
 \|\Delta^p(cm)\|_1\le e^B\left[\frac{2}{2n+1}+\frac p{R_c}\right]^p.
```

The shifted factors in each product use only a length-$`p`$ index interval touching $[-h,h]$, which justifies the disk centers above. Summation by parts now divides this bound by $|1-e^{i\kappa x}|^p$ for relative coordinate $x$. For $a\le |x|\le L/2$, that base is at least $6a/L$ by monotonicity and the chord of sine up to $\pi/6$.

Integrate the squared pointwise estimate over the selected coordinate outside the strip. Parseval on the two unrestricted coordinates cancels their two normalization factors. Sum the probabilities of three strips. The resulting outside norm is at most

```math
 \boxed{\epsilon=\sqrt{3(2h+1)}\,e^B
 \left[\frac{2/(2n+1)+p/R_c}{6a/L}\right]^p.}
```

This holds uniformly at every fixed time through $z=11/2$, including all contact times. It does not assign a classical trajectory or a probability that continuous monitoring would never see an excursion.

| Mass $M$ | $n$ | $p$ | $R_c$ | Maximum $`\lVert P-P_*\rVert/M`$ | Outside norm below |
|---|---|---|---|---|---|
| $10^{13}$ | 10000 | 64 | 400000 | $3.6\times10^{-6}$ | $8\times10^{-17}$ |
| $10^{14}$ | 12000 | 32 | 400000 | $2.16\times10^{-7}$ | $3\times10^{-16}$ |

The check uses $3^{\lceil B\rceil}$ as an upper bound for $e^B$. The second row trades the extra mass for a narrower band. Neither mass is a necessity result. For integer refinement factor $f$, replacing $a,n,R_c,M$ by $a/f,fn,fR_c,f^2M$ keeps $B$ bounded and reduces the bandwidth by order $1/f$. The bracket stays bounded strictly below one here, but the prefactor grows as $\sqrt f$. To keep a fixed tail bound as $f$ grows, take $p=O(1+\log f)$ sufficiently large, $n\propto f$, $R_c\propto fp$ and $M\propto f^2 p^2$. Then $B$ is bounded and the bracket can be kept below a fixed number less than one.

### Conditional exchange channel

At each nominal crossing, let the designated resting and moving packets interact with a smooth spatial mask $\chi$ about the port. Choose $\chi=1$ on radius $0.00005$ and $\chi=0$ outside radius $r$, with values in $[0,1]$. One finite-region effective gate on slot labels is
$$
 U=\exp[-i\pi\chi(X_{\rm rest})\chi(X_{\rm move})(I-\mathrm{SWAP})/2].
$$
On the two inner balls this is exactly SWAP. It acts as identity if either particle is outside the port. On the ideal trajectory both packets evolve freely and only labels exchange. The norm error per gate on that trajectory is at most $4\epsilon$ by the triangle inequality on the two outside components and the norm bound 2 for a difference of unitaries. The estimate holds with arbitrary label references. Telescoping the actual and ideal products evaluates each new error on the ideal packets. At $10^{13}$ it costs less than $10^{-11}$ in vector norm for all 29472 contacts, hence also in any final decision probability. No independence of errors is required. Actual states after a localized gate can have arbitrarily high Fourier components. The proof requires unitary continuation there, not confinement of the actual state to the initial band.

**Finite-duration variation.** Replace each instantaneous unitary by the extra Hamiltonian $`\pi w\,\chi(X_{\rm rest})\chi(X_{\rm move})(I-\mathrm{SWAP})/2`$, with $w\ge0$ of integral one in the evolution variable. Center its support on the nominal crossing and restrict its full width to $10^{-5}$ in $z$ or conformal time. Each nominal center moves by at most $5\times10^{-6}$ from its crossing within that support. The packet cube has circumradius below $0.0000434$, so the mask is still identically one on each cube throughout. On the reference trajectory remove the masks and keep the smooth label interaction. This trajectory still factors into free orbitals and label evolution. The norm of the generator difference on it is at most $2\pi w\epsilon$ per exchange by the two outside components. Integrating this bound using Duhamel's formula and summing over all gates gives less than $2\times10^{-11}$ at the first mass. Transfers along any one route are separated by at least $\ell$ in conformal time, since the speed is below one. Overlapping gates on distinct private wires pose no problem for the integral bound. This duration replaces the instantaneous calculation, so the two costs need not be added.

The packet calculation assumes scheduled effective gates, freely translated reference slots, and other ideal operations acting only on labels or auxiliary systems. It does not derive the mask from a causal microscopic interaction, pay for switching, or bound the metric sourced by localized packets. In particular the finite classical signal window and the quantum aperture estimate are separate checks. The short simultaneous mask above is a finite-region operation, not a communication protocol across that region. A change to the free propagation or an added coupling that entangles position with the record needs its own channel comparison.

Run **python -B check.py** to reproduce the arithmetic. The script verifies the $z$ inversion with the odd log series and a geometric remainder. It brackets travel by left and right sums on 4096 pieces with integer square-root rounding. The printed endpoints are rounded for display. All inequalities use rational arithmetic.

