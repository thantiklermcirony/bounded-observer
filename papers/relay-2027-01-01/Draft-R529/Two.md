# A different six-edge test needs only two readers

**Daniel John Murray · Bounded Observer R529 · Draft for review**  
[Matrix and design checks](two.py) · [Transcript](two.txt)

The six-site protocol preserves the same pairwise chained score on both branches. If we can change **which answers earn a win** on the first branch, two isolated readers suffice. All six input pairs keep exactly the same distribution on both branches. The record bounds become linear in the score shortfall. This is a change of experiment. No reduction of the original partner-averaging scheme is asserted.

## 1. Rules and results

A hidden bit $F$ is one with probability $b$ and zero with probability $a=1-b$. Supply two isolated readers with an arbitrary joint finite quantum state conditional on $F$, including all control information. Both branches may contain arbitrary entanglement. No signal split or separability assumption is required. Choose $i$ uniformly among three indices and $h$ uniformly in $`\{0,1\}`$ independently of everything prepared. Give Alice question $i$ and Bob question $i+h$ modulo three. Each reports one sign with no communication, fixed local instruments for each question and no discarded attempts.

**Win if the product of their answers is $(-1)^{Fh}$.** The diagonal questions always ask for agreement. The other three ask for agreement on branch zero and disagreement on branch one. Neither reader receives $h$ or a separate announcement of the scoring rule. Let $A_i,B_i$ be the binary observables and define population scores

$$
Y_0=\sum_i\langle A_i(B_i+B_{i+1})\rangle_0,\qquad
Y_1=\sum_i\langle A_i(B_i-B_{i+1})\rangle_1.
$$

Indices are cyclic throughout. Write $Y=aY_0+bY_1=12\Pr(\mathrm{win})-6$, $`J=6a+3\sqrt3\, b`$ and $\Delta=J-Y$. Let $e_A,e_B$ be the minimum errors for guessing the bit from each laboratory alone before its question. For either prior,

$$
\boxed{\Delta\ge\gamma\max(e_A,e_B),\qquad
\Delta\ge\frac32(e_A+e_B),\qquad
\gamma=6+3\sqrt3-6\sqrt2=2.710871\ldots}
$$

Both constants are sharp separately, with individual sharpness for every feasible error at every prior. Near the optimum these are upper bounds on the **best achievable** errors, with no claim that the instruments actually perform a readout. At exact saturation and positive priors, both laboratories have orthogonal supports for zero and one, so both can recover the bit without disturbing either conditional joint state.

For a fair bit the win ceilings are

| Condition | Maximum $Y$ | Win rate |
|---|---:|---:|
| Both local states identical across branches | $(3+3\sqrt3)/2$ | 84.1506% |
| At least one local state identical across branches | $3\sqrt2$ | 85.3553% |
| Classical local strategies even with the label | $5$ | 91.6667% |
| Unrestricted finite quantum strategies | $(6+3\sqrt3)/2$ | 96.6506% |

The first two rows allow shared entanglement. A classical reader with the bit can exceed the blind quantum ceiling. Thus a record and a nonclassical response are distinct inferences.

## 2. One local spectral test, two opposite demands

Use a common local reflection dilation. For a Hermitian contraction $M$ the two block rows are $(M,\sqrt{I-M^2})$ and $(\sqrt{I-M^2},-M)$ with the same fresh initial ancilla for all questions. The original state embeds isometrically, preserving the guessing problem.

On Bob's side put $T=\sum_i B_i$, $R=T^2/9$, $d=\sqrt{3(I-R)}$. Then $0\le R\le I$ and $0\le d\le\sqrt3 I$. Each opposite-side sign commutes with the difference or sum it multiplies. Thus $A_i(B_i\pm B_{i+1})\le |B_i\pm B_{i+1}|$. For three positive operators $X_i$ with mean $C$, expansion gives $C^2\le\sum_i X_i^2/3$. Consequently $C\le(\sum_i X_i^2/3)^{1/2}$. To see the last step, for positive $C,D$ with $C^2\le D^2$, an eigenvector of $C-D$ with positive eigenvalue $\lambda$ would have $\langle C^2-D^2\rangle=\lambda^2+2\lambda\langle D\rangle>0$.

The sums of the three squared differences and three squared sums are respectively $9I-T^2$ and $3I+T^2$. Therefore

$$
Y_0\le3\langle\sqrt{4I-d^2}\rangle_0,\qquad
Y_1\le3\langle d\rangle_1 .
$$

The same proof groups the terms by Bob's input to give a test at Alice's site. No commutativity of the three questions within a laboratory was used. The number three counts settings, with no physical coordinate space specified.

For eigenvalue $u$ of $d$, write $q_j(u)$ for its probability on branch $j$. Both scalar losses below are nonnegative on $[0,\sqrt3]$. Hence

```math
\begin{aligned}
\Delta
&\ge 3\sum_u\{a q_0(u)(2-\sqrt{4-u^2})+b q_1(u)(\sqrt3-u)\}\\
&\ge\gamma\sum_u\min(aq_0(u),bq_1(u))\ge\gamma e_B .
\end{aligned}
```

Here $u+\sqrt{4-u^2}\le2\sqrt2$. The sum of the minima is the error of the best classical decision after measuring $d$. This provides an explicit local measurement, including at the maximum where $d=0$ on branch zero and $d=\sqrt3$ on branch one.

## 3. Exact blind ceiling and attainment

When Bob is blind, both laws $q_j$ coincide. The exact ceiling is

```math
\max_{0\le u\le\sqrt3}3(a\sqrt{4-u^2}+bu)
=\begin{cases}6\sqrt{a^2+b^2},& b\le\sqrt3 a,\\
3a+3\sqrt3 b,& b\ge\sqrt3 a.\end{cases}
```

For each $u$ choose three unit vectors with all pair distances $u$. For instance take a planar trine of radius $u/\sqrt3$ at common height $\sqrt{1-u^2/3}$. Use their Pauli spin observables at Bob and a shared Bell pair on both branches. Give Alice the branch and have her align to the transposes of the three normalized sums or differences as appropriate. Terms with zero length allow arbitrary replies. The Bell correlation on each term equals its norm by the trace identity. Bob's marginal is always maximally mixed. This realizes the displayed envelope. The construction uses a three-coordinate representation of qubit operators, without assuming any spatial orientation for the laboratories.

For prescribed $0\le e\le\min(a,b)$, use an ambiguous label on each branch of unconditional mass $e$, with $u=\sqrt2$, and reveal the branch to both on the remaining mass. Alice always knows the branch. On the revealed sectors use the conditional optimum, all positive signs on branch zero and the trine strategy at $u=\sqrt3$ on branch one. Bob's error is exactly $e$ and $\Delta=\gamma e$. Exchange the roles for the other reader.

## 4. Both readable together

A second inequality sharpens the simultaneous conclusion. On a purification of either branch form two triples of vectors $`U=(A_i\psi)_i`$ and $`V=(B_i\psi)_i`$. Write $P$ for projection to the constant triple, $Q=I-P$ and $S$ for cyclic shift of the question indices. For $I+S$ the norms on the constant and zero-sum subspaces are respectively 2 and 1. For $I-S$ they are 0 and $\sqrt3$. This follows from $I+S+S^2=3P$. The squared lengths of $PU,QU$ are $3\langle R_A\rangle$ and $3\langle I-R_A\rangle$, with $R_A=(\sum A_i)^2/9$. Use the same definitions for Bob.

Bound each projected inner product by the appropriate norm times half the sum of the two squared lengths. This gives

$$
6-Y_0\ge\frac32\sum_{j=A,B}\langle I-R_j\rangle_0,\qquad
3\sqrt3-Y_1\ge\frac{3\sqrt3}2\sum_{j=A,B}\langle R_j\rangle_1 .
$$

Using the effect $R_j$ to guess zero and its complement to guess one proves the second claimed bound. The dilated effect can always be compressed to a physical effect on the original system.

For equality at a fair prior let both use the same real trine on the $XZ$ great circle, up to a common relative rotation of the two frames. On branch zero use a Bell state with a local qubit rotation aligning the three Alice directions to the three normalized Bob sums. On branch one rotate the source instead to align them to the three normalized differences. Both lists are trines obtained by a common rotation within each list. One may use a real qubit rotation by half the desired planar angle. All local states remain maximally mixed. The scores are 3 and $3\sqrt3$, giving $\Delta=3/2$ and $e_A=e_B=1/2$. Mixing disjoint labelled sectors as in section 3 gives equality for any equal feasible errors.

Finally, the classical local maximum of the branch-one expression is four by the inconsistent product of the six prescribed signs, attainable by failing just one edge. Its quantum bound and equality strategies are instances of the [chained Bell inequality](https://arxiv.org/abs/1511.09220). The new calculation uses a second rule on the very same questions. This is a mathematical proposal without a priority claim or experimental verification.

## 5. Smallest useful comparison

For a fair independently prepared bit, the largest single-round success probability if either entire laboratory is blind is $1/2+\sqrt2/4$. Ideal two-record performance gives $1/2+(6+3\sqrt3)/24$. A fixed experiment with **90 or more wins in 96 independent rounds** rejects the former null at size 0.009127 or less and has ideal power 0.95734. A different design, **329 or more wins in 346 rounds**, rejects the classical ceiling at size 0.009784 or less and has power 0.95438. Preselect a design before collecting outcomes. The second, higher null also covers all blind quantum strategies in the stated model. All these estimates assume complete retention, audited settings and isolation, trusted prior fairness and independent identical trials. The [code](two.py) calculates these prospective rates. No observations were collected.

For an internal reference a third isolated site may instead answer a question chosen before the six-edge inputs, without disclosing its result. In that case use the actual branch probabilities and account for their uncertainty. For each index of the shared question menu the two response sites already provide the two distinct remote representatives required for the commutation argument. If either output is constant, predicting it proves nothing about richness. The sharp record score guarantees alone give no information about independence of different bits.

There is an even simpler two-input variant with indices modulo two. Branch one then asks the two local sign lists to alternate. All responses are classically attainable, including the branch-one maximum of four. For a fair source the one-blind ceiling is $2\sqrt2$ on this four-edge sum by the same sum-versus-difference bound. Hence three sites including a reference suffice for a pure record test even without requiring Bell-pair response resources. The three-input cyclic test retains a genuine gap between the local and quantum branch-one ceilings. No minimality among all possible games is claimed.

## 6. No late signal

As in the six-site calculation, suppose an independent uniform $n$-bit word is prepared before an index is chosen, and the selected word bit is the hidden label. No history-dependent resource or shared entanglement can be supplied later. At exact saturation for every index, either response site needs local dimension at least $2^{n+1}-1$, and the minimum mutual information between the two is $n+2(1-2^{-n})$ bits. Distinct words have orthogonal supports. Every nonzero word has a one index whose branch-one score is maximal individually. It therefore needs local rank at least two, and contains an extractable Bell pair by [chained self-testing, Theorem 3](https://arxiv.org/pdf/1511.09220#page=9). Its mutual information is at least two bits. Summing the ranks and averaging the conditional mutual informations with the additional entropy of the common word proves both bounds. Attain them with one joint product line at the zero word and one two-dimensional block per side sharing a Bell pair at each nonzero word. Ignore the block contents and return a fixed positive answer on branch zero.

For an internal third reference, successful transferable signs commute on support and hence label the components by a common word. If that word is independently verified to be uniform, the third site additionally needs at least $2^n$ local dimensions. Dephasing its orthogonal labels does not change the two-site reduced state. Total correlation across all three sites is at least $2n+2(1-2^{-n})$, by data processing under local dephasing and the two-site bound just proved. A classical copy at the reference attains equality. More generally if only $N$ words have positive probability, $p_0$ is the probability of the all-zero word and $H$ is their actual entropy, replace the two response dimensions by $`2N-\mathbf1_{\{p_0>0\}}`$, the reference dimension by $N$, and the correlation bounds by $H+2(1-p_0)$ and $2H+2(1-p_0)$ respectively. Dimension counts are for one query per freshly prepared archive.

The [unknown prior test](Unknown.md) gives a finite design when the branch frequencies are themselves untrusted. The reference extension assumes one common input state across question indices, no communication and local instruments. Its role is to reduce assumptions about what is stored, with quantum composition and isolation still supplied. The local records can differ in physical format. The result gives neither their age nor a mechanism that generated them.
