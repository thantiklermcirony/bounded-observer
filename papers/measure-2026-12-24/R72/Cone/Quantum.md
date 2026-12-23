# Can the receiver keep the answer?

[Experiment](README.md) · [Action and expansion](Gravity.md) · [Complementary charges](../Read/README.md) · [Numerical bounds](results.txt)

**Conditional statement.** For the stated input family in the 64-site circuit below, a single station can produce two identical classical reports in neutral memories, reset the charged sensor words and deliver one report eight edges away. The chance that any of these tasks fails is below $10^{-15}$. This is an existence bound using extraordinarily large resources. The Gaussian argument is a written proof with interval checks. [Lean](Cone.lean) covers component implications only.

## 1. A local quantum dynamics

Use $L^2(\mathbb R^2)$ per site for radius and lifted angle. Set $M=2^{520}$ and $[u,p]=[\phi,\ell]=i/M$. Each conjugate pair starts in a minimum-uncertainty Gaussian with the stated central data. The four initial standard deviations in order $u,\phi,p,\ell$, multiplied by $\sqrt{2M}$, are $1/8,1/(8u_0),8,8u_0$. Use a product state in the relevant initial interval. Outside it anything consistent with that marginal is allowed. Work at fixed $z$, uniformly in its stated band, or integrate over the conserved momentum as in [Gravity](Gravity.md).

Extend $S$ to $A(u)=S(g(u))$ where $g(u)=u$ for $0.1\le u\le1.55$. Outside, at the nearest endpoint $e$, take $g=e+0.05\tanh(20(u-e))$. Thus $A$ is positive and bounded, with $`0.049<A<4`$. This defines an oscillator model on a lifted chart, including the tails of the packets. It does not quantize the whole sphere.

Put $`[a]_1=\min(a,1)`$. For each following nonnegative action use the unitary $`\exp(-izM[a]_1)`$.

1. At every link, $a=c_nt_n V_{ij}/h$ with $A$ in place of $S$.
2. On site, $a=h p^2/(4(t_n+h/2))$.
3. On site, $a=h\ell^2/(2(t_n+h/2)A(u)^2)$.
4. Repeat the second action.

Skip the three drifts at tick 16. The station phases described below act before each kick. All link actions are diagonal in positions. In the backwards evolution of a local observable, commuting link gates disjoint from its original support cancel before any remaining link is applied. The support expands by at most one link. This proves the one-step premise of the [causal induction](Cone.lean) for reduced states. The same restriction holds for a collection of frozen records through tick $k$. In particular each relevant prefix can be evaluated in a smaller circuit. Keep the two incoming edges for each site whose drift matters and discard drifts on the discarded endpoints. The argument works for arbitrary states. The shared momentum is fixed or averaged over with no local access to its conjugate.

## 2. A finite receiver

Use 15 pairs of registers at site zero, one pair for each $k=2,\ldots,16$. Each register has $N=2^{26}$ logical states with 26 complementary charge bits as in [Read, sections 2 and 3](../Read/README.md). The input amplitudes are the coefficients of $(1+w+\cdots+w^{m-1})^8$, $m=N/8$, divided by their Euclidean norm and padded to $N$. These are fixed independently of the signal. The largest occupied index is $`8(m-1)<N`$.

Let $P$ in this paragraph denote a period in millionths, 64 for the radial register and 16384 for the angular register. A word $j$ should acquire phase $-2\pi j X/P$ or $-2\pi j Y/P$. For a coefficient $a$ and local coordinate $x$ define the positive action on the code

```math
K=2G|a| + a(2\pi 10^6j/P-G)\,\mathrm{clamp}(x,-2,2),
\qquad G=\pi 10^6(N-1)/P .
```

Apply $\exp(-izK)$. This is a joint field and memory interaction. For $X$ use $x=u$ at ticks $0,1,k$ with coefficients $1-H_k/H_1,H_k/H_1,-1$. For $Y$ use $x=\phi$ at $k$ with coefficient one. Absolute coefficients per pair sum to at most 33. In the central comparison, the terms independent of $j$ are common phases. In the true experiment their field dependence is included.

Allow arbitrary unitaries on the fixed combined charge sector at a single site. Prepare the 30 words from fixed ready states. At the end use a single reversible map taking **each product Fourier basis vector** with blank auxiliaries to the reset charged words, its full bin string in neutral scratch space and two copies of the deterministic report. Distinct bin strings have orthogonal images even if their reports coincide. Complete this isometry to a unitary on the sector. Decoding includes an invalid outcome. No unknown quantum state is cloned. One copy is passed along eight nearest-neighbour SWAPs at one edge per additional tick. Other records are isolated by assumption. The scratch space keeps the information needed for reversibility.

Any such finite gate has a positive generator with spectrum in $[0,2\pi]$ by choosing eigenphases for $\exp(-iK)$. A SWAP $S_w$ uses $\pi(I-S_w)/2$. The actual factor $z$ changes the ideal sequence by at most $`c=39\cdot2\pi\,2^{-136}`$ in norm. Preparation and readout are abstract large on-site gates with no gate synthesis, noise protection or autonomous timing claim. The model supplies blank memories and a synchronized sequence of operations.

## 3. Error of a prefix with the meter included

Compare all records through the actual first arrival, or through tick 16 for silence. Extra registers with future arrivals have also received their early phase kicks. Include those kicks. Subsequent operations on the field and the other registers cannot change the joint statistics of the finished registers. We may evaluate the ideal output in their joint Fourier basis, then include the final gate errors. No post-arrival Gaussian approximation is required.

In the restricted circuit replace each field generator by its **unclipped second-order Taylor polynomial** at the moving undriven center of that gate. Replace each sensing coordinate by its central value. Each quadratic shear is a function of mutually commuting variables and transforms the conjugate variables affinely by differentiation. The comparison packet is exactly Gaussian. Its means follow the [given classical recursion](README.md), and its centered operators follow the tangent recursion. No assumption of a classical trajectory for the true packet enters the norm estimate.

Within the shrinking region, the sites about to drift have been free through their previous drift. At most one neighbour on the advancing edge differs. Its position is the one in the two-variable recursion. This is why the calculation can bound the full tangent map needed for the records without controlling the entire subsequent wave. The silent case uses the free terms of the same bounds.

Here are details for checking the tangent enclosure. Scale the standard deviations by $\sqrt M$. Initially the componentwise bounds are $(1,1,8,2)$. If the bounds before a kick are $(X_0,Y_0,P_0,L_0)$, write $s=S(u),c'=S'(u)$ and $a,k'$ for the corresponding neighbour values. For angle difference $\theta$ the triangle inequality in state norm adds at most the following to $P_0,L_0$ per link

$$
B[(2+(|qsa|+|c'k'|)(1-\cos\theta))X_0+2|c'a\sin\theta|Y_0],
$$
$$
B[(|c'a|+|sk'|)|\sin\theta|X_0+2|sa|Y_0].
$$

With the resulting bounds $b_p,b_l$, form $b_w=X_0+rb_p/2$. At the midpoint let $a=S(w),c'=S'(w)$ and $`\lambda_*=|L|`$. Then

```math
b_j=b_p+r[\lambda_*^2(|q|/a^2+3(c')^2/a^4)b_w+2\lambda_*|c'|b_l/a^3],
```

```math
b_f=Y_0+r[b_l/a^2+2\lambda_*|c'|b_w/a^3],\qquad b_u=b_w+rb_j/2.
```

[The code](check.py) takes interval unions with the free neighbour, both signs and the free momentum. At every needed substep $10^{14}/\sqrt M$ bounds each actual **reference** deviation. Correlations are allowed. Within a commuting layer the gate arguments are unchanged by the other gates.

For any one field action let $d$ be the largest absolute displacement of its at most four commuting arguments, and $Q_2$ its Taylor polynomial. Throughout the enclosure $`0.14<u,w<1.54`$, $|P|,|J|<7$, $|L|<1.2$, link radius difference below $0.001$ and angle difference below $0.025$. On $d<10^{-4}$ the actions are all strictly below one. For example the angular action is below $0.016(1.201)^2/(2\cdot0.139^2)<0.60$. On this neighbourhood $A>0.139$, $A<4$, $|A'|<5$, $|A''|<8$, $|A'''|<10$. Differentiating $A^{-2}$ three times gives $-24(A')^3/A^5+18A'A''/A^4-2A'''/A^3$. The third partials of each action are bounded by $10^{12}$, and first and second partials at the center by $10^9$. Taylor's formula here, and $1+|Q_2|\le 2+4\cdot10^9d+8\cdot10^9d^2$ for larger $d$, give globally

```math
|[a]_1-Q_2|\le10^{20}d^3 .
```

Since $d^6$ is bounded by the sum of four sixth powers and each centered Gaussian has sixth moment 15 times the variance cubed, the state-norm error of a gate is at most $`2M10^{20}\sqrt{60}\,\sigma_*^3`$, $`\sigma_*=10^{14}/\sqrt M`$. This uses the pointwise phase inequality for functions of the same commuting variables. Telescope products on the comparison state before each gate. At most $64(17+48)=4160$ field gates contribute. Meter clamps are 1-Lipschitz and the comparison means are in range, giving another $`2\cdot15\cdot33 G_{\max}\sigma_*`$. The total including control error is below $3.5\cdot10^{-12}$ in state norm. This counts disturbance from the meter. It is a bound on the restricted calculation only.

## 4. Converting a phase into a reliable report

Use the Fourier sign that peaks at the measured phase. At circular error at least $\epsilon$ in a period $P$, the geometric sum has modulus at most $1/\sin(\pi\epsilon/P)$ up to the half-period. The norm of the coefficient vector is at least $m^8/\sqrt N$ by Cauchy–Schwarz. Summing at most $N$ squared normalized Fourier amplitudes gives a tail **norm** bounded by

$$
T(P,\epsilon)=\sqrt N/[m\sin(\pi\epsilon/P)]^8.
$$

Read bins in the centered interval around zero. The ranges in [the experiment](README.md) keep all relevant ideal values away from the wrap. The two tolerances are $0.0005$ and $0.02$ in millionths. Before arrival the radial signal stays below threshold on good outcomes. At arrival it exceeds threshold, and the two good bins give the correct row and unique label. No restriction is needed on later bins. Each of at most 15 relevant pairs has bad-event norm at most the two tail norms plus the comparison error. By the union bound, adding $2c$ for possible final control error, the probability of any wrong report, reset failure or failed delivery is below $10^{-15}$. [Replay](results.txt) gives $7.66\times10^{-16}$ rounded. The bound is conditional on this exact circuit and state family. There is no empirical success rate here.
