# The best settings for a finite binary comparison

**R527 reading copy of R526 with local navigation updated.** See [the priority audit](Prior.md) for the published six-edge formula and its geometric precedents.

**Daniel John Murray · Bounded Observer R526 · Research draft**  
[Environment theorem](Extra.md) · [Numerical tests](finite.py) · [Results](finite.txt) · [Formal scope](Kernels.md)

In the [exchange experiment](Extra.md), take just two labels and swap them. Keep the endpoint read fixed. Given $L$ even and at least four, we can solve for the optimum among all local binary measurements on the two label registers. The answer is equal steps in a coordinate determined by the preparation and the available number of comparisons. It generally gives unequal angles on the laboratory dial.

## 1. Result

Use the normalized state $|00\rangle v_0+|11\rangle v_1$, with everything else inaccessible to the readers. Put $V=2|\langle v_0,v_1\rangle|$, $D=\sqrt{1-V^2}$. Here $D$ includes unequal priors. The apparatus assumptions and cost $C_L$ are exactly those of the environment theorem.

When $V=0$ the minimum is one. A single label jump suffices. For $`0<V\le1`$ define, for $`0<t<\pi/2`$,

$$
H_t(u)=\sqrt{V^2\sin^2 t+D^2\sin^2 u},\qquad
F_t(a)=\int_0^a\frac{du}{H_t(u)} .
$$

**Finite optimum.** Solve the single equation $L F_t(t)=F_t(\pi)$. It has exactly one solution. Choose angles $\theta_j$ by

$$
F_t(\theta_j)=jF_t(t),\quad 0\le j\le L .
$$

Use the observable $`\cos\theta_j\,Z+\sin\theta_j\,X`$ in the phase convention making the overlap real nonnegative. Its eigenvalues label the outcomes. The minimum is exactly

```math
C_L^*(V)=\frac12\sum_{j=0}^{L-1}
(1-\cos\theta_j\cos\theta_{j+1}-V\sin\theta_j\sin\theta_{j+1}).
```

This gives an exact implicit formula with a one-dimensional root. It specifies one optimum without asserting uniqueness of all apparatus implementations. At $V=1$ it gives ordinary equal angles and $L\sin^2(\pi/(2L))$. At $L=4$ the middle is $\pi/2$, $t=\arctan V$, and the minimum is $2-\sqrt{1+V^2}$.

## 2. Reduction to angles

The compact product of local measurement sets has an optimum. With other settings fixed, the objective is affine in each binary effect. One can replace each in turn by an extreme effect without worsening the objective. An extreme effect is a projector, since any eigenvalue strictly between zero and one can be perturbed in both directions. A constant intermediate outcome costs at least one in total by applying the marginal bound to the two pieces on either side of that setting. The distances from a point mass to the endpoint distribution and its exchange sum to one.

A cost strictly below one is possible for $V>0$. Keep angle zero before the middle, use $\pi/2$ there, then $\pi$ for the rest. This costs one. Nudge the setting immediately before the middle from zero to $\epsilon>0$. Twice the reduction equals $V\sin\epsilon-(1-\cos\epsilon)>0$ for sufficiently small $\epsilon$. Thus it suffices to consider nonconstant projectors.

Every such observable on a two-dimensional register has a unit Bloch vector. At polar angles $a,b$ the correlation is at most $\cos a\cos b+V\sin a\sin b$, by bounding the cosine of the azimuthal phase combination by one. Choosing a shared real plane after rephasing attains all these bounds at once. Hence maximize the sum of those correlators with angles in $[0,\pi]$ and endpoints $0,\pi$.

## 3. A conserved number between consecutive settings

All interior sines are positive. If an interior vertex is at a pole, moving it slightly inward improves the sum whenever either neighbour has positive sine. Thus a pole would propagate to every interior site and the cost would be at least one.

At an interior angle $a$ with neighbours $b,c$ write

$$
f_a(b)=\sin a\cos b-V\cos a\sin b,\qquad
K(a,b)=\sin a\sin b+V\cos a\cos b .
$$

Stationarity gives $f_a(b)=-f_a(c)$. Now

$$
f_a(b)^2+K(a,b)^2=\sin^2a+V^2\cos^2a,
$$

so the two neighbouring values of $K$ have the same square. Their sum is positive since

```math
\sin a\,[K(a,b)+K(a,c)]=
(\sin^2a+V^2\cos^2a)(\sin b+\sin c)>0.
```

Consequently every edge has **the same positive value** $`k=V\cos\theta_1<V`$. These identities are the algebra in [Finite.lean](Finite.lean).

For fixed interior $a$, the function $K(a,b)$ has a single maximum as $b$ runs from zero to $\pi$. It increases then decreases, and $K(a,a)\ge V>k$. The two neighbours cannot coincide, since this would give $f_a(b)=0$ and $k^2\ge V^2$. Thus they lie on opposite sides of $a$. The angles strictly increase from zero. Write $t=\theta_1$. Positivity gives $t<\pi/2$ and the other endpoint gives $\theta_{L-1}=\pi-t$.

## 4. Recovering the spacing and proving uniqueness

For $0\le a\le\pi-t$ there is exactly one $b>a$ solving $K(a,b)=V\cos t$, by the preceding shape and $K(a,\pi)\le V\cos t$. At $a=0$ use $K(0,b)=V\cos b$. The derivative in $b$ on this solution is negative, the derivative in $a$ positive. Their magnitudes are respectively $H_t(a)$ and $H_t(b)$ by the squared identity. Implicit differentiation gives $db/da=H_t(b)/H_t(a)$. Therefore $F_t(b)-F_t(a)$ is constant, equal to $F_t(t)$ by evaluation at zero. This proves the spacing rule and the equation.

The right side $F_t(\pi)$ is strictly decreasing in $t$. For the step, substitute $\sin u=\sin t\sin w$ to get

```math
F_t(t)=\int_0^{\pi/2}
\frac{\cos w\,dw}{\sqrt{V^2+D^2\sin^2 w}\sqrt{1-\sin^2 t\sin^2 w}} .
```

This increases strictly. A global optimum exists and supplies a root, so no additional existence assumption or search over stationary points is needed. This proves the result. The coordinate is an elliptic integral. In the interior as $t$ approaches zero at fixed $`0<V<1`$, differences of the coordinate tend to differences of $\log\tan(u/2)/D$. This recovers the hyperbolic spacing of the long-chain construction. It does not identify the geometry of spacetime.

## 5. A test with eight edges

At $V=0.8$ and $L=8$ the optimum angles in degrees are

$$
0,\ 10.38129,\ 25.79625,\ 51.89715,\ 90,\ 128.10285,\ 154.20375,\ 169.61871,\ 180 .
$$

| Design | Sum of disagreement probabilities |
|---|---:|
| Equal dial angles | 0.67403368 |
| Hyperbolic interior with fixed end edges | 0.61230769 |
| Finite optimum | 0.60897067 |
| Infimum over all lengths | 0.60000000 |

At any finite length a positive visibility leaves a gap. A finite test can still resolve an operational question.

**Prospective protocol.** Fix eight edges, equal dial angles for the ideal $V=1$ alternative, and 614 independent identical trials. Choose one edge uniformly per trial independently of the source, reveal only each local input, protect the readouts until committed and rename the last endpoint externally. Retain every trial. Use a prespecified binary response for a missing output. The model must cover all trials and response rules. Stop the inference if isolation, the source assumptions or the input and recording contract fail.

The null $D\ge0.6$ implies mismatch probability at least $0.6/8$ by the environment theorem. Reject that null if **31 or fewer** mismatches occur. The one-sided binomial false rejection risk is at most 0.009861. Ideal equal-angle quantum probability $\sin^2(\pi/16)$ gives power 0.95174. This would bound guessing by an observer with all outside registers under the model. Independently, the same threshold tests the simpler null that the absolute difference between the two endpoint label probabilities is at least 0.6 under the operational assumptions alone. Neither test certifies a unique quantum mechanism.

These are design calculations. No data were collected. The [script](finite.py) also compares 54 cases to four numerical searches per case, checks the conserved number, the gradient and the analytic brackets. The search is a check on the derivation, with the global argument above carrying the claim.

## 6. Prior work and limits

The score is a nearest-neighbour anisotropic spin energy with fixed opposite endpoints. Elliptic-function static solutions in related spin systems have substantial precedent, including [Lakshmanan and Saxena](https://arxiv.org/abs/0712.2503). See also the chained Bell and Hardy-ladder references in [the exchange theorem](Extra.md). We claim no historical priority. Our question fixes the measured endpoint and the two accessible registers. The conclusion does not optimize over preparations, auxiliary shared states or unrelated Bell experiments. The nonuniform coordinate here concerns controls of an apparatus.
