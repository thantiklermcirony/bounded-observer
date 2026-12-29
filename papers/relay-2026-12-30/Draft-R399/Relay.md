# Can local clocks predict when two messages will cross a chain?

**Daniel John Murray · Bounded Observer R399 · 30 December 2026**

[Overview](README.md) · [Tests](relay.py) · [Output](relay.txt) · [R390 permanent contacts](../Draft-R390/Permanent.md) · [R394 spin transfer](../Draft-R394/Spread.md) · [R398 exact arrival](../Draft-R398/Copies.md) · [R398 reliable arrival](../Draft-R398/Front.md)

Two stations each prepare one bit. They send them towards each other through the same system at the same time. Can the stations predict when to read the other bit using only measurements made before the journey?

**Yes, in a specified family of spin chains.** The time assigned to a route is the sum of the times $1/(2b_j)$ of its bonds, where $b_j$ is the spectral width of a bond in common clock units. On the selected chain the two success curves agree at **every** time, even with unequal bonds. For smoothly varying widths the predicted time gives success tending to one in both directions. At any fixed fractional advance the best receiver has exponentially little information about the specified message. In a uniform chain the limiting speed is $2b$ sites per unit time.

Widths alone cannot justify this prediction. Sections 1 and 2 give measurements that identify the required dynamics and an example that fools a weaker test. Section 3 bounds all chains with the given budgets. Sections 4 and 5 construct messages reaching that bound in leading order. This is a written proof with synthetic checks. It assumes finite quantum mechanics and trusted access to subsystems.

## 1. Learning the generator from inside

Take $n\ge 2$ qubits with a fixed, initially unknown Hamiltonian $H$, in units $\hbar=1$. Supply calibrated local Pauli axes. Label a **candidate** route $1,\ldots,n$. We initially allow arbitrary interactions on these qubits, including interactions off the route. Write $\tau=\mathrm{Tr}/2^n$, $`\|A\|_2^2=\tau(A^\dagger A)`$ and $K A=-i[H,A]$. A sign is a Hermitian observable with square $I$. For a nonidentity Pauli word $P$, launch $(I+P)/2^n$ and measure a nonidentity Pauli word $Q$ after a wait $t$. Its mean is $\tau(Qe^{tK}P)$. Define the curvature

```math
 k(P)=-\left.\frac{d^2}{dt^2}\tau(Pe^{tK}P)\right|_{t=0}
     =\|KP\|_2^2 .
```

For each candidate bond take two initial slopes, with the displayed signs,

$$
 d_j=-\tau(Z_jX_{j+1}K X_j)
     =\tau(Y_jZ_{j+1}K Y_{j+1}). \tag{1}
$$

Both are twice the coefficient of $B_j=Y_j X_{j+1}$ in the Pauli expansion of $H$. Indeed $-i[B_j,X_j]=-2Z_jX_{j+1}$ and $-i[B_j,Y_{j+1}]=2Y_jZ_{j+1}$. No other word contributes to either slope because multiplication by a fixed Pauli word is one-to-one up to phases.

If site $j$ reads elapsed time $r_j t$ with $r_j>0$, the first slope in its units is $L_j=d_j/r_j$ and the second in the neighbour's units is $R_j=d_j/r_{j+1}$. Thus $L_j/R_j=r_{j+1}/r_j$ whenever $d_j\ne0$. This works even in the presence of other terms. Set the first rate to one, propagate the ratios and convert the curvatures back using the **square** of the rates. This assumes that each station can arrange a joint read on its adjacent pair at the end of its own wait. Comparing records and scheduling a common launch and inspection are separate resources. Ratios on a path fix relative rates, with no independent loop test and no determination of clock offsets.

**Certificate.** In common units define

```math
 \begin{aligned}
 H_* &= \tfrac12\sum_{j=1}^{n-1} d_j B_j,\qquad
 R=H-\tau(H)I-H_*,\\
 E &= k(Y_1)+k(X_n)
       +\sum_{j=1}^{n-1}\big[k(X_j)+k(Y_{j+1})-2d_j^2\big].
 \end{aligned}
```

Then

```math
 4\|R\|_2^2\le E . \tag{2}
```

To prove it, expand $H=\sum_P h_P P$. Orthogonality gives $`k(Q)=4\sum_{P:\,PQ=-QP} h_P^2`$. The sum of the $X,Y$ curvatures counts each bond $B_j$ twice, exactly removed by $2d_j^2$. Each other nonscalar word anticommutes with at least one tested single-site sign. This proves (2). Hence **zero residual forces $`H_*`$ up to an energy shift**, without imposing a two-body or nearest-neighbour restriction. The test presumes the stated qubits exhaust the measured system. It cannot rule out an unseen, uncoupled sector.

For small residual, any single sign message of section 3 has success probability differing by at most $|t|\sqrt E/2$ from the result under $`H_*`$ for the same measurement, also after optimization. Indeed the variation-of-constants formula for the evolved sign bounds its normalized 2-norm change by $`2|t|\|R\|_2`$, since the sign retains operator norm one. The corresponding state trace distance is at most half that change. The error allowance grows with the journey. For example $E=o(n^{-2})$ suffices at times of order $n$ for vanishing error, assuming exact fitted slopes. Measurement uncertainty in those slopes and the time derivatives needs separate control.

Set $b_j=|d_j|>0$. Local $Z$ conjugations flip both $X,Y$ on a site. Choose successive flips along the open path to make every coefficient positive and use those axes for the messages. A zero coefficient disconnects the ideal chain.

## 2. What a weaker test misses

Suppose each term acts on at most two qubits, possibly far apart. In this case even

```math
 k(Y_1)=k(X_n)=k(X_jY_{j+1})=0 \qquad(1\le j<n) \tag{3}
```

forces the form $`H_*`$ up to a scalar. For each Pauli word present, let $x_j,y_j$ be the indicators that it anticommutes with $X_j,Y_j$ respectively. Equation (3) gives $y_1=x_n=0$ and $x_j=y_{j+1}$. An occupied index $x_j=1$ needs both sites $j,j+1$. Two such indices would require at least three sites. A single occupied index gives precisely $B_j$, and none gives the identity. Thus under this restriction the remaining curvatures $k(X_j)=k(Y_{j+1})=b_j^2$ determine all magnitudes. The slopes still give the signs.

Without the restriction, take $n\ge3$ and

$$
 H'=\tfrac b2 Y_1Z_2\cdots Z_{n-1}X_n .
$$

This passes (3) and every stated single-site curvature of the uniform model. Yet all slopes (1) vanish. Across a gap containing an untouched site, a tracial message has **zero** receiver bias for every time. Conjugation by the exponential of one Pauli word leaves each launch word in the span of itself and its product with that word. The first has zero partial trace over the launch and the second over the gap. This concerns decodability under the stated preparation, even though the generator acts nonlocally.

Even with a known path and identical spectral widths, commuting bonds $b_j Z_j Z_{j+1}/2$ spread an initially local operator by at most one site. All gates disjoint from the initial support can be cancelled first. Transport requires evidence about the action of the bonds where they meet.

## 3. An upper bound for any chain with these widths

Allow arbitrary finite-dimensional sites, onsite terms and adjacent bonds $h_j$ with spectral widths at most $b_j>0$. Use normalized trace on dimension $D$. Choose equally likely states $\rho_\pm=(I\pm M)/D$ for a traceless sign $M$ supported at or left of $p$. This prepares one polarized binary degree of freedom with the rest maximally mixed, allowing a reversible encoding inside the sender. Let a receiver access sites $q,\ldots,n$ for $q>p$, with any joint measurement and no interventions during transit. Then

$$
 \boxed{2P_{\rm best}(t)-1\le
   \inf_{\gamma>0}\exp\left[2\gamma |t|-
   \sum_{j=p}^{q-1}\mathrm{arsinh}(\gamma/b_j)\right].} \tag{4}
$$

Expand the evolving $M(t)=e^{tK}M$ in a product orthonormal operator basis containing the identity on each site. Group traceless strings by their rightmost nonidentity site $j$, with projections $\Pi_j$. The optimal bias equals the normalized trace norm of the conditional expectation onto the receiver algebra. Indeed the difference of the two reduced states is twice the retained sign divided by the receiver dimension, and the optimal measurement separates its positive and negative eigenspaces. This norm is at most the normalized 2-norm, bounded by $`\| \sum_{j\ge q}\Pi_j M(t)\|_2`$. The tail includes some strings the receiver cannot see.

The generator $K$ is skew-adjoint and can extend the endpoint by at most one site, so it is block tridiagonal. Only $h_j$ connects block $j$ to $j+1$. Its commutator norm on operator space is at most $b_j$ by subtracting the midpoint of its spectrum. Multiply block $j$ by $e^{w_j}$, choosing $w_p=0$ and $w_{j+1}-w_j=\mathrm{arsinh}(\gamma/b_j)$. In the transformed generator the Hermitian part has zero diagonal and adjacent blocks of norm at most $b_j\sinh(w_{j+1}-w_j)=\gamma$. Its quadratic form is bounded above by $2\gamma$ times the squared vector norm using $2ab\le a^2+b^2$. The weighted norm starts at most one and grows at most as $e^{2\gamma |t|}$. Removing the weights on the tail proves (4). Group by the leftmost site for the reverse direction.

For $`0<b_{\min}\le b_j\le b_{\max}<\infty`$ uniformly, put

$$
 T_{pq}=\sum_{j=p}^{q-1}\frac1{2b_j}.
$$

The exponent in (4) is at most $2\gamma(|t|-T_{pq})+(\gamma^3/6)\sum b_j^{-3}$ by integrating $(1+x^2)^{-1/2}\ge 1-x^2/2$. At $|t|\le(1-\epsilon)T_{pq}$ a small fixed $\gamma>0$ gives exponential decay in $q-p$ for each fixed $0<\epsilon<1$. This excludes reliable early arrival for these tracial inputs. It does not bound every possible background preparation by the same formula.

## 4. Sending two local signs through each other

Use the same positive-coefficient $`H_*=\sum b_j Y_jX_{j+1}/2`$ for all routes. Introduce Majorana operators

$$
 c_j=Z_1\cdots Z_{j-1}X_j,\qquad C(f)=\sum_j f_j c_j .
$$

They satisfy $`\{c_j,c_k\}=2\delta_{jk} I`$, $ic_jc_{j+1}=B_j$, and for real vectors $`\|C(f)\|_{\rm op}=\|f\|_{\ell^2}`$. Direct commutation gives $e^{tK} C(f)=C(e^{tA}f)$ with the real skew matrix

```math
 (Af)_j=b_j f_{j+1}-b_{j-1}f_{j-1}, \qquad b_0=b_n=0 .
```

A single $c_j$ generally reaches back to the end of the chain. **Pairing two of them removes the entire common prefix.** For orthonormal real columns $F=(f,g)$ in a station window, $M_F=iC(f)C(g)$ is a Hermitian sign supported in that window. The scalar part vanishes by orthogonality and the remaining two-index words are traceless. Thus $M_F$ can be prepared or measured as one binary observable within the window. Its evolution is exactly $M_{e^{tA}F}$.

Reading $M_G$ for another real orthonormal pair gives success

$$
 P_{F\to G}(t)=\tfrac12\left[1+\det(G^\mathsf T e^{tA} F)\right]. \tag{5}
$$

Indeed the mean signed correlation is $\tau(M_G M_{e^{tA}F})$. The two-index products $ic_jc_k$ for $`j<k`$ are orthonormal Pauli words. Their coefficients in each sign are the two-row minors of its column matrix, whose inner product is the determinant in (5).

Let $S$ multiply site $j$ by $(-1)^j$. Then $SAS=-A$. For unstaggered pairs $F,G$ at the left and right stations, transmit $SF$ to $SG$ rightwards and $G$ to $F$ leftwards. The two overlap matrices are transposes because

$$
 (SG)^\mathsf T e^{tA} SF=G^\mathsf T e^{-tA}F
      =(F^\mathsf T e^{tA}G)^\mathsf T .
$$

This proves **exact reciprocity** for these encodings, even on a short chain with arbitrary bond strengths. Neither reflection symmetry nor high success is needed for the identity.

For simultaneous transmission, launch $(I+xM_{SF})(I+yM_G)/2^n$ with independent uniform signs $x,y$ and disjoint windows. Measure $M_{SG}$ and $M_F$ at one common time. The launch signs commute and the read signs commute. Averaging over the other bit gives precisely the one-bit state for each direction. Each marginal therefore obeys (4) for its window gap and (5) for its specified read. If both probabilities equal $P$, the chance of both correct is at least $2P-1$, without an independence assumption on errors. This statement does not give the bound (4) conditional on knowing the other bit. Three orthogonal packets within a window also give a logical qubit through the anticommuting signs $iC(f)C(g)$ and $iC(g)C(h)$.

## 5. Attaining the predicted time

Fix a positive $C^3$ profile $b$ on $[0,1]$ and take $b_j=b((j+1/2)/n)$. Let two station centres $`a<c`$ have separation of order $n$ and stay a fixed positive fraction of $n$ from the ends. Define a continuous interpolation of the site index and a travel-time coordinate by

$$
 v(x)=2b(x/n),\qquad s'(x)=1/v(x).
$$

Midpoint quadrature gives $s(c)-s(a)=T_{ac}+O(n^{-1})$. Choose a scale $w$ with $n^{1/3}\ll w\ll n$. For either of two fixed real, compactly supported $C^3$ shapes $h$ with disjoint supports and unit integral of $h^2$, sample

```math
 u(x,t)=\frac{1}{\sqrt{w v(x)}}\,
 h\left(\frac{s(x)-s(a)-t}{w}\right).
```

At launch, place the two normalized columns in $F$. Define $G$ by the same prescription centred at $c$. The windows have width $O(w)$ in site indices. Rightgoing columns are staggered. Removing that staggering converts the equation to $\dot u=-Au$.

The sampled envelope approximates this last equation uniformly over the trip. In detail,

$$
 \partial_t u=-v\partial_xu-\tfrac12 v'u .
$$

Set $D_j(z)=b((j+z/2)/n)u(j+z,t)$. The lattice right side $D_j(-1)-D_j(1)$ equals $-2D_j'(0)$ plus a remainder bounded by a constant times $\sup_{|z|\le1}|D_j'''(z)|$. The leading term is exactly the displayed derivative. Each spatial differentiation of a profile or a packet costs $O(n^{-1}+w^{-1})$, giving pointwise remainder $O(w^{-7/2})$ on $O(w)$ sites and zero elsewhere. The boundaries remain outside that support. Thus the residual in $\ell^2$ is $O(w^{-3})$.

Skew evolution preserves norm, so integrating the residual over $O(n)$ time gives error $O(n/w^3)$. The initial and final continuous squared norms are one by change of variable to $s$. Sampling changes each by $O(w^{-1})$ by integrating the absolute derivative of the squared envelope. The time error $O(n^{-1})$ changes the sampled vector by $O(1/(nw))$. Consequently

```math
 \|e^{T_{ac}A} SF-SG\|_{\rm F}
      =O(n/w^3+w^{-1})=o(1), \tag{6}
```

where $\rm F$ denotes the ordinary matrix Frobenius norm. Reverse the sign of $t$ in the moving envelope for the unstaggered reverse trip. Equation (5) now gives success tending to one both ways. More strongly, the sum of the two column errors bounds the operator norm difference between evolved and target signs by the product rule. For any initial eigenstate of the launch sign the wrong projector has probability at most one quarter of that squared difference.

The nearest edges of the windows in (4) differ from the centres here by $O(w)=o(n)$. Thus fixed fractional advances over the centre time remain excluded asymptotically. The same chain works for each fixed macroscopic pair, with no retuning between routes. Local encoding, decoding and scheduling are granted outside the transit interval. No persistent memory of the passage, sharp finite front, or accuracy for arbitrary rough profiles follows.

## 6. Finite checks and a way to challenge the prediction

Run `python relay.py` with NumPy and SciPy. [The output](relay.txt) enumerates all nonscalar seven-site Pauli words, then checks six-qubit matrices including negative bonds, the nonlocal rival and an imperfect Hamiltonian. Larger examples use the exact reduction (5) with sparse matrix exponential actions. The data are computed, with no laboratory measurements.

The code uses zero-based positions $A=n/5$, $B=n/2$, $C=4n/5$ and $b(x)=1+\lambda x$ for $\lambda=0$ or $0.64$. Simulated rates are $r_j=1+0.22\sin(2\pi j/n)+0.13j/n$. The code generates the ideal slopes analytically, reconstructs relative rates and sums inferred bond times **before** evolving the messages. The packet shapes are normalized translates of $`(1-z^2)_+^5`$ by $\pm1$, with $w=0.55\sqrt n$. Encoding uses the known profile. The timing prediction uses only the synthetic local slopes. The two probabilities in each row agree by section 4.

| Sites | Ramp | Route | Predicted time | Each correct | Both correct, lower bound | Nearby peak delay |
|---:|---:|:---:|---:|---:|---:|---:|
| 640 | 0 | AC | 192.00000 | 0.9899925 | 0.9799850 | 0.6634 |
| 640 | 0.64 | AC | 146.49356 | 0.9978279 | 0.9956557 | 0.3047 |
| 1,600 | 0.64 | AB | 196.48198 | 0.9996750 | 0.9993500 | 0.1858 |
| 1,600 | 0.64 | BC | 169.75193 | 0.9998650 | 0.9997299 | 0.1197 |
| 1,600 | 0.64 | AC | 366.23390 | 0.9991255 | 0.9982509 | 0.3051 |
| 3,840 | 0.64 | AC | 878.96137 | 0.9996345 | 0.9992690 | 0.3052 |

Values are rounded. Each probability is evaluated at the predicted time. The final column locates a nearby maximum afterwards by a zero of the derivative, illustrating a finite timing offset. The last output column gives the base-ten logarithm of the bias ceiling (4) at three quarters of the travel time **between the nearest edges of the actual windows**. In the last example that log is about $-112.56$. This is an analytic bound evaluated numerically, well below what a practical count of trials could resolve.

To test the model, estimate (1) and (2) without using any arrival data, freeze the two packet shapes and inspection times, then compare the observed curves in both directions. A reproducible directional discrepancy exceeding measurement, preparation, timing and generator errors would reject this calibrated description. For instance the ideal 640-site ramp predicts over $0.997$ in each direction at the stated time. A residual with $\sqrt E\le10^{-4}$ alone would cost at most $0.00733$ per marginal there. Such precision and independent calibration have not been demonstrated.

## 7. Relation to the earlier questions

In [Common](Common.md) and [Paths](Paths.md) the stations are mutually exclusive outcomes of one question. Here two stations are different tensor factors or windows of factors, so they can hold messages simultaneously. Their measured slopes calibrate a common path in units of travel time. The two models use different experimental access and neither identification theorem is being assumed in the other.

R390 counts links from the first nonzero contact response using two copies. Here trusted axes and pair reads give a different identification test on one system. R394 transports many occupations by a designed mirror, with a thermal budget. Here one polarized bit moves through a tracial background. R398 charges the total spectral width in a transition task. Here the budget is the width of **each** adjacent term, and the optimality statement concerns a single scheduled inspection at leading order. There is no conversion of the factor two here into a universal speed of light.

The finite-velocity question goes back to [Lieb and Robinson](https://www-thphys.physics.ox.ac.uk/talks/CMTjournalclub/sources/LR.pdf). For normalized operator growth and rightmost-support projections see [Chen and Lucas, especially Appendix C](https://arxiv.org/pdf/2105.09960). For inhomogeneous chains and weak bonds see [Baldwin, Ehrenberg, Guo and Gorshkov](https://arxiv.org/abs/2208.05509). The construction draws on [Osborne and Linden's wave packets and sublinear station sizes](https://arxiv.org/abs/quant-ph/0312141) and the possibility of [communication through highly mixed spin chains studied by Cappellaro, Viola and Ramanathan](https://arxiv.org/abs/1011.0736). For estimating a Hamiltonian from short-time data and the associated errors see [Zubida, Yitzhaki, Lindner and Bairey](https://arxiv.org/abs/2108.08824). No historical priority is claimed.

The result ties together three checks on one system. Its local signed responses fix a candidate generator, its bond widths set a bound on information flow, and its chosen messages approach that bound from either direction. The supplied qubits, axes, clocks, operations and successful calibration carry physical content. Why nature should supply them, or why different kinds of matter would share the same limiting speed, remains open.
