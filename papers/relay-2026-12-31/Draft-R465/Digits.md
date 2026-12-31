# How many boundary phases must coexist?

**R465 · Daniel John Murray · Extension for programmable twists · Written proof for review**

[Query model](Main.md) · [Counter](Register.md) · [Coherent readout](Readout.md) · [Limits](Limit.md) · [Checks](digits.py) · [Transcript](digits.txt)

The number of phases that a device can choose between and the number it must hold in superposition are different resources. Suppose one wave call supports a coherent direct sum of specified boundary twists, preserving their relative phases. A new list can be supplied between experiments. Under the other assumptions of [Main](Main.md), the optimal query order there still suffices with the following **simultaneous phase address dimension**.

| Supplied moment | Address dimension at a time | Calls |
|---|---:|---:|
| $0<\delta<2$ | Constant | $O(\epsilon^{-1/2-1/\delta})$ |
| $\delta=2$ | $O_\nu(\epsilon^{-\nu})$ for every fixed $\nu>0$ | $O_\nu(\epsilon^{-1})$ |
| $\delta>2$ | Constant | $O(\epsilon^{-1})$ |

The middle row allows an arbitrarily small fixed power. Whether a constant address suffices there is open in this argument. In all three rows dyadic phases of denominator $O(\epsilon^{-1/\delta})$ suffice. Constants may depend on $N,d,\Omega,B,\delta$. The lower bounds on **calls** in [Limit](Limit.md) allow these controls.

The cost being reduced is the coherent phase address. The wave space, phase resolution, arithmetic output, bypass storage and estimation workspace are accounted for separately below. A device whose **only** record is addition modulo one fixed small integer cannot supply this protocol.

## 1. A positive decomposition starting at zero

Fix a tested integer direction $p$ and a unit input component $u$ as in [Register](Register.md). Set $x_a=p\cdot v_a$ and $w_a=u^\mathsf T A_a u\le t_a$. Apply boundary twist $Ntp$ and conjugate by the known multiplication $G_t f(x)=e^{it p\cdot x}f(x)$ on vertices and edge origins. The generator $`H_t=G_t^*D_{Ntp}G_t`$ has incidence rows
$$
 B_a(I-e^{itx_a}T_{v_a}),
$$
with $T_{v_a}$ the ordinary periodic shift. The missing phase of every complete circuit comes from the boundary operation. Rephasing endpoints alone would lose it.

For the uniform vertex launch $\psi_u$ each port in $H_t\psi_u$ has uniform spatial profile and component $(1-e^{itx_a})B_a u$. Define

```math
 q_h=\|H_h\psi_u\|^2/h^2,\qquad
 R_h=(4q_h-q_{2h})/3,\qquad h_k=2\pi\,2^{-k}.
```

Here $R_{h_0}=0$ since every $x_a$ is an integer. For each nonzero $x_a$ its contribution to $R_h$ is $x_a^2 w_a r(hx_a)$, with
$$
 f(y)=2(1-\cos y)/y^2,\qquad f(0)=1,\qquad r(y)=(4f(y)-f(2y))/3.
$$
This bounded even function satisfies $r(y)=1+O(y^4)$ near zero. Thus for $0<\delta\le4$, $|1-r(y)|\le C|y|^\delta$ globally, so $|R_h-u^\mathsf T Q(p)u|\le C h^\delta$ by the supplied moment.

For larger $\delta$ use a fixed extrapolation. Put $m=\max(1,\lceil\delta/2\rceil-1)$ and
$$
 \sum_{j=0}^{m-1}\lambda_j' z^j=\prod_{q=2}^{m}\frac{z-4^q}{1-4^q}.
$$
The combination $\sum_j\lambda_j' r(2^j y)$ has constant term one. Its powers $y^{2q}$ for $2\le q\le m$ cancel by the displayed roots, and the quadratic coefficient was already zero. The next possible exponent is at least $\delta$. On $|y|\ge1$ the combination stays bounded, giving the same global error order. It suffices to estimate the fixed combination $`\sum_j\lambda'_j R_{2^j h_K}`$, using $2^K\asymp\epsilon^{-1/\delta}$ with sufficient slack for bias and $K\ge m$. The empty product gives $R_{h_K}$ alone for $\delta\le4$.

For $z=e^{ihx_a}$ the coefficient of $w_a$ in $q_h-q_{2h}$ is $|1-z|^4/(4h^2)$. Subtracting again and using $|1+z|^2=4-|1-z|^2$ gives
$$
 R_h-R_{2h}
 =\sum_a w_a\frac{4|z-1|^6+|(1+z)(z-1)^3|^2}{48h^2},
 \qquad z=e^{ihx_a}\ \text{in each summand}.
$$
Summing these nonnegative increments over $h=h_1,\ldots,h_K$ gives exactly $R_{h_K}$. The coarser extrapolation terms use prefixes ending at $K-j$, with a fixed bounded sum of absolute extrapolation weights. Both amplitudes before squaring have a third-order zero. This will control errors even for a fourth moment exactly.

## 2. Encoding the increments

Divide the $K$ scales in order into blocks of length $b$, shortening the last block as needed. Each block $I$ has one digit, uniform in a coherent superposition of the nodes

```math
 \mathcal T_I=\bigcup_{k\in I}\{0,h_k,2h_k,3h_k,4h_k\},\qquad
 S_I=|\mathcal T_I|=2|I|+3 .
```

Count nodes before reducing phases modulo $2\pi$. Each finer scale adds just the nodes $h_k,3h_k$. Different address labels may implement the same physical twist. The total parameter $t$ is the sum of digit values. Use the direct-sum generator $H$ with blocks $H_t$ and the product launch $\Psi$ of the uniform digits and $\psi_u$. Its tick is obtained with one coherent twist call and the two known rephasings.

For scale $k\in I$ embed the following coefficient vectors at its five nodes on digit $I$, zero elsewhere.
$$
 \alpha=(-1,3,-3,1,0),\qquad \beta=(-1,2,0,-2,1).
$$
They evaluate $(z-1)^3$ and $(1+z)(z-1)^3$. For $c=\alpha,\beta$ let $P_{kc}$ project onto the normalized vector in this digit and onto the edge sector, acting as identity on other digits. Put $\lambda_\alpha=4$, $\lambda_\beta=1$. The integer-weight observable for one contribution is

```math
 Y_{kc}=S_I\,4^k\lambda_c\|c\|^2 P_{kc}.
```

For fixed other digits of sum $\tau$, taking the inner product with $c$ kills the constant part of the port amplitude. It leaves the indicated polynomial times $`-e^{i\tau x_a}/(\sqrt{S_I}\|c\|)`$ and $B_a u$. Thus
$$
 \frac{1}{48(2\pi)^2}\sum_{k,c}\langle H\Psi,Y_{kc}H\Psi\rangle
 = R_{h_K}.
$$
This is an identity of generator moments. The apparatus uses only ticks.

For the two noncritical rows use **one scale at a time**, retaining only that scale's five-node digit and taking $S_I=5$. The formula for each individual summand still holds, because the other digits contributed a phase of modulus one. For the critical row retain all the digits. Group terms by $c$ and by the position within a block. Each of the at most $2b$ resulting observables $Y$ is a sum of $Y_{kc}$ on distinct digits, with a common edge projection. Its terms commute. One can rotate each tested digit to the corresponding basis, add the indicated integer weights coherently on success and reverse the rotations after copying out the sum. No simultaneous measurement of two incompatible vectors in one digit is needed.

## 3. Why the same readout works on noncommuting waves

Write $\Delta_h f(t)=f(t+h)-f(t)$, $U_t^n=e^{-inH_t}$ and $U=e^{-iH}$. For either vector, conditional on the other digit labels, projection applies one third difference of $U_t^n$ or the sum of two consecutive third differences. Hence

```math
 \|P_{kc} U^n\Psi\|^2
 \le\frac{4}{S_I\|c\|^2}
 \sup_t\|\Delta_{h_k}^3 U_t^n\|^2 .
```

The squared norm uses an average over the other labels. The edge projection is contractive.

Define
$$
 M_h^2=\sum_a t_a\min(64,|h x_a|^6),\qquad
 B_j^2=\sum_a |x_a|^{2j}t_a .
$$
The stacked incidence bound of [Register](Register.md) gives $`\|\Delta_h^3H_t\|\le M_h`$ and $`\|H_t^{(j)}\|\le B_j`$. Only $B_1$ is needed below the fourth moment. Both $B_1,B_2$ are uniformly bounded at and above it.

For $F(A)=e^{-inA}$ expand $F(A+E)$ at the Hermitian matrix $A$ by iterating the propagator difference integral. The linear term has norm at most $`|n|\|E\|`$. The quadratic term is bilinear in two ordered insertions with norm at most $`n^2\|E_1\|\|E_2\|/2`$. The remainder after degree $j=1,2$ is bounded by $`|n|^{j+1}\|E\|^{j+1}/(j+1)!`$, from the ordered integration simplex and unitary final factor. This argument keeps the order of all matrices.

Take $A=H_t$, $E_r=H_{t+rh}-H_t$ for $r=0,1,2,3$. The linear part in the third difference costs at most $|n|M_h$. Since $`\|E_r\|\le rh B_1`$, the degree-one expansion gives

```math
 \|\Delta_h^3 U_t^n\|\le |n|M_h+12n^2 h^2 B_1^2.
```

When $B_2$ is bounded, use degree two. In the quadratic term replace each $E_r$ by $`rh H'_t`$, with replacement error in each argument at most $(rh)^2B_2/2$. The pure quadratic in $r$ cancels. Summing the errors using $\sum_{r=0}^3\binom3r r^3=54$ gives

```math
 \|\Delta_h^3 U_t^n\|
 \le |n|M_h+27 n^2 h^3 B_1B_2+9|n|^3 h^3 B_1^3 .
```

Neither estimate assumes a common eigenbasis. The bounds hold for negative counts as well.

## 4. Calls away from the fourth moment

For $\delta\ne2$ let $a=\min(3,1+\delta/2)-2\ne0$. Then $M_h\le C h^{2+a}$ by the supplied moment. Use the degree-one estimate for $\delta<2$ and the degree-two estimate for $\delta>2$. For one scale and one vector the projected norm bound gives

```math
 \|Y_{kc}U^n\Psi\|\le C(1+|n|)^3 h_k^a.
```

By the interference and Fourier allocation in [Readout](Readout.md), a bound $C(1+|n|)^3 A$ permits estimation of a generator moment to tolerance $\eta$ and failure probability $f$ in $O((A/\eta)\log(2/f))$ calls. In that proof replace the power three in the final summable series by four. The degree-twelve coefficient envelope still suffices. Terms below tolerance may be omitted.

For $a>0$ put $j=k-1$, and for $a<0$ put $j=K-k$. The scale factor $h_k^a$ equals its largest value $A_{\max}$ times $2^{-|a|j}$. Divide both total estimation tolerance and failure probability among the scales with shares proportional to $2^{-|a|j/2}$, splitting equally over the two vectors. The summed cost at fixed total failure is bounded by
$$
 C\frac{A_{\max}}{\epsilon}
 \sum_{j\ge0}(1+j)2^{-|a|j/2}.
$$
Here $A_{\max}=O(1)$ above the fourth moment and $O(2^{K(1-\delta/2)})$ below. Any extrapolation uses the same estimated increments, with tolerances reduced by at most a fixed factor. This yields the first and last rows with a five-node address reused between experiments. The constants depend on the distance of $\delta$ from two.

## 5. Exactly a fourth moment

Use the blocked observables of Section 2. On a joint measurement outcome the largest successful $4^k$ dominates the sum of all smaller ones by geometric growth. Therefore for each group $G$ and its $Y$, in operator order
$$
 Y^2\le C_b\sum_{(k,c)\in G}16^k P_{kc}.
$$
Use Section 3 and the degree-two expansion. The crucial sum is bounded uniformly for every real $x$,
$$
 \sum_{k=1}^K h_k^{-4}\min(64,|h_k x|^6)\le C |x|^4 .
$$
Indeed the terms with $h_k|x|\ge1$ are bounded by $64h_k^{-4}$ and those with $h_k|x|<1$ by $h_k^2|x|^6$. Sum the two geometric series from the dividing scale. Consequently $\sum_k h_k^{-4} M_{h_k}^2\le C B_2^2$. The cubic remainder contributes only $\sum_k h_k^2$ after squaring and weighting. This proves

```math
 \|Y U^n\Psi\|\le C_b(1+|n|)^3
```

without a factor depending on $K$. Applying [Readout](Readout.md) to the at most $2b$ groups with fixed shares gives $O_b(1/\epsilon)$ calls. The fixed list of input directions and polarizations and the reconstruction errors are unchanged throughout.

## 6. What the phase saving costs

The critical address has dimension $D_{\rm addr}\le(2b+3)^{\lceil K/b\rceil}$. Here $2^K=O(\epsilon^{-1/2})$. Choose a fixed $b$ with $\log_2(2b+3)/b<\nu$. Even storing **two** such addresses costs dimension $D_{\rm addr}^2=O_\nu(\epsilon^{-\nu})$. Off criticality two five-node addresses are still constant. A growing $b$ is not used to claim a constant critical address.

The all-zero address with a uniform vertex state is stationary. A second wave space with this address permits the controlled bypass of [Readout](Readout.md) by swapping the entire wave and address on the idle branch. Reversing the sign of the edge sector conjugates the tick to its inverse. This requires coherent orientation of phases, known spatial and sector labels, control of the address and a second copy of the wave **space**. Its dimension depends on the number of ports. No second unknown device is required.

All programmed parameters are dyadic turns with denominator dividing $2^K$. A small list can contain phases of very high order. Each digit can directly contribute its chosen phase for every physical crossing, with the product implementing their sum. This assumes the oracle supports these selected characters of the winding, with their multiplicities. It need not store every possible sum in a separate array. If a physical interface first builds a full counter modulo $2^K$ or a binary phase-value register, that space is an additional charge. With only one fixed small modulus the invisible link of [Limit](Limit.md) still defeats the experiment.

The integer output of a group is at most $C_b4^K$ and may use $O_b(K)$ qubits for coherent arithmetic, in addition to the estimation workspace and classical control precision. The dimension claim applies only to the simultaneous spatial phase addresses. Tick counts use the ideal known-control convention of [Readout](Readout.md). Noise, finite precision and implementation time have no uniform bound here.

**Synthetic check.** At seven scales the separate five-node tests and three different blockings all gave $R_{h_7}=0.7108438249$ for a target $0.7108445140$. [The transcript](digits.txt) records the finite-room gauge checks, extrapolation through $\delta=8.25$, 144 noncommuting propagator tests and a 64-scale fourth-moment calculation. These checks cover the identities and norm estimates. They do not run the full mean estimator or test a physical apparatus.
