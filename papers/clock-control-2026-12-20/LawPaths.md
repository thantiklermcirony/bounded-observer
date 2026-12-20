# A lawful observer can distinguish two openings

[Original law](../one-law-2026-12-17/formal/InsideKernel/Law.lean) · [Exchange test](MoversAgree.md) · [Conserved routes](Diamond.md) · [Lean checks](LawPaths.lean)

Does positivity for arbitrarily many identical travellers already rule out the wider-path counterexample? **[P] It allows that example, even with a two-dimensional phase memory.** One observer can compare the same two routes at two widths, with all common legs removed. The stored relative phase grows as the fourth power of opening. A quadratic field with constant curvature gives the second power. A separate argument below deals with the different regions sampled by finite paths.

The law constrains the values of loops once the trips are specified. It leaves freedom in the physical assignment of trips to labels. We keep the same law, the same memory, the same two channels, the same local rate on every leg and the same read operation. We count the controls as inputs. The conclusion concerns what the law alone can imply.

## 1. Include every traveller

Take as trips all complex two by two matrices with their usual product, adjoint reversal and $W=\mathrm{Tr}$. This gives one monoid and **one** weight, including the operations below for all settings at once. The identity representation is an [original QuantumWeb](../one-law-2026-12-17/formal/InsideKernel/Reconstruction.lean). Therefore [QuantumWeb.law](../one-law-2026-12-17/formal/InsideKernel/Law.lean) gives the full positivity rule, quantified over all traveller counts, mixtures, trips and finishing permutations. The proof of `all_counts` in [LawPaths.lean](LawPaths.lean) invokes exactly this theorem. It does not truncate the number of travellers or identify a two-level system with a two-traveller test.

Define the two alternatives as the early and late histories in [Diamond, section 2](Diamond.md), in the transported basis of their active two-dimensional subspace. Let

```math
 U(a,b)=\begin{pmatrix}e^{ia}&0\\0&e^{ib}\end{pmatrix},\qquad
 P=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.
```

A contribution $\alpha$ on one leg adds $\alpha$ to its channel. Successive contributions add by matrix multiplication, and reversal changes both signs. A common phase is immaterial. The input mark $P$ is a self-adjoint projection of trace one. Testing the same mark after both routes gives

$$
 p(a,b)=W(P U^\dagger P U)=\frac{1+\cos(a-b)}2.
$$

Here the adjoint and product are those of the original trips. This conditional chance uses the usual preparation and projection rule. See the assumptions of [only_one_chance_rule](../one-law-2026-12-17/formal/InsideKernel/Skeleton.lean) for its operational justification in this programme. The whole weight remains the unnormalized trace, with $W(1)=2$. Using the prepared state's expectation as the whole weight would require a different positivity check.

A known extra shift $-\pi/2$ in the early channel gives binary mean $2p-1=\sin(a-b)$ for outcomes $+1,-1$. These are coherent comparisons. Retain a distinguishable flag for which route was taken and trace it out, and the off-diagonal entries vanish. Then either mark has probability $1/2$ regardless of phase.

## 2. Local rates and the two paths

Use the cone $q_0>0$ of [MoversAgree, section 5](MoversAgree.md). The forward wait has increment $u=(1,0)$, and the half carriers have increments $u\pm w=(1,\pm s)$ for $w=(0,s)$. Two further coordinates are spectators. With the carried fractions, the pair sums to $u$ at every conversion. Each step has parameter length $d>0$. Use the same degree-two law of equation (6) there. At an origin $(t,x)$ the rate on a full leg of velocity $y$ is $-t^2 y^4/4+tx y^3$. A wait contributes zero. Integrating from $(t,x)$ to $(t+d,x+dy)$ on a **half** carrier gives

```math
 F(t,x;y)=\frac12\left[
 -\frac{y^4}4(t^2d+td^2+d^3/3)
 +y^3\left(txd+(x+ty)d^2/2+yd^3/3\right)\right].
```

Take the first meeting at $(0,0)$. Each entry in this table specifies one flight origin for each signed velocity $y=\pm s$. All common incoming and outgoing legs cancel.

| Path | First two flights | Next two flights |
|---|---|---|
| A, early | $(0,0)$ | $(2d,-dy)$ |
| B, late | $(d,0)$ | $(d,-dy)$ |

Sum the indicated four phases on each path to get $a,b$. Substitution gives

$$
 \Phi=a-b=-\tfrac32 d^3s^4 .
$$

Translating every origin by the same vector gives the identical result. The difference has no term in $s^2$, even though the full phase is nonzero. The narrow-limit calculation for all base directions is in MoversAgree. This explicit finite sum needs no differentiation of measured data.

The rate can be applied at the occupied links in a finite circuit. For example, use one occupied-or-empty mode per directed edge. At a scheduled meeting mix the local store and the opposite pair, with identity on the other occupation states. The middle gates are swaps. On each edge the diagonal unitary multiplies the occupied state by its leg phase and fixes the vacuum. The two alternatives then acquire the phases in the table without a gate consulting their global labels. The phase is a local control attached to the scheduled edge. This circuit accounts for the conserved token counts. It makes no energy budget claim about a material actuator realizing those controls. At the end the common outgoing occupations factor out and the remaining two alternatives meet at the centre. Their sum projection is a local read there. This larger ideal circuit is also finite-dimensional, so its full matrix trace satisfies the same rule. The two-dimensional calculation is the description restricted to the two transported paths. It does not assign independent spatial subsystems to a single qubit. No covariant stress, working switch, or physical mechanism for that rate is deduced.

## 3. A finite read with no angle unwrapping

Let $g$ multiply the local rate, so the relative angle is $g\Phi$. With $d=s=1$ and $g=2\pi/3$ the return probability is zero. If the coupling is off it is one. A single lawful matrix model contains both.

An opening comparison can use $g=8\pi/3$, $d=1$. Test the wide setting $s=1$ once and the half setting $s=1/2$ with four times the phase. The latter can be one control at four times the strength or four coherent applications of the same transported unitary before the projection. Four independent already measured bits cannot implement that operation.

| Setting | Angle for this rate | Return probability |
|---|---:|---:|
| Wide | $-4\pi$ | 1 |
| Half, phase multiplied by four | $-\pi$ | 0 |

For a quadratic edge law with **constant** curvature over the paths, the fourfold half response and the wide response would have identical angles, hence identical probabilities, even modulo $2\pi$. For varying curvature the two paths sample different averages. A discrepancy in this simple comparison alone does not resolve that ambiguity. We next remove it in the mean.

## 4. Match the two averaging regions

This section uses additional control over the starting point and a calibrated weak response. It applies to the linear phase model, with the branch signal given by the three integrations in MoversAgree (1). Set $d=1$ in the chosen units. For aperture $s$ define a displacement

$$
 Z_s=r_0u+r_+(u+s v)+r_-(u-s v),\qquad v=(0,1),
$$

where the three $r$ values are independent and uniform on $[0,1]$. The symbol $Z_s$ describes the sampling kernel of one experiment. Suppose the phase coefficient is given by any common quadratic leg law $L(x,q)=h_x(q,q)/2$ throughout the region of both experiments. Then for some component $R(x)$, with its sign absorbed, the unscaled relative phase is

```math
 \Phi_s(x)=s^2\,\mathbb E\,R(x+Z_s).
```

No constancy of $R$ is needed. **Launch the wide trial with a random offset drawn from the half-width kernel. Launch the half-width trial with an offset drawn from the wide kernel.** For independent draws and a common base point $x$, the expected unscaled phases obey

```math
 \mathbb E\,\Phi_1(x+Z_{1/2})
 =\mathbb E\,R(x+Z_1+Z_{1/2})
 =\mathbb E\,4\Phi_{1/2}(x+Z_1).
```

Only commutation of translations and exchange of the integrals were used. With finitely supported kernels the same identity holds for arbitrary two sets of weights, as proved in `finite_means`. That exact statement applies to finite sampling on both sides of the comparison. When the paths integrate continuously but the external launch offsets are discrete, use the estimate below. Every translated path must be accessible and the field repeatable in those coordinates. In the competing model the two random offsets do nothing to the phases. Their values stay at $-3/2$ and $-3/8$. Matching the regions therefore leaves a separation of $9/8$ in the unscaled *mean*.

**Bounded control resolution.** Exact draws from a continuum are not essential. Replace each of the three control parameters for the external launch offset by an independent uniform choice of the $m$ midpoints of equal subintervals. Suppose each of the two unscaled quantities, including the factor four, changes by at most $B|\delta|$ for a change of size $|\delta|$ in any one launch parameter over the requested region. Rounding the ideal offsets to the nearest midpoint changes each mean by at most $3B/(2m)$. The total allowance on the mean difference is at most $3B/m$. This needs a separately justified smoothness bound. It cannot be inferred merely from small readings at the chosen points.

## 5. What a binary experiment would test

**[H] Equal averaged response under the matched launches.** Choose either setting with probability $1/2$ and use the sine read in section 1. Use $g=1/3$ for the wide trial and $4g$ for the half trial. Write $`Y\in\{-1,1\}`$ for the observed sign and score $X=-2Y$ for wide, $X=2Y$ for half. The expected score is the difference of the two mean sines, half minus wide, since the setting is fair.

Assume the magnitude of each unscaled quantity in section 4 is at most $3/2$ on the ideal launch support. This controls loss of sensitivity through phase wrapping. The actual angles have magnitude at most $1/2$. For any model with the matched mean above, $|\sin z-z|\le |z|^3/6$ gives

$$
 |\mathbb E X|\le 2(1/2)^3/6=1/24.
$$

For the fourth-power example the angles are $-1/8$ and $-1/2$ in half and wide order. Thus

$$
 \mathbb E X=\sin(1/2)-\sin(1/8)
 \ge 3/8-[(1/2)^3+(1/8)^3]/6 >0.353 .
$$

Allow an additional absolute mean-score error of $0.03$ under either model. It must cover all control and readout errors including launch rounding. For instance the rounding contribution with $B\le1$, $m=64$ is at most $1/64$ after multiplying by $g$, by the unit Lipschitz bound on sine. The rest of the error budget must still be justified.

Predeclare a sample mean of at least $1/5$ as the large-response result. The two extreme expectations remain at least $0.12$ from that threshold on the respective sides. Under independent trials with the stated bounds, each directional error is bounded by the one-sided Hoeffding inequality for a score in $[-2,2]$,

$$
 \exp[-N(0.12)^2/8] < 1.6\cdot10^{-13}\quad\text{at }N=16384.
$$

This gives a sufficient sample count for the stated example. A large result would challenge the joint model of quadratic phase, prepared field, calibrated controls and stated errors. A small result would exclude this particular fourth-power amplitude under the same conditions. Other alternatives can give small results too. No measurements or hardware runs are reported.

## 6. Scope of the proofs

[LawPaths.lean](LawPaths.lean) verifies the original all-traveller law for the matrix monoid, phase composition and reversal, the input mark, cosine and sine reads, finite sums including translated origins, the contrasting exact returns, incompatibility with the constant-field ratio, the weighted finite-translation identity and the elementary decision margins. The integrations, the realization by occupied links, the continuum averaging argument, the trigonometric remainder and the concentration estimate are written arguments.

The counterexample concerns the implication from the One Law to universal opening agreement. It does not refute universal coupling in nature. Deriving that coupling would need a restriction on the physical link operations, or evidence that excludes the competing responses within the intended precision.
