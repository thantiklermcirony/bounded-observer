# Can an observer count contacts without a calibrated clock?

**Daniel John Murray · Bounded Observer R402 · 30 December 2026 · Written proof**

[The switch](Cause.md) · [Test code](paths.py) · [Results](paths.txt)

A reader prepares one local question. Another station either disturbs its part of the world or leaves it alone. The first reader asks its question again. Between these events, each station can rotate its own system and later undo the rotation. **No station has to reverse the dynamics.**

With this access, the response determines the shortest number of interaction steps between the two stations, even if every unassisted attempt to transmit a message fails. The observers need to repeat short waits. They need no numerical value for a wait, rate calibration between stations, map of the network or common spatial axes. The same test gives a consistency condition around loops and counts the strengths of all shortest routes, with an overlap correction when interactions involve more than two parts.

## 1. What is assumed

Take a finite tensor product of known parts of dimensions $d_i\ge2$. Each experiment starts from a fresh preparation. The generator $H$ is finite, Hermitian and fixed, with $\hbar=1$. In the real space of Hermitian matrices use $\langle X,Y\rangle=\mathrm{Tr}(XY)/D$, where $D$ is the total dimension. Operators with exact support $S$ are linear combinations of products of traceless local factors on $S$ and identities elsewhere. Write $P_S$ for this orthogonal projection on operator space. Set
$$
 H_T=P_T H,\quad w_T=\langle H_T,H_T\rangle,\qquad
 n_S=\prod_{i\in S}(d_i^2-1),\qquad
 \lambda_S=2\left(1-\frac{(-1)^{|S|}}{n_S}\right).
$$
Use subscripts $b$ for singletons. Only supports $T$ of size at least two with $w_T>0$ are called contacts. Join any two parts in the same contact. Distance $d$ counts edges in this graph. No Euclidean position is assigned.

A trial run by $b$ uses a finite number of equal short waits of duration $t$. A local setting can give any unknown positive duration tending to zero. Repeatability, scheduling the local interventions at the specified boundaries and approaching zero on the actual time axis are resources. Later we allow independent random wait errors. Different readers may have different clocks. Local rotations are ideal, instantaneous, precisely inverted on request and drawn independently of the dynamics and preparations. The protocol uses access to **every part** for the random rotations. It cannot determine the internal length of a completely inaccessible route.

## 2. A forward experiment

Let $\mathcal U_t X=e^{-itH}X e^{itH}$, and let $\mathcal D_a$ completely depolarize part $a$, leaving the rest untouched. This is an average over random local unitary conjugations. Compute the signed difference between skipping and performing that operation. In the calculation this inserts $J_a=I-\mathcal D_a$, the projector onto supports containing $a$.

1. Choose $Q$ uniformly from an orthonormal traceless Hermitian basis on $b$. Launch $(I+xQ/\sqrt{d_b})/D$ with a fair random sign $x$. This requires only a local preparation on an otherwise maximally mixed system.
2. Wait $N$ times. Between waits apply independent conjugations $R_1,\ldots,R_{N-1}$. Each is a product of independent uniform local unitary conjugations. The forward map is $M_N(t)=\mathcal U_t R_{N-1}\mathcal U_t\cdots R_1\mathcal U_t$.
3. At the middle, skip or depolarize $a$. Then repeat the waits with inverse rotations in reverse order. The resulting second leg is $M_N(-t)^\dagger$, since taking the adjoint changes the sign of the formal negative waits. All physical waits are forward.
4. At $b$ record a binary result with mean observable $Q/\sqrt{d_b}$, multiply it by $d_b x$ and subtract the depolarized mean from the skipped mean. Both launch and readout are valid since $`\|Q\|_{\rm op}\le\sqrt{d_b}`$.

For $a\ne b$, the resulting expectation and the zero-wait convention are
$$
 F_N=\mathbb E\langle M_N(-t)Q,J_a M_N(t)Q\rangle,\qquad F_0=0.
$$
Only two local binary records at $b$ are needed in addition to the setting choices. The rotations require memory or a reversible schedule. The middle operation is an intervention. This comparison presumes that changing it does not change the rest of the apparatus by any other channel.

For a local reference use the same $N=1$ experiment with the middle disturbance applied to **every part except $b$**. Take the negative of its signed difference. Denote this $c_b$. One-body terms do not contribute to its leading coefficient. The sign is important because both legs run forward.

## 3. Distance and relative clocks

Put $s_b=\sum_{T\ni b,\ |T|\ge2}w_T$ and $r_b=\lambda_b s_b$. Then $c_b=r_b t^2+O(t^4)$. If $s_b=0$ the reader is isolated and the reference vanishes identically. Otherwise, for $k=1,\ldots,d$ calculate
$$
 L_k(b,a)=\lim_{t\to0}
 \frac{\sum_{N=0}^k(-1)^N\binom{k}{N}F_N}{c_b^k}.
$$
The limit uses only runs at settings approaching zero. It does not divide by a duration. All $`k<d`$ give zero. At finite distance $d$,
$$
 \boxed{L_d(b,a)=
 \frac{\lambda_b}{r_b^d}
 \sum_{T_1,\ldots,T_d}
 \left(\prod_{\ell=1}^d w_{T_\ell}\right)
 \left(\prod_{\ell=1}^{d-1}\lambda_{T_\ell\cap T_{\ell+1}}\right)>0 .}
$$
Sum over shortest **sequences of contacts** from $b$ to $a$. The first contains $b$, consecutive contacts intersect, and the last contains $a$. An intersection of two sites counts once with the factor for the whole intersection. Distinct vertex paths through that same intersection need not be independent contributions. Disconnected endpoints give zero at every order. With $m$ sites the search can stop at $m-1$.

Reversing a shortest sequence leaves its summand unchanged. Consequently
$$
 \left(\frac{\lambda_a L_d(b,a)}{\lambda_b L_d(a,b)}\right)^{1/d}
 =\frac{r_a}{r_b}.
$$
These ratios must multiply to one around every closed route, even if the local duration settings are unrelated. For small observed references $c_i,c_j$ from two different local settings, the corresponding duration ratio is asymptotically $\sqrt{c_i r_j/(c_j r_i)}$. This calibrates relative short durations given reproducible motion, not clock origins or an absolute unit. For random waits it calibrates ratios of mean durations under section 6.

**Optional support test.** At $N=1$ replace $J_a$ by $`\prod_{i\in S\setminus\{b\}}J_i`$ for $b\in S$, $|S|\ge2$. The product is implemented by signed inclusion and exclusion of middle disturbances. The negative of the resulting mean divided by $c_b$ tends to $\sum_{T\supseteq S}w_T/s_b$. Descending subtraction recovers every contact weight in units of the local total. The reciprocal ratios align these totals on each connected component. No inference of interaction signs or spatial embedding follows.

## 4. Why random rotations uncover a silent route

Use orthonormal product operator bases, with the identity first on each part. Let $U_{RS}(t)$ be the matrix from support $S$ to support $R$ of $\mathcal U_t$. Define the real table
$$
 K_{RS}(t)=\frac{\mathrm{Tr}[U_{RS}(-t)^T U_{RS}(t)]}{n_S}.
$$
Its entries can have either sign. If $v_a$ is the indicator column of supports containing $a$ and $e_b$ the column selecting the singleton, then

```math
 F_N=v_a^T K(t)^N e_b,\qquad
 c_b=-\sum_{R\ne\{b\}}K_{R,\{b\}}(t).
```

The empty support never mixes with any other.

Here is the averaging argument. For operator coordinate columns $X,Y$, the average of $RXY^TR^T$ over independent local rotations is block scalar, with block $S$ equal to $\langle P_S X,P_S Y\rangle I_S/n_S$. Indeed each local traceless space is irreducible even after complexification. Any nonzero invariant subspace of traceless matrices contains an off-diagonal matrix unit by averaging over diagonal phases, after a two-coordinate change of basis if the starting matrix is diagonal. Permutations and two-coordinate rotations then span all off-diagonal units and diagonal differences. Thus maps commuting with local conjugation are scalar on the traceless space and on the identity separately. Applying this argument one site at a time gives the block form, and traces give the coefficients. It suffices to match these second moments. Finite weighted ensembles exist since the group is compact and its second moments lie in the convex hull of a finite-dimensional compact set.

The random choice of $Q$ starts the cross moment in $P_b/n_b$. Each wait acts on the two columns by $\mathcal U_{-t},\mathcal U_t$ respectively. Tracing the resulting blocks gives the table $K$, and each shared rotation puts them back in block scalar form. The final inner product needs only the traces. The numerator at order $k$ is therefore $v_a^T(I-K)^k e_b$. This finite difference is what removes contributions from many successive commutators inside a single wait.

## 5. Why the overlap has this particular weight

Let $\mathcal L X=-i[H,X]$. Since $K$ is even and $K(0)=I$,

```math
 I-K=t^2 G+O(t^4),\qquad
 G_{RS}=\frac{\|P_R\mathcal L P_S\|_{\rm F}^2}{n_S}\quad(R\ne S).
```

The norm here is the Frobenius norm of a map on operator space. The diagonal of $G$ will not matter for a shortest route.

The squared block norm is an invariant quadratic form in $H$ under independent local changes of basis. By the same block scalar argument, contributions from different supports $T$ add without interference. For one such support and an input on $S$, a nonzero commutator requires $S\cap T\ne\emptyset$. Its output support $R$ is contained in $S\cup T$ and includes the entire symmetric difference. In particular **every new site of $T$ is present**.

For a fixed $T$ adding at least one new site, sum the contributions over $R$. The result is exactly $\lambda_{S\cap T}w_T$. To see this, average $`\|[H_T,Q]\|_2^2`$ over the orthonormal basis of $S$, where the norm uses normalized trace. At one occupied site the mean of $Q X Q$ over traceless basis elements is
$$
 \frac{d_i\mathrm{Tr}(X) I-X}{d_i^2-1}.
$$
Summing over the full basis gives the first numerator term by completeness of matrix entries. Removing the identity gives the subtraction. Thus the mean of $Q^2$ is identity and a traceless factor gets multiplier $-1/(d_i^2-1)$. Expanding the commutator square now gives the claimed overlap factor. At $`S=\{b\}`$ this proves the clock and optional support identities.

A sequence of $k$ nonzero blocks starting at $b$ can only reach sites within distance $k$. Indeed a diagonal step adds no site, and every off-diagonal step uses a contact meeting the old support or a term adding nothing. At exactly distance $d$, every step of a contributing sequence must advance one level. Tracing back the origins of the reached sites gives a shortest contact sequence, with no diagonal steps. Nonconsecutive contacts of a shortest sequence are disjoint, since an intersection would give a shortcut. The initial site occurs only in the first contact. Hence just before each further step the current support intersects the next contact in **exactly** its overlap with the preceding one. Those sites were newly reached on the preceding step and cannot have been dropped yet. Whatever happens to the older sites has no effect on the next summed weight. Every final branch contains $a$. Summing the block weights backwards gives the displayed product, strictly positive because every nonempty overlap has positive $\lambda$. This proves the distance result.

## 6. Imperfect clocks and the limits of the test

If every physical wait in a run is independently drawn from a common nonnegative law with mean $u\to0$ and second moment $O(u^2)$, use the same law for all lengths and controls in that setting. The two formal legs are now independent in their delays. In $K$ replace each block by its expectation before multiplying. Since
$`\|\mathcal U_t-I-t\mathcal L\|\le t^2\|\mathcal L\|^2/2`$,
the off-diagonal coefficients of $I-K$ are still $u^2G_{RS}+O(u^3)$. Its diagonal is $O(u^2)$ by skew symmetry of $\mathcal L$. The shortest sequences and clock normalization are unchanged. Delays correlated across the two legs or depending on the intervention need separate treatment.

For deterministic $t$ a quantitative bound can be given **if** a prior scale restriction is available. Write $W$ for the energy width, $B=W^2/r_b$, $\mu=2B(Wt)^2/3<1$. With the maximum absolute column sum norm,

```math
 \|I-K\|_1\le2W^2 t^2,\qquad
 \|(I-K)/t^2-G\|_1\le2 W^4t^2/3 .
```

Indeed the absolute column sum of derivative $j$ is at most $(2W)^j$. Differentiate each cross product, sum absolute values over output blocks by Cauchy–Schwarz, and use $`\|\mathcal L\|\le W`$ on operator space. Evenness and Taylor's theorem give the bounds. In particular $|c_b/t^2-r_b|\le\mu r_b$. Subtracting the two normalized matrices and telescoping powers bounds the discrepancy between the finite ratio and $v_a^T(G/r_b)^k e_b$ by
$$
 k\left(\frac{2B}{1-\mu}\right)^{k-1}
 \frac{\mu(1+2B)}{1-\mu}.
$$
This controls the time-window error only. Each individual skip or disturb score lies in $[-d_b,d_b]$. If the individual means have absolute error at most $\delta$, the numerator uncertainty is at most $2^{k+1}\delta$ and the reference uncertainty is at most $2\delta$. Division is unreliable if the reference is near its error floor. No finite precision claim of exact absence of arbitrarily weak links is made.

## 7. The switch and a contact through two shared sites

In [the switch](Cause.md) denote the coupling called $b$ there by $g$, and the readers by $A,B$. The hidden qubit is $M$. In the dimensionless generator the contact weights are $w_{AM}=8g^2/3$ and $w_{BM}=2g^2/3$. The local factors are $\lambda_A=\lambda_B=9/4$ and $\lambda_M=8/3$. The two-step limits with $B$ and $A$ respectively as reader are
$$
 L_2(B,A)=128/27,\qquad L_2(A,B)=8/27.
$$
The ratio recovers $r_A/r_B=4$. The two contact terms commute, so without rotation the two-step nested commutator cannot link the readers. The test here requires an additional control on the intermediary. If it is truly inaccessible, these predictions cannot be checked by this procedure. The intervention changes the motion being probed.

For four qubits with only contacts $123$ and $234$ of unit weight, the shared pair contributes $\lambda_{23}=16/9$. Thus $L_2(1,4)=2/3$. Counting two independent single-site routes would instead give two. For comparison take the chain $12,23,34$ of unit weights. Its first nonzero limit is $L_3(1,4)=1$. The [script](paths.py) checks these examples including commuting contacts, arbitrary rotations in a direct pulse calculation, and additional mixed supports. These are synthetic tests.

### Context

Averaging operator spreading over random circuits has precedents in [Nahum, Vijay and Haah](https://arxiv.org/abs/1705.08975). Local random changes of basis and reduced evolution tables appear in [Kuo, Akhtar, Arovas and You](https://arxiv.org/abs/1910.11351). The table used here is a signed cross product for forward experiments. It is not in general a probability transition matrix. No priority claim is made.

Within this programme [R366](../Draft-R366/Access.md) used static marked fields for two-body qubit interactions. [R388](../Draft-R388/Contacts.md) recovered support weights using two copies and exchanges. [R391](../Draft-R391/Parts.md) used filtered returns and [R399](../Draft-R399/Paths.md) examined paths between alternative labels. Here the sites coexist, the interaction order is unrestricted, only one physical copy is needed, and the observed clock normalizes the shortest-route coefficient. As [R366](../Draft-R366/Access.md) illustrates, even complete end records may fail to determine how many hidden factors a path uses when the interior rotations are unavailable.
