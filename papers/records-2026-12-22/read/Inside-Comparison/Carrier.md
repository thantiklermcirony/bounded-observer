[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Comparison/Carrier.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A blank and two arms made from neutral pairs

[Three-block algebra](../../collection/Inside-Comparison/Arms.lean) · [Source identity](../Inside-Cycles/Probe.md) · [Circuit check](../../collection/Inside-Comparison/carrier.py) · [Numerical results](../../collection/Inside-Comparison/carrier.txt)

**Four pairs suffice for the apparatus.** A difference of two ordinary swaps opens one arm. A second difference opens the other. Both sources stay unchanged at every instant. The apparatus can start in four matched singlets, with no selection or adjustment before the interaction. Two final exchange tests on each side distinguish the direction of a response and the runs that gave no comparison.

Four is minimal for an exact three-state comparator with both arm operators built from permutations on the carrier side. A six-pair design below offers simpler final measurements. These are finite quantum models. The simultaneous products of interactions and the invariant measurements are physical inputs.

## 1. Two independent sources

Each source has two carriers and two conjugates in an arbitrary globally neutral state. Give the sources dimensions $n,m\ge2$ and the apparatus dimension $d\ge2$, with independent unitary frames. For either source use the operator

$$
G=S(P+Q-I),
$$

where $S$ exchanges the two carriers and $P,Q$ test their singlets with one common conjugate. The other conjugate is untouched. The [four-mode identity](../../collection/Inside-Cycles/Cycle.lean#L45) gives $G_n=I/n$ and $G_m=I/m$ on the respective neutral spaces. This holds on superpositions and with arbitrary inaccessible spectator correlations. It requires neutrality separately on each source.

Let $L,R$ be Hermitian links on the apparatus. Take one time-independent Hamiltonian, with identity factors suppressed and $\hbar=1$,

$$
H=g(G_n L+G_m R).
$$

The same energy scale $g$ multiplies both links. Each source term acts on at most three factors. Each apparatus link below is a linear combination of two-factor swaps. Since $S$ commutes with $P+Q$, one may expand $G$ into Hermitian anticommutators. Every Hamiltonian summand then touches at most **five** elementary factors. This support count concerns the Hamiltonian during the comparison. It assumes the product interactions exist and says nothing about the number of pulses required to synthesize them on a given device.

For a blank $|0\rangle$ and orthogonal arms $|l\rangle,|r\rangle$ we want $L$ to interchange $0,l$ and annihilate $r$, and $R$ to interchange $0,r$ and annihilate $l$. The effective matrix in this order is

```math
g\begin{pmatrix}0&1/n&1/m\\1/n&0&0\\1/m&0&0\end{pmatrix}.
```

This is the equal-link, zero-onsite case of [Compare.gen](../../collection/Inside-Comparison/Arms.lean). Put $u=1/n$, $v=1/m$, $\rho=\sqrt{u^2+v^2}$ and $\theta=gt\rho$. The state from a blank is

```math
\cos\theta\,|0\rangle-i\sin\theta\,\frac{u|l\rangle+v|r\rangle}{\rho}.
```

The arm probabilities are $`p_l=\sin^2\theta\,u^2/\rho^2`$ and $`p_r=\sin^2\theta\,v^2/\rho^2`$. Conditional on an arm report, the left probability is $m^2/(n^2+m^2)$, independent of time. An unknown sampling law changes only the report yield as long as both arms share the exposure. At zero yield there is no inference. An unknown relative gain changes the ratio to $(g_l m/g_r n)^2$ and can imitate a different pair of dimensions.

## 2. Four pairs with a direct exchange readout

Prepare four singlets, each connecting a carrier to its own conjugate. Write $T_{ij}$ for swapping carriers $i,j$. The three double swaps

$$
A=T_{12}T_{34},\qquad B=T_{13}T_{24},\qquad C=T_{14}T_{23}
$$

commute, square to identity and satisfy $AB=C$. There are four joint labels. Define their projectors by

```math
P_*=(I+A+B+C)/4,\quad
P_0=(I+A)/2-P_*,\quad P_l=(I+B)/2-P_*,\quad P_r=(I+C)/2-P_*.
```

| Label | $A$ | $B$ | $C$ |
|---|---:|---:|---:|
| Inactive $`*`$ | + | + | + |
| Blank $0$ | + | − | − |
| Left $l$ | − | + | − |
| Right $r$ | − | − | + |

Only two product signs are needed. These are **coherent tests of double swaps**. Reading the four individual swaps in sequence would generally disturb the other product sign. A controlled product can be implemented by the two controlled swaps with a shared control, followed by a single read of that control. Such control is an additional readout assumption.

Use the links

$$
\boxed{L=(T_{14}-T_{23})/2,\qquad R=(T_{13}-T_{24})/2 .}
$$

Indeed $L=T_{14}(I-C)/2$. Conjugation by $T_{14}$ interchanges $A,B$ and leaves $C$ fixed. Thus $L$ is an isometry between the blank and left spaces, zero on the other two, with $L^2=P_0+P_l$. In the same way $R=T_{13}(I-B)/2$ interchanges blank and right, with $R^2=P_0+P_r$. For every unit vector $z$ in the blank space the three vectors $z,Lz,Rz$ give exactly the desired three-state system. The whole active space splits into these mutually orthogonal copies. This also holds after tensoring with the conjugates. The inactive space is annihilated by both links.

### Preparation with an explicit failure flag

In a fixed basis the initial matrix between carriers and conjugates is $I/\sqrt{d^4}$. Each double swap has trace $d^2$. Hence the three active projectors have common rank $(d^4-d^2)/4$ and probability

$$
h=\frac{1-d^{-2}}4
$$

each. The inactive probability is $1-3h=(1+3/d^2)/4$. Measure the initial joint label. If it is left, apply $T_{14}$. If it is right, apply $T_{13}$. Both give a blank. A blank needs no action. Keep the inactive branch as a preparation failure. The total blank yield is $3h$ and the unconditional left and right probabilities per fresh apparatus are $3h p_l,3h p_r$. Retaining or resetting the classical preparation label is a separate memory cost.

### No selection before the comparison

There is an alternative which needs only the initial singlets and final sign tests. Leave the conjugates untouched during the evolution. At the end read the joint label on the carriers and the corresponding label on their conjugates. The latter stores the starting label. In fact for carrier evolution $W$, the joint weight of final $j$ and initial $i$ is

```math
\Pr(j,\bar i)=\|P_j W P_i\|_{\mathrm F}^2/d^4 .
```

Right multiplication implements the conjugate-side projection because the projectors are real symmetric. For active labels this is $h$ times the corresponding three-state transition probability. The inactive weight stays at $`(*,\bar *)`$. The three-state generator is real symmetric so its propagator is symmetric. Count an unordered blank–left pair in either direction as left and an unordered blank–right pair as right. Every other event gives no report. This yields

$$
\boxed{\Pr(l)=2h p_l,\qquad \Pr(r)=2h p_r,\qquad
\Pr(\text{no report})=1-2h\sin^2\theta.}
$$

The reversed transitions are useful because this particular static generator is reciprocal. [The general blank-input theorem](../../collection/Inside-Comparison/Arms.lean) alone does not license counting reversed transitions for other devices. The raw construction implements the same conditional comparison with a different yield. It does not prepare a blank on every trajectory.

### Interference without a preselected blank

Ordinary label measurements erase the relative phase of the two arms. For the destructive-interference test, **change the measurement basis before reading either side**. Use the two arm projectors

$$
P_\pm=\frac{P_l+P_r\pm(LR+RL)}{2}.
$$

They resolve the symmetric and antisymmetric combinations of $Lz,Rz$ with the same orientation for every blank vector $z$. One implementation applies the real rotation
$O=\exp[\pi(LR-RL)/4]$ and then reads the original double-swap signs. It has $O^\top P_l O=P_+$ and $O^\top P_r O=P_-$. It leaves the blank and inactive sectors fixed. The extra Hermitian generator $i[L,R]$ uses at most three carrier factors per term, since disjoint swaps commute.

In the unfiltered design apply the **same** rotation on the carriers and their conjugates before the two label measurements. The matrix of amplitudes becomes $OWO^\top/\sqrt{d^4}$. It remains symmetric, so both directions of each blank–arm transition can still be counted. For the two unordered outcomes the weights are

```math
\Pr(\pm)=2h\sin^2\theta\,\frac{(u\pm v)^2}{2(u^2+v^2)} .
```

Their sum is unchanged. The minus port is exactly dark at equal dimensions and equal gains. An oriented blank requires the rotation on the final carrier side alone. Rotating only one side in the unfiltered experiment would leave the reverse events in the old basis. The readout assumes coherent exchange controls with calibrated relative signs. It is a different setting from a left-versus-right trial.

### Why four, and why the inactive fraction?

Two independent arm matrices on an invariant three-dimensional copy generate the full nine-dimensional matrix algebra. For instance $L^2R^2$ on that copy is the blank projector, and multiplying on the left and right by $I,L,R$ gives all nine matrix units. Permutations on at most three carriers span an algebra of dimension at most $3!=6$. Thus no such encoding exists there, even with untouched conjugates.

For four carriers the inactive sector is fixed by every double swap and invariant under all permutations since relabelling permutes the three double swaps. On that sector the 24 permutations reduce to at most six distinct actions, one per coset of the four-element subgroup. Its projector commutes with both links for *any* carrier permutation construction. A nonzero projection of an exact three-state copy into that sector would be injective, since its kernel would be invariant under all nine matrix units. The six-action bound forbids it. Consequently $3h$ is also the maximum available active weight starting with these singlets if preparation, including all branches, stays in the carrier permutation algebra. Extra couplings to the conjugates or other resources can change this conclusion. For related exchange encodings see [DiVincenzo et al.](https://arxiv.org/abs/quant-ph/0005116).

## 3. An alternative with individual swap signs

For $k$ matched pairs let $D=d^k$. Project the **carriers** with $`R_1=\mathrm{Sym}_{2,\ldots,k}-\mathrm{Sym}_{1,\ldots,k}`$, the difference of nested orthogonal symmetrizers. Its rank and success probability are

$$
r=d\binom{d+k-2}{k-1}-\binom{d+k-1}k,\qquad r/D.
$$

This follows by counting symmetric basis occupations of $k-1$ and $k$ labels. In matrix notation the normalized success state is $R_1/\sqrt r$. Move the exceptional label 1 to $j$ by a permutation on the carrier side only, giving $f_j$. Every choice of that permutation gives the same result since the other labels are symmetric. Averaging over $j$ gives zero by full symmetrization. The inner products are constant for distinct labels, hence $\langle f_i,f_j\rangle=-1/(k-1)$ for $i\ne j$.

The simplex vectors $`e_j=\sqrt{(k-1)/k}\,f_j`$ have Gram matrix $I-\mathbf1\mathbf1^\top/k$. Thus $x\mapsto \sum_j x_j e_j$ is an isometry on the real zero-sum coordinates, extended complex linearly. The vectors $e_j$ themselves have norm $\sqrt{(k-1)/k}$. This normalization is needed for the following blank preparation.

Project $f_1$ onto the minus sign of $T_{12}$. The output before normalization is $(f_1-f_2)/2$ with squared norm $k/[2(k-1)]$. The normalized blank is $(e_1-e_2)/\sqrt2$. Counting both filters, its probability is

$$
\eta_k=\frac{r}{d^k}\frac{k}{2(k-1)}
=\frac{d-1}{2d^k}\binom{d+k-2}{k-1}.
$$

Mark any failed filter as no preparation. The first filter requires a collective symmetry test. A sequence of individual noncommuting pair projections need not implement that test.

At $k=6$ take the arms $(e_3-e_4)/\sqrt2$ and $(e_5-e_6)/\sqrt2$. The three disjoint swaps $T_{12},T_{34},T_{56}$ have exactly one minus sign identifying the occupied label. At $k=4$ take $(e_3-e_4)/\sqrt2$ and $(e_1+e_2-e_3-e_4)/2$. The two disjoint swaps then give $(-,+),(+,-),(+,+)$ respectively for blank, left and right.

For orthogonal real unit coordinate vectors $x,y$ of zero sum, use

```math
L(x,y)=\sum_{i<j}(x_i y_j+y_i x_j) T_{ij}.
```

On the simplex subspace it equals $xy^\top+yx^\top$. In the permutation representation the off-diagonal entries agree directly. The total coefficient sum vanishes and each diagonal entry is $2x_i y_i$ by the zero sums. Use the blank coordinates for $x$ and either arm for $y$. This supplies pure hops with the same five-factor support. Per fresh instrument the report probabilities are $\eta_k p_l,\eta_k p_r$, with everything else recorded as no report.

## 4. Long arms with a preparation cost independent of their length at the entrance

For the [passive rails](Retention.md) of length $L$, the same difference construction uses $k=2(1+2L)$ pairs. Give each site a disjoint difference vector and each edge its corresponding swap sum. Only the two entrance hops need source gains. This keeps five-factor support, but the preparation can become very expensive. At $d=2$, $\eta_k=k/2^{k+1}$. For $L=240$ this is $962/2^{963}$ per fresh instrument.

**The same five-factor limit also permits local preparation.** Use eight pairs only at the entrance. Their four disjoint differences encode blank $b$, the two first rail positions $l,r$ and vacancy $e$. Assign $b$ to the first difference for the preparation in section 3. The source links are unchanged and annihilate $e$. Give each of the remaining $2(L-1)$ positions an independent cell.

### Two pairs per additional cell when $d$ is known

Let $u$ be the two matched singlets of a cell, $M$ the carrier swap and $P$ the singlet projector on one original bond. Set

$$
Z=2P-I,\qquad X=\frac{M-Z/d}{\sqrt{1-1/d^2}} .
$$

On the ordered basis $(u,Xu)$ these are Pauli $Z,X$ because $\langle u,Mu\rangle=1/d$ and $PMu=u/d$. The third Pauli matrix $Y=i[X,Z]/2$ can touch three factors. To avoid using it in transport, choose the cell's empty and occupied states to be

$$
|0\rangle=\frac{u+iXu}{\sqrt2},\qquad
|1\rangle=\frac{u-iXu}{\sqrt2}.
$$

They are the $+1,-1$ eigenvectors of $Y$ respectively. The required local preparation is $e^{+i\pi X/4}u=|0\rangle$. In the new basis $Z$ exchanges $0,1$ with no phase, whereas $X|0\rangle=i|1\rangle$ and $X|1\rangle=-i|0\rangle$. Hence use $\widetilde X=Z,\ \widetilde Y=X$ for hopping. Every summand of both touches at most two factors. The occupied-state test can measure the original bond after reversing the preparation, but that individual-site measurement would resolve position.

### Entrance and propagation

For either entrance arm $a=l,r$ use

$$
X_a=L(e,a),\qquad Y_a=i[L(a,b),L(b,e)] .
$$

On $(e,a)$ these act as Pauli $X,Y$ and annihilate the other two entrance labels. The commutator has at most three factors per term. Couple adjacent sites by $g(\widetilde X_i\widetilde X_j+\widetilde Y_i\widetilde Y_j)/2$, substituting $X_a,Y_a$ at the entrance. The bridge uses at most $3+2$ factors, and ordinary links $2+2$. Each link transfers a single occupation in either direction and annihilates empty–empty states. When a rail cell is occupied the entrance is vacant and neither source can launch again.

Starting in $b$ with all other cells empty therefore gives exactly the one-occupation Hamiltonian in [Retention](Retention.md#1-the-finite-instrument). The initial assembly uses $8+4(L-1)$ pairs, or 964 for $L=240$. At $d=2$ the entrance preparation succeeds with probability $1/64$, independent of length. If failed entrance attempts can be replaced before connecting the apparatus, the mean pair supply is $8/\eta_8+4(L-1)$, or 1,468 for this example. This counts extra copies, assuming ideal gates and storage of prepared cells.

### Three pairs per additional cell without a calibration of $d$

An alternative uses the [three-pair sector](../Inside-Cycles/Probe.md#1-a-pointer-from-exchanges). Write $M=T_{12}$, $T=T_{23}$ and set

$$
Z=M,\qquad X=(T-MTM)/\sqrt3,\qquad E=X^2.
$$

Since $MTM=T_{13}$ the same support bounds hold. Measure $E$ and $M$ jointly on three fresh singlets. Failure of $E$ requires a replacement. On success $X,Z$ anticommute and square to identity. The two signs of $M$ have equal conditional probability. Correct a minus by $e^{-i\pi X/2}$, which acts as $-iX$ on the active sector. The resulting state serves as the new $u$ in the empty-cell preparation above. No action depends on the actual apparatus dimension. The two sign branches may differ on their untouched conjugates, but the cell operators have the same action on the encoded states for either branch.

The local success rate is $w_d=2(1-d^{-2})/3$. Independent local replacement until each cell is ready consumes a mean $8/\eta_8+6(L-1)/w_d$ pairs, or 3,380 for $L=240,d=2$. Requiring all cells to succeed together in one shot would instead have probability $\eta_8 w_d^{2(L-1)}$. The favourable cost uses independent preparation, local feedback, storage of successes and a means to initiate transport after assembly. It excludes the cost of clearing the preparation flags.

For the repeat-read guarantee the final measurement must preserve the superposition of positions within a rail. Measuring every cell separately and ignoring the position would dephase it. One can coherently sum the occupied labels of a rail into a single flag by controlled flips in the one-occupation space, including the entrance label. This requires a supplied flag, coherent controls and a specified measurement interval. The construction supplies the passive Hamiltonian, with those readout operations still additional assumptions.

## 5. Copy and timing costs

Each source uses two pairs. Each fresh instrument uses $k$ more pairs, with full tensor dimension $d^{2k}$. The complete ambient dimension is $n^4m^4d^{2k}$. Two invariant source factors of dimension two each support arbitrary coherent input on a four-dimensional joint space. Within these sectors the source is exactly untouched, so one source preparation can serve many independently prepared apparatuses under the ideal Hamiltonian.

For independent uniform observation times averaged over a full oscillation or in the long-window limit with $g\ne0$, the mean of $\sin^2\theta$ is $1/2$. A common unknown time shared by many launches need not produce independent reports. For independent preparations and independent sampling, the chance of at least one report in $L$ attempts is $1-(1-y)^L$ for yield $y$.

| Four pairs, dimension $d$ | Blank yield with preparation | Report yield with preparation | Raw report yield | Mean raw launches per report | Raw launches for at least 95% chance of one report |
|---:|---:|---:|---:|---:|---:|
| 2 | 9/16 | 9/32 | 3/16 | 5.333 | 15 |
| 3 | 2/3 | 1/3 | 2/9 | 4.500 | 12 |
| 4 | 45/64 | 45/128 | 15/64 | 4.267 | 12 |

For the individual-sign designs the corresponding mean yield is $\eta_k/2$. At $d=2$ the four- and six-pair blank probabilities are $1/8$ and $3/64$. The probability of obtaining a report is distinct from the probability of a correct statistical conclusion. A fixed sampling rule can land on a recurrence and yield none. There is no permanent latch in the Hamiltonian. These figures charge fresh pair copies and include abstentions. They do not price the exchange tests, address controls, timing or thermodynamic reset.

Run **python -B carrier.py** with NumPy. [The recorded checks](../../collection/Inside-Comparison/carrier.txt) include the two-dimensional neutral basis of each source for sizes 2 through 5, the complete carrier and conjugate tensors for the four-pair product-sign design at $d=2,3,4$ and both simplex designs at $d=2,3$. An unequal-source check at $(n,m,d)=(2,3,2)$ applies the Hamiltonian on all 331,776 entries of an entangled source and instrument tensor for each of the three starting labels. The implementation compares all sixteen joint sign probabilities with the predicted ones and uses exact rational inequalities for the 95% launch counts. These tests concern the specified ideal model.
