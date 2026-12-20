# Can one energy density explain two ball clocks?

A ball clock assigns a weight to energy according to its distance from the centre. **Use the same disturbance twice.** Measure the response with two different ball radii. The proposed weights predict a relation between the two answers even if nobody knows the underlying energy density. In the example below two plausible weights predict opposite signs.

## 1. What is being tested

The local `join-scout` drafts make several distinct moves.

* `THE_JOIN.md` §5 uses the quadratic ball weight to check the loss of links around a defect. The geometry in its random-web example is supplied.
* `ROOM.md` §§4, 6–7 proposes the minimum entropy of a room between separated regions. In `check_room.py` lines 201–242 the response calculation holds the unperturbed optimizer fixed, compares opposite perturbations of free rows and divides by the sharp-cut response. The optimizer derivative lemma in `Room.lean` line 60 assumes both derivatives exist. A differentiable minimum and a known spatial weight are separate requirements.

Here we test a **strictly stronger hypothesis**. On a fixed flat three-dimensional spatial slice, at fixed time, let $C_R(X)$ be the first variation of the proposed reading for a ball of fixed proper radius $R$ centred at $X$. Assume for every tested radius and centre

```math
 C_R(X)=\int g_R(|x-X|)\,A(x)\,d^3x,\qquad
 g_R(s)=\frac{R^2-s^2}{2R}\,\mathbf 1_{s<R}.
 \tag{1}
```

$A$ must be the same local energy response times one common calibration. A factor such as $2\pi$ goes into $A$. The spatial metric, translation symmetry, gap prescription, common stress tensor and linearity are inputs. No additional edge term is included. A weaker, leading small-ball law can survive failure of (1).

There is a concrete precedent for this weight in the vacuum modular Hamiltonian of a ball in a conformal field theory [Casini, Huerta and Myers, Eq. (2.20)](https://arxiv.org/pdf/1102.0440#page=10). Extending that result to a minimum over rooms, a finite gap or massive scattering requires new arguments. [Jacobson, Eqs. (17)–(20)](https://arxiv.org/pdf/1505.04753#page=4) distinguishes the conformal formula from the small-ball approximation.

## 2. Remove the unknown energy response

Write $`J_R=\int g_R\,d^3x=4\pi R^4/15`$, $K_R=g_R/J_R$ and $Y_R=C_R/J_R$. For spatial transfer $r=|\mathbf k|$ use the Fourier convention $e^{-i\mathbf k\cdot x}$. Put $z=rR$ and $y=s/R$. Angular integration gives

```math
 \widehat g_R(r)=J_R F(z),\qquad
 F(z)=\frac{15}{2}\int_0^1 y^2(1-y^2)\frac{\sin(zy)}{zy}\,dy
 =15\,\frac{(3-z^2)\sin z-3z\cos z}{z^5}.
```

Integrating the two powers of $y$ against the sine gives the last form. At zero use $F(z)=1-z^2/14+z^4/504+O(z^6)$. For $R_2>R_1>0$ write $F_i=F(rR_i)$ and $Y_i=Y_{R_i}$. The test is

$$
 \boxed{D=F_2\widehat Y_1-F_1\widehat Y_2=0.} \tag{2}
$$

Both terms contain $F_1 F_2\widehat A$. Apply (2) separately to both phase components. Equivalently use a sinusoidal preparation and extract its signed amplitude.

**Why two radii can suffice.** Suppose a rival uses one rescaled compact radial profile, normalized to unit integral, with transform $G(rR)$. If its response passes (2) on an open band with nonzero source amplitude, write $c=R_2/R_1$. Then $F(cz)G(z)=F(z)G(cz)$ everywhere by analyticity. Compact support gives entire transforms by the exponential series. Near zero $G/F$ is unchanged by replacing $z$ with $z/c$. Iteration gives $G/F=1$ there, hence $G=F$ everywhere. Fourier uniqueness gives the same profile almost everywhere. A finite set of measurements cannot establish that identity. Profiles that vary freely with $R$ lie outside this argument.

**What cancels.** In the timelike quadrupole-to-constant channel of Orders §4 in the companion paper *Signals at the Edge*, at transfer $(2r,0,0,r)$ with both cutoffs one, the raw energy matrix element can shift by $2\rho r^2 x^2q^2/(3\sqrt5)$ without changing total charges. Here $x$ is the initial energy and $q$ the internal momentum. Equation (2) cancels that shift too. The test isolates the spatial weight. Determining the stress tensor still requires an independent calibration and additional measurements.

## 3. Resolution and controls

A single zero of $F_i$ predicts zero signal at that radius. Two simultaneous zeros require both responses to vanish but (2) alone says nothing. If both factors are tiny, the signal can fall below error. At $r=0$ only the common normalization survives. A vanishing source gives no test of shape. Unknown separate gains or time offsets can mimic failure.

Unresolved modes generally spoil (2) if one simply inserts the centre of the bin. A better test for a packet is to scan ball centres and evaluate

```math
 \boxed{K_{R_2}*Y_1-K_{R_1}*Y_2=0.} \tag{3}
```

Convolution in $X$ commutes, so (3) holds for any bounded common disturbance, including after a common translation-invariant blur. At one test centre it needs the first map out to $R_2$ and the second out to $R_1$. For map $i$, let the absolute measurement error be at most $e_i$, the largest distance to a sampling point in its cell be $d_i$ and a verified spatial Lipschitz bound be $L_i$. Weight each sample by the exact integral of the other kernel over its cell. Positivity and unit integrals bound the total error by $\sum_i(e_i+L_i d_i)$. Include extra uncertainties in geometry, weights and calibration separately.

Hold the preparation, observer frame, time, reference state and gap prescription fixed. Check both one-sided slopes before using a derivative. If testing minimum entropy, estimate it independently of (1) and bound optimization errors at each perturbation. For a scattering test use the same two packets and vary their relative phase, with nonzero accessible coherence. Connecting such states to a room observable remains an additional physical requirement.

## 4. A falsification using synthetic signals

Try a second weight $\widetilde g_R=g_R P(u)$ with $u=(s/R)^2$ and

$$
 P(u)=1+5u(1-u)(u^2-14u/15+7/39).
$$

It preserves the central height and inner rim slope. It is positive inside and decreases strictly with distance. Indeed $-[(1-u)P(u)]'$ has degree-four Bernstein coefficients at least $4/39$ on each half of $[0,1]$ as checked by rational arithmetic. The basis functions are nonnegative and sum to one. Under the ball's radial density, $\langle u^k\rangle=15/[(2k+3)(2k+5)]$. Thus $\langle P\rangle=1$ and $\langle uP\rangle=3/7$. Even the first two terms at long wavelengths agree.

Choose $R_1=1$, $R_2=5.8$, $r=1$ and a unit cosine disturbance. We selected the second radius near a zero of $F$ to distinguish the signs. The entries are normalized signed amplitudes. Both rows are tested against the original weight.

| Generating weight | First radius | Second radius | Residual (2) |
|---|---:|---:|---:|
| Quadratic | 0.930526 | −0.002680 | 0 |
| Alternative | 0.930540 | +0.002169 | −0.004512 |

The signs survive any aligned, nonnegative mixture of total weight one in $0.999\le r\le1.001$, measured at the common crest with absolute errors up to $10^{-4}$ per reading. The derivative of either normalized transform is bounded by the mean absolute projected coordinate in the unit ball, respectively $5/16$ and $1363/4368$. The worst shift is at most that bound times $0.001 R_i$. Both signs retain a margin above $0.00025$ after measurement error. Arbitrary phases require the map test.

For a mixture of the two endpoints in proportions $3:1$, substituting $r=1$ into (2) gives a spurious $-0.00019548$ even for the quadratic rule. Equation (3) gives exactly zero there and $-0.00450922$ for the alternative at the origin. These are model calculations. No room measurement was supplied.

Run `python -B radii.py` to verify [the record](radii.json) or append `--record` to regenerate it. [The checker](radii.py) integrates the sinc series through degree 62 with rational moments. The error per transform is at most $6^{64}/65!$ throughout the tested range by Taylor's theorem for sine through degree 64. It also compares the quadratic answer with the trigonometric formula.
