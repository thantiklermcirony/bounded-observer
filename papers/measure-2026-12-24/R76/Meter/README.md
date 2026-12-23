# Can the clock pay for a measurement of its own motion?

**R76 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Two probes](../Pair/README.md) · [R75 geometry](../../R75/Geometry/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Meter.lean) · [Compiler](Lean-log.txt)

A measurement taken at the very end of [R75](../../R75/Test.md) could never identify the strength of the proposed phase response. We now couple a meter to a transition **while it is occurring**. A new physical assumption makes this possible. The probe responds to the interaction energy of the very transition that operates the probe. It sees the entire coupled interaction. Under this assumption a single number controls two different measurements, a spin rotation and the reduction in the magnitude of the clock transition.

At a particular setting, one in five of the completed clocks should show a flipped meter. The chance of completion itself should lie between 97.51% and 98.00%. A reversible tag that just turns the meter can reproduce the flip probability. That tag leaves the original completion probability above 99.9933%. The difference makes a test possible. All numbers here are model predictions.

## 1. What the probe is allowed to see

Keep the 64-site ring, 36 slopes and funded signal packets of [R75](../../R75/Streams/README.md). The two local edge directions at a central turn oppose each other. Write $Z$ for the incoming left direction, $Z^2=I$. Let $`Y_*`$ be the Hermitian generator of one selected exchange including its inverse, and $Y_0$ the same exchange without the new probe. Both include the original movement of momenta and data. An exchange contributes half its price on each side. Its contribution to the central scale is

```math
Q(Y_*)=J^\lambda_Z(Y_*/2),\qquad
J^\lambda_Z(P)=\tfrac12(ZP+PZ)-\tfrac{i\lambda}2(ZP-PZ).
```

The instrument is sensitive only to this local transition block. It ignores the diagonal material scale, earlier turns and other scheduling operations. This is a selective coupling. It is not a measurement of the entire gravitational field. We choose a bounded Hermitian probe operator $M$ on new, initially degenerate registers. The **feedback postulate** is

```math
\boxed{Y_* = Y_0 + M Q(Y_*)+Q(Y_*) M.} \tag{1}
```

Three decisions enter here. A linear sensitivity is specified for the exchange contribution, the sensitivity is the same for idle and active exchanges, and the source is evaluated with the new interaction included. An ordinary bilinear coupling to the bare contribution would use $Q(Y_0)$ and give a different system. No observer axiom yet selects (1). The equality is algebraic in a fixed Hamiltonian. There is no adjustment of the law in response to a sampled outcome.

## 2. Solve the feedback exactly

The probe is untouched by $Y_0$. Work in the eigenbasis of $M$. If the two edge signs on the row and column are $a,b$, the signed multiplier is $c=(a+b)/2-i\lambda(a-b)/2$. For probe eigenvalues $m,n$, a matrix entry satisfies

```math
[1-c(m+n)/2]\,h_* = h_0 .
```

The factor is nonzero for an active exchange since $c$ is imaginary. For the idle controls below $`\|M\|\le 1/2`$. Thus off-diagonal entries between different probe eigenvectors vanish in this basis. The solution is unique. On a forward hop the moving block is the old block times

$$
K_{\rm idle}=(I+M)^{-1}, \qquad K_{\rm active}=(I+i\lambda M)^{-1}. \tag{2}
$$

The idle control is the first exchange, for which $a=b=-1$. The active one is the last, with $a=1,b=-1$. Reverse hops have the adjoint factors. The first exchange changes the central raw height from −18 to −16. The physical height stays zero. The last changes both heights from 16 to 18. A specific raw central height of ±18 forces all slopes on either side, so these local conditions single out the two endpoint bonds of the full configuration graph. The apparatus can read the locally stored heights. It needs no external time signal to turn on the interaction. The two controls use different preparations of a static selector.

For a single probe let $M=k\sigma_y$, $0< k\le1/2$, and $\rho=\lambda k$. On an active exchange

```math
K=\frac{I-i\rho\sigma_y}{1+\rho^2}
=r\,e^{-i\theta\sigma_y},\qquad
r^2=\frac1{1+\rho^2},\quad\theta=\arctan\rho .
```

The full generator stays Hermitian. Only a transition block has reduced magnitude. Conditional on completion, an input $|0\rangle$ becomes $(|0\rangle+\rho |1\rangle)/\sqrt{1+\rho^2}$. To see this, conjugate the scalar clock with its last bond scaled by $r$ by the unitary applying the spin rotation on the unique finished configuration. This gives the exact matrix and works even with repeated visits or arbitrary diagonal clock potentials. The rotation depends only on the endpoint, just as in the R75 failure. The factor $r$ also changes the clock dynamics.

Writing $x,z$ for the two output Pauli means gives
$$
\rho=\frac{x}{1+z},\qquad r^2=\frac{1+z}{2},\qquad
P(\mathrm{flip}\mid\mathrm{ready})=\frac{1-z}{2}.
$$
At $\lambda=1,k=1/2$, the pair is $(0.8,0.6)$. The flip probability cannot distinguish opposite signs. Either the $x$ measurement needs a reference, or we can use the [sign-independent paired test](../Pair/README.md).

## 3. How the short idle control calibrates gain

At the first exchange prepare the $+1$ eigenstate of $\sigma_y$. The end bond is reduced by $1/(1+k)$, independent of $\lambda$. Keep the launch, packet reserve and all other rates fixed. At processing time $1/g$, where $g$ is the unmarked central matrix element, read the probability $S$ of remaining in the starting word. This event is distinguishable by the initial central raw height. The predicted value for $k=1/2$ with the small momentum tilt omitted is $0.666570847156$. The tilt changes this by less than $0.000288$.

Here is a uniform inversion bound. In units of $g$, put $u=(1+k)^{-2}$ and let $a(u)$ be the ideal return amplitude at time one. It is real by rank parity. Its power series has terms $(-1)^n m_{2n}(u)/(2n)!$ from closed walks. The weights in $m_{2n}$ are nonnegative polynomials in $u$ of degree at most $n$. The first two terms are $1-u/2$. The remaining derivative has magnitude at most

```math
\sum_{n\ge2} n\,m_{2n}(1)/(2n)!
\le \sum_{n\ge2}\frac{n}{2^n n!}
=\tfrac12(e^{1/2}-1)<1/3.
```

Indeed the free moment generating function is $\cosh(v/18)^{324}$ from the [R74 rank reduction](../../R74/Walk/README.md). Each coefficient of $\cosh x$ is bounded by the corresponding coefficient of $\exp(x^2/2)$ since $(2j)!\ge2^j j!$. Also $a\ge1-u/2\ge1/2$ by $\cos x\ge1-x^2/2$ and the second moment. Thus $S=a^2$ has derivative in $k$ at least $8/81$ across the range. Project any noisy probability onto the predicted interval before inversion. With the stated feedback uncertainty and additional probability error $\epsilon$, the inferred $k$ differs by at most $(81/8)(0.000288+\epsilon)$.

The calibration needs the same apparatus gain in both settings, a known time in units of $1/g$ and a known bare exchange. If only the active channel has an additional gain $d$, the data determine $d\lambda$. No increase in sample size can separate them in this experiment.

## 4. One budget, including the new interaction

Keep the [travelling reserve](../../R75/Streams/README.md) and its compensators. Put
$$
B=1/1024,\quad b=0.00021,\quad \nu=10^{-8},\quad
C=B/2-b-5\nu/4,\qquad g=18\gamma=C/2 .
$$
The rate is deliberately halved relative to R75. The largest idle amplification is 2, so the norm of each site exchange stays at most $C$, including both probe eigenstates. Active blocks are contractions even for the simultaneous two-probe setting. Simultaneous idle calibration of two probes with $k=1/2$ would have a singular denominator. **Calibrate them one at a time.**

With the marked generator substituted, the slot share remains
$$
C I+\nu p_e^2+(Y_i+Y_{i+1})/2+(b+\delta_e)I
$$
in each packet basis. Its lower bound is $\nu/4$ because $b+\delta_e\ge0$. The shares sum to the controller and packet generator, with no unpaid diagonal term at arrival. The rest of the data and meter retain their R75 accounting. The incident directions still oppose one another on the support of each hop. Including the coupled exchange in both the price and $Q$ preserves the signed edge law and its vanishing period. At unit gain [meteredLaw](Meter.lean) imports [R75's composition](../../R75/Streams/Streams.lean) and proves the new feedback relation, exact local recovery and the zero loop together in each probe sector. The factor for every real $\lambda$ has the same sign reversal needed for loop cancellation. Recovery fails at zero gain on active blocks.

In a fixed flux sector the old data dressing can still be removed. The new block acts on the extra registers independently of the old data operation. On completion the original report is therefore unchanged conditional on the sector. The same conditional error bound below $1.70\cdot10^{-18}$ applies for the R75 preparation and tolerances. The probabilities here count **clock completion** without discarding a run on the basis of the field label.

A local record can be added by conjugating the whole generator by a unitary that acts only when the central raw height is 18. In a predetermined basis it copies each probe's two orthogonal labels into a fresh degenerate bit. This dresses the last forward hop and the reversed hop with inverse operations. Conjugate the probe operator in (1) along with the generator. The unitary commutes with the direction labels, so the edge law and spectrum hold in this description too. There is a corresponding starting-word flag for the idle control, which can be implemented by recording departure on the first bond. These are records at a query. Undoing a hop can undo a record. The apparatus assumes prepared bits and a chosen measurement basis. It supplies no energy model for resetting them, making repeated queries, stabilizing a memory or manufacturing the couplings. It uses the original external choice of query time. The paired identity will also hold for a common time distribution.

## 5. The full clock bound

In the ideal clock remove just the small tilt $V=\nu\sum n_e Z_e$ and an irrelevant constant. The normalized rank states of R74 form a 325-dimensional invariant subspace. The two end ranks and their immediate neighboring ranks each contain one word. Modifying either end bond by a real scalar leaves that subspace invariant. The scalar chain in units of $\gamma$ has weights $\sqrt{(j+1)(324-j)}$ for $j=0,\ldots,323$, multiplying the selected end by $r$. The scale of the final bond is a matrix for the original probes. Diagonalize $M$ and remove its phase at the terminal vertex separately in each sector to obtain these scalar problems.

Take $T=\pi/(2\gamma)\simeq203216.02$ in processing units. For the two balanced [flux patterns](../../R75/Feedback/README.md) the actual tilt has norm at most $4\nu$. Integrating the difference between the unitary evolutions bounds the difference of the evolved unit vectors by $e=4\nu T<0.008129$, without assuming that the tilted dynamics remains in the rank subspace. The norm of the component outside the completed space changes by at most $e$. If the ideal probability is $p$, the new probability lies in
$$
[1-(\sqrt{1-p}+e)^2,\ 1-\max(0,\sqrt{1-p}-e)^2]
$$
intersected with $[0,1]$. For the earlier short calibration use the expectation of a projector. Its change is at most the norm difference for unit vectors, by the pure-state trace distance $`\sqrt{1-|\langle a,b\rangle|^2}\le\|a-b\|`$.

| Final squared weight multiplier | Ideal completion | Rigorous interval with tilt |
|---:|---:|---:|
| 1 | 1 | (0.999933, 1] |
| 4/5 | 0.97762273 | (0.9751, 0.9800) |
| 1/2 | 0.82688961 | (0.8200, 0.8336) |
| 1/5 | 0.44846192 | (0.4363, 0.4605) |

**Interval method.** For $r^2=a/b'$ use integer weights $w_j=b'(j+1)(324-j)$ except for the marked bond, where $b'$ is replaced by $a$. Divide each length-$`n`$ walk sum ending at $j$ by the monotone path weight to $j$ and multiply by $(b')^{(n-j)/2}$. The resulting integers satisfy
$$
c_{n+1,j}=c_{n,j-1}+w_j c_{n,j+1}
$$
with zero outside and starting value one at zero. The full monotone product is $`324!\,r`$. The [code](check.py) evaluates the alternating series with Arb intervals. The generator norm in these units is at most 324 by comparison with the unscaled symmetric chain, equivalently the row-sum bound after conjugating by the positive vector with entries $\sqrt{\binom{324}j}$. The unitary Taylor remainder after degree $L$ at scaled time $u$ is at most $(324u)^{L+1}/(L+1)!$ by the integral remainder. Degrees 1580 for $u=\pi/2$ and 128 for $u=1/18$ give tails below $10^{-45}$. A separate floating-point diagonalization checks implementation.

The [tests](results.txt) also build 24 smaller generators with 70 clock positions and four meter levels. They check every matrix entry of the signed constraints, the interaction budget and the spin statistics under direct evolution. The [Lean proof](Meter.lean) covers the scalar feedback equation, uniqueness, a linkage to the previous formal budget and spin identities. The physical choice of coupling, rank reduction with a marked endpoint, inversion estimates and perturbation theory use written arguments.

## 6. A boundary to the claim

Setting $k=0$ restores the R75 measurement with a slower clock, and setting $\lambda=0$ removes the active response even for nonzero $k$. A bare linear rule gives $I-i\lambda M$ instead of its self-consistent counterpart. Its phase is the same for one probe but its amplitude is enhanced. A phase-only circuit can omit the amplitude change. A tuned direct interaction can reproduce the entire answer, as the [two-meter paper](../Pair/README.md) shows. The operational question has moved to whether a separately specified instrument really obeys (1).
