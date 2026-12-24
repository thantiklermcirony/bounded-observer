[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R111/Transfer/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A phase travels out and stays at a second station

[R111](../README.md) · [Arithmetic and controls](../../../../papers/observation-2026-12-24/Inside-R111/Transfer/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R111/Transfer/results.txt)

The sender occupies a short region about $x=1.5$. The two receiving elements sit at $1.42$ and $1.58$. Each ends with a stationary quantum register containing the sender's phase. **Both beams gravitate from the initial slice.** The phase travels as a classical internal coordinate of the beams. No unknown quantum state is copied or teleported.

We assume the loaded meter calculation of R111. In the central region the material has computed a real angle $\theta$ by transverse area $A=4.98$, constant afterwards and spatially uniform over the sender. The plus history gives zero. The minus history gives $1.2\le\theta\le4.95$ radians. Only this separation is needed for the nominal run. We treat larger measurement errors separately in section 5. The receiver has no coupling to its own local value of $\theta$. Section 4 tests whether information actually came from the sender.

## 1. Include both beams in the gravitational equations

Use the two transverse symmetries, comoving material labels and units of the meter calculation,

$$
 ds^2=L^2(-dT^2+dx^2)+A(dy^2+dz^2),\qquad
 L=e^B,\qquad \kappa=3/2 .
$$

For direction $s=\pm1$ launch one congruence of rays at $T=1$ with label $a=x-s(T-1)$, covector momentum $`-E_0\,d(T-sx)`$ and coordinate number density $j$ per species. An exact null gradient is affinely geodesic. The number current is $j(1,s,0,0)/(L^2 A)$, conserved since $\sqrt{-g}=L^2 A$. Its lowered index times the momentum covector gives the stress of that stream. Adding them gives zero net momentum and

```math
 T^{\rm beams}_{TT}=T^{\rm beams}_{xx}=2j E_0/A,\qquad
 \rho_{\rm beams}=p_x^{\rm beams}=\frac{\beta}{\kappa L^2 A},
 \quad p_y^{\rm beams}=p_z^{\rm beams}=0,\quad
 \beta=2\kappa jE_0=\frac1{1024}.
```

For example $E_0=1000$ gives $j=1/3072000$. The initial beam energy over a compact label interval $D$ and transverse torus of coordinate area $\mathcal A$ is $2\mathcal A j E_0\int_D L(1,x)^{-1}dx$, finite and positive. Use constant populations over $[-6,6]$ and the full transverse section. The selected signals are a finite subset of labels. Cutting out the unselected **stress** inside this region would change the equations.

Before the pressure switch $A=T$, the stationary material has the same stress pattern with coefficient $\lambda=\kappa n m L_0=1/64$. Together they add $(\lambda+\beta)(T-1)$ to $B$ relative to the bare seed and gradient solution at the same initial normalization. The term contributes $(\lambda+\beta)/T$ to each of the $TT,xx$ Ricci components, as required. At activation let $L_0=L(4)$ in the interior. For $R=A'$, $\ell=L/L_0$, stationary pressure switch $S(A)$ and wave-map derivative sum $E$, the loaded equations include

$$
 R'=\lambda\ell S,\qquad
 B'=\frac{3 A E/4+\lambda(1-S+S\ell)+\beta}{R}-\frac{R}{4A}.
$$

Indeed the transverse equation depends on $\rho-p_x$, zero for these beams. The time constraint contains their positive density. After the switch, the beams add $\beta/(\kappa A)$ to $`L^2(\mathrm{Ric}_{\hat x\hat x}-\mathrm{Ric}_{\hat y\hat y})/\kappa`$. A readout must account for this even though the momentum flux cancels. The phase-transfer degrees of freedom below leave these sources unchanged.

## 2. Two local interactions

Write $Z=x$ for the prepared longitudinal scalar label in the interaction region. Let $\chi(Z)$ have unit integral and support $[1.49,1.51]$. Let $\xi_s(a)$ have unit integral and support $|a-a_s|\le0.005$ with $a_s=1.5-4s$. Take smooth nonnegative functions. For example, rescale the derivative of $h(u)/(h(u)+h(1-u))$ from $[0,1]$ to each interval, with $h(u)=e^{-1/u}$ for $u>0$ and zero otherwise. Use a smooth tag selector $D_s(a)$ equal to 1 on this latter support, zero for $|a-a_s|\ge0.006$ and between 0 and 1 elsewhere. These tags identify the preloaded rays independently of the message.

**At the sender.** Add a classical internal rotor to each ray. Use azimuth $\alpha$ and height $p$ on a unit sphere, canonical near the equator, initially both zero. The local action in a ray parameter $r$ adds

```math
 \int p\left(\frac{d\alpha}{dr}
       -\frac{s}{8}D_s(a)\,\theta\,\chi(Z)\frac{dZ}{dr}\right)dr .
```

A characteristic labelled by $a$ receives this drive only as it passes the sender. The equations give $p=0$ and $8\alpha=\theta$ after the contact for every selected ray. For the left-moving stream the factor $s$ cancels the reversed integration limits. During propagation the rotor is constant. The angle is divided by eight to stay within a single chart, including the control below.

**At each receiver.** Add $N$ degenerate internal spins at rest to the stationary medium, prepared in $|+X\rangle^{\otimes N}$. Write $G=\frac12\sum_i\sigma_z^{(i)}$. The apparatus couples only to the passing species $s$ at its own station. A smooth multiplier $W_s(Z)$ equals one at $x_s=1.5+0.08s$ and vanishes for $|Z-x_s|\ge0.005$. With receiver state $\zeta$, add the following action along the material worldline,

```math
 \int i\zeta^\dagger d\zeta-
 \int \langle G\rangle W_s(Z)\,F(\alpha,p)\,\xi_s(a)\,d(-s a).
```

All incoming quantities are evaluated at the same spacetime event. The label and rotor are smooth fields of a single nonintersecting congruence for each direction. Take $F=8\alpha$ near $`p=0,\,-0.1\le\alpha\le1.1`$ with a bounded smooth extension outside this chart. At fixed $x_s$, $d(-s a)=dT$. The receiver integrates unit weight over the passing labels, each carrying the same angle. Its final state is exactly

$$
 e^{-i\theta G}|+X\rangle^{\otimes N}.
$$

The coupling ends when the last selected label leaves. The internal Hamiltonian then vanishes and the state remains stored while these conditions persist.

**Reciprocal forces and stress.** This is a classical continuum coupled to quantum expectation values. In every receiver $\langle G\rangle=0$ exactly since its generator commutes with $G$. All variations of its contact with respect to the ray phase, label, trajectory and receiving material vanish, including terms involving derivatives of $\langle G\rangle$. Thus the rotor receives no reciprocal impulse. Its own momentum $p$ stays zero, so its coupling likewise exerts no force on $Z$, $\theta$, or the orbit. The sender's canonical auxiliary momenta can remain zero. The first-order internal terms use scalar differentials, with no new explicit metric dependence. Even variation of a density weighting their actions gives zero on these solutions. Hence there is no omitted interaction stress in the stated mean model. Beam momentum and stationary rest energy are counted once, in section 1.

## 3. Delivery and retention margins

For a selected label $a=a_s+\delta$ one has $x=1.5+s(T-5)+\delta$. The station at $1.42$ receives leftward rays initially near $5.5$. The station at $1.58$ receives rightward rays initially near $-2.5$.

| Event | Conformal time $T$ |
|---|---:|
| Selected rays passing sender | 4.985 to 5.015 |
| Including the smooth tag taper | 4.984 to 5.016 |
| Arrival at either receiver centre | 5.075 to 5.085 |
| Entire receiver neighbourhoods | 5.070 to 5.090 |

The loaded bounds $A(4)=4$, $1\le R\le1.08$ through area 5.2 imply $T\le A\le4+1.08(T-4)$ after activation. Thus even the first taper contact follows the freeze at 4.98. Reception ends at the centres by area 5.1718. At any inspection with $5.18\le A\le5.2$ all receiver contacts have finished. The events lie in $|x|+T-4<3$, and their past cones on $T=1$ lie within $|x|<6$. The ray has already passed the station when its stationary register is inspected.

## 4. Does a remote choice actually reach the receiver?

The homogeneous fields already contain information at both locations. Correct sign recovery alone would not prove communication. As a control, replace the angular drive **only at the sender** by $\theta+\pi b$ with a prepared binary setting $b$. The multiplier $\chi$ confines the change to that station. This setting can be a local degenerate control with a fixed classical value. The rotor stays in the indicated chart. The same force cancellation keeps the geometry and meter histories identical for either setting.

Before $T=5.075$ the central receiving spins are independent of $b$. In the selected channel each bit of information travels along the ray carrying it. At completion the two states for fixed $\theta$ are orthogonal, since the single-spin overlap has magnitude $|\cos(\pi/2)|$. The decoding basis for this control requires the reference phase. Removing the sender coupling altogether leaves the receiving spins blank despite the local meter histories. The register copies a classical phase with a supplied reference. The calculation makes no claim of transferring arbitrary unknown quantum states.

## 5. Read the original sign

With the ordinary setting $b=0$, measure each spin in the $X$ basis. Assign plus only if every result is positive. The plus sign gives that result with certainty. For the minus sign the nearest multiple of $2\pi$ is at least 1.2 radians away. The error probability is at most

$$
 \cos^{2N}(0.6)<3\cdot10^{-11}\qquad (N=64).
$$

The product law follows from a sum of single-spin generators with a fixed classical drive. The uniform bound tolerates a shared unknown gain within the specified phase window. It does not require independently distributed gain errors. For $N=65$ and extra phase errors bounded by $2\cdot10^{-5}$ radians per spin, the plus error is bounded by $65(10^{-5})^2$. The minus error is at most $\cos^{130}(0.6-10^{-5})$. Both are below $8\cdot10^{-9}$. This perturbation bound allows only phase offsets, retaining the product state and the existing stress assumptions.

**Larger meter errors.** For the three-window experiment with bounded register perturbations, use $N=128$ and declare minus when at least eight spins return negative. Allow a total deviation of 0.1 radian per spin, including both meter and transfer. The angle chart above includes these deviations even in the control run. In the plus case the negative probability per spin is at most $1/400$, so a union over sets of eight bounds the error by $\binom{128}8/400^8$. In the minus case every actual angle lies between $\pi/3$ and $5\pi/3$, so each negative probability is at least $1/4$. The error is bounded by the probability of at most seven negatives in a binomial distribution with parameters $128,1/4$, by monotonicity in each probability. Both bounds are below $6\cdot10^{-9}$ per station. A meter error of at most 0.07 radian leaves 0.03 radian for the transfer. The same independence conditional on the classical phase is needed. This result covers phase perturbations, with no bound for spin entanglement or random decoherence.

The replay checks timing, loading and decision inequalities with rational arithmetic. Polynomial contacts of the same supports independently check transport normalization and both signs of propagation by exact integration. The proof uses only unit integral, local support and the angle bounds. The model supplies a continuous stream, a classical rotor, matched material labels, ideal degenerate spins and terminal inspection. Finite sampling of the beam, uncontrolled fluctuations, calibration dynamics, a microscopic realization of derivative couplings and reset costs are open.
