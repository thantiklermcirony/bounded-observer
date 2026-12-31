# One protected record and the cost of changing the other ports

**R526 · Conditional finite theorem and synthetic checks**

A four-dimensional system can feed either of two instruments through the same first decision whenever one complete output map agrees. The statement holds in any finite dimension. A choice physically made after that decision can protect the recorded bit. It does not follow that a different instrument assembled in a different order has the same chances. In the R525 example an independently retained start record gives a quantitative obstruction to one such change of order.

[NumPy checks](dilation.py) · [Expected output](dilation.txt)

## 1. Exact factorization and minimum capacity

Work on a finite complex preparation space $E$. Include every coherent output of the selected branch, including any hidden register, in a common identified space $S$. Stack all remaining output maps into a single map to $F$. Pad unused failure coordinates with zeros, with $f=\dim F$. Suppose the following are isometries.

$$
 V=\binom B A,\qquad W=\binom C D,\qquad
 G=A^\dagger A=I-B^\dagger B,\qquad K=D^\dagger D=I-C^\dagger C.
$$

**Theorem.** There is a unitary $U$ on $F$ with $V=(I_S\oplus U)W$ if and only if $B=C$.

*Proof.* The upper row gives necessity. In the other direction $G=K$. The prescription $Dx\mapsto Ax$ preserves all inner products and sends zero to zero. It extends from the occupied subspaces to a unitary by completing two orthonormal bases. This proof also covers rank zero. Equality of effects alone permits a further isometry on the occupied part of $S$. Even a relative phase can then differ if branches are recombined coherently.

For **any family** sharing $B$, the common binary prefix can be chosen as

```math
 x\longmapsto Bx\oplus\sqrt G\,x \quad\text{in } S\oplus\mathrm{ran}\,\sqrt G .
```

Each context $i$ acts subsequently by the isometry $`\sqrt G\,x\mapsto A_i x`$ on the second arm only. Blank output levels permit unitary extensions by the same basis argument. This is a construction in the model with full control over the relevant ports. An inaccessible environment can prevent implementing it.

* The exact minimum occupied **intermediate failure dimension** is $`r=\mathrm{rank}\,G`$. Any first failure map $L$ has $L^\dagger L=G$, hence rank $r$. If each port has capacity $d$ and the memory can be freely encoded, this takes $\lceil r/d\rceil$ ports.
* If distinct final labels $j$ must occupy orthogonal output spaces, the minimum final failure dimension in context $i$ is $`\sum_j\mathrm{rank}\, A_{ij}`$. Each label must accommodate its own range, and choosing those ranges suffices. At width $d$ with separate slots per label this takes $`\sum_j\lceil\mathrm{rank}\,A_{ij}/d\rceil`$ slots. Add the protected output separately. A reusable device takes the maximum across contexts when relabelling is allowed. Prescribed fixed output coordinates can require more space.
* These counts concern occupied signal levels. They exclude controls, redundancy to make a durable record, and any ancillary implementation cost. Coherently routing the first flag reproduces the full isometry. Copying that flag into a permanent archive also leaves a physical copy. Ignoring it can destroy coherence between the arms.

## 2. Sharp stability with and without spare levels

Let $`\|\cdot\|`$ be the operator norm. Put $`\delta=\|B-C\|`$, $`\eta=\|G-K\|`$ and

```math
 \Delta_f=\min_{U\text{ unitary on }F}\|V-(I_S\oplus U)W\|.
```

For all $\delta$, the following squared-error estimates hold. The last column gives sharp worst cases for $0\le\delta\le1$.

| Available failure dimension | Bound on $\Delta_f^2$ | Bound using $\delta$ only |
|---|---:|---:|
| $`f\ge\max(\mathrm{rank}\,G,\mathrm{rank}\,K)`$ | $\delta^2+2\eta$ | $4\delta-\delta^2$ |
| $f\ge\mathrm{rank}(G+K)$ | $\delta^2+\eta$ | $2\delta$ |

These are constructive bounds on a minimum. The first row permits the smallest common failure space. The second gives a sufficient space to realize the positive square roots simultaneously.

**Proof at minimum width.** Write a full singular value decomposition $AD^\dagger=L\Sigma R^\dagger$ and take $U=LR^\dagger$. Then $A(UD)^\dagger$ is positive semidefinite. Set $X=A^\dagger$, $Y=(UD)^\dagger$, $P=X-Y$, $Q=X+Y$. Thus $P^\dagger Q=Q^\dagger P$, $Q^\dagger Q\succeq P^\dagger P$, and $2(G-K)=PQ^\dagger+QP^\dagger$. Take a unit top eigenvector $v$ of $P^\dagger P$ with eigenvalue $`t^2=\|P\|^2`$. The zero case costs nothing. Otherwise

```math
 2\eta\|Qv\|t
 \ \ge\ 2\mathrm{Re}\,\langle Qv,(G-K)Pv\rangle
 = \|P^\dagger Qv\|^2+t^2\|Qv\|^2 .
```

Since $`\|Qv\|\ge t`$, this gives $`\|A-UD\|^2=t^2\le 2\eta`$. Add the squared bound for the protected arm.

**Proof with extra levels.** Embed the span of both defect supports into $F$. By the exact Gram argument, choose the two orientations there as $\sqrt G$ and $\sqrt K$. Only their relative unitary matters. For a unit extremal eigenvector $u$ of $\sqrt G-\sqrt K$ with eigenvalue $b$ of largest modulus,

$$
 \eta\ge|\langle u,(G-K)u\rangle|
 =|b|\langle u,(\sqrt G+\sqrt K)u\rangle\ge b^2 .
$$

For either row and any unit $x$, put $`d=|\|Bx\|-\|Cx\||`$. Both norms lie in $[0,1]$, so their squared difference in absolute value is at most $d(2-d)$. For $\delta\le1$, $d\le\delta$ gives $\eta\le\delta(2-\delta)$.

**Sharp example.** On two inputs take $B=\mathrm{diag}(1-\delta,1)$, $C=\mathrm{diag}(1,1-\delta)$, $A=(a,0)$, $D=(0,a)$, $a=\sqrt{\delta(2-\delta)}$. In one failure level a phase is the only available freedom. Every phase gives squared gap $\delta^2+2a^2$. With two levels orient the failures orthogonally. The squared gap becomes $\delta^2+a^2$ and no smaller value is possible by testing either input column. At $\delta=0.01$ the sharp gaps are about $0.19975$ and $0.14142$. Even a scalar protected pair $B=1,C=1-\delta$ needs gap $\sqrt{2\delta}$.

**Exact instance-by-instance criterion.** Put $T=A^\dagger U D$. Then

```math
 \Delta_f^2=\min_T\lambda_{\max}(2I-B^\dagger C-C^\dagger B-T-T^\dagger),
 \qquad M(T)=\begin{pmatrix}G&T\\T^\dagger&K\end{pmatrix}\succeq0,\quad
 \mathrm{rank}\, M(T)\le f .
```

Indeed $M$ is the Gram matrix of the two failure maps side by side. Conversely factor any feasible $M$ into $f$ rows and align each of its two factors to the prescribed map by the Gram argument. Only a relative unitary remains. Expanding the squared gap gives the objective. Thus the exact minimum freely encoded dimension for tolerance $\epsilon$ is the least feasible rank with the displayed eigenvalue at most $\epsilon^2$, or infeasible if the set is empty. The rank restriction need not be convex. Separate label requirements still apply.

**References held elsewhere.** Tensor every map with the identity of any untouched reference. The same $U$ works and the norms are unchanged because $`\|Z\otimes I\|=\|Z\|`$. The bounds apply even on entangled inputs. They concern coherent maps. Under the extra Born probability rule the selected probability changes by at most $\eta$ for every joint input state, by testing $(G-K)\otimes I$. This conversion cannot itself justify that rule.

## 3. What a genuinely late choice buys

If a **single apparatus** writes a protected flag and only then receives an independent setting that routes failure, the earlier flag has one probability in all those settings. This uses a common preparation, no influence from the future choice on earlier records, no hidden prior setting correlated with the record, no rewriting, and complete unconditional counts. Randomize on all trials or use an independent schedule that covers both arms. Sampling the setting only on failures would already select the sample.

The theorem supplies a possible factorization. It gives no causal identification of a different apparatus whose setting was fixed earlier. For example, a one-dimensional input can feed three scalar rows $(1/\sqrt2,1/2,1/2)$. Implement the first flag before a late selection and use a table $(1/2,1/4,1/4)$. A separately programmed early-choice apparatus can be assigned $(3/4,1/8,1/8)$ on the same three rows without signalling backwards. These are normalized contextual tables under the causal premise alone. They deliberately violate implementation independence and the second violates the Born rule. They exhibit the logical gap in inferring those premises from causal order. Even zero operator error does not bound such a change without an additional physical identification or statistical rule.

## 4. Applying the distinction to R525

Write $H=|h\rangle\langle h|$ for the rank-one Bell start on four levels, $N=I-H$, $`R_j=\sqrt{j/20}\,H`$, $`C_j=N+\sqrt{1-j/20}\,H`$.

**The five splitters.** Protect $C_{i+k}$ while changing $(R_{i+k},C_{i+k})$ into $(R_i,R_k,C_{i+k})$. The residual dimension is one. A subsequent splitter with amplitudes $\sqrt{i/(i+k)},\sqrt{k/(i+k)}$ needs two labelled output lines, even for duplicate rows. This works for $(1,1),(2,2),(4,4),(8,8),(16,4)$. It protects the complement. Identifying each newly split row with its occurrence in another binary test still needs justification.

**The eight losing branches.** Fix both questions and one losing output $J=P_{ab|xy}H$, so $J^\dagger J=jH/20$ with $j=1$ or $2$. As abstract instruments $(J,C_j)$ and the five-flag game with no-start branch $N$ share $J$. Their intermediate failure dimension is four. The game requires six final failure levels, three for $N$ and one apiece for the three other answers. Add one for $J$. This is a global construction for fixed questions. It gives no local implementation of a joint losing flag before fresh separated questions. The original Bell start must already have been recorded before those questions.

**A quantitative obstruction to carrying that start through the pair.** Assume a perfectly distinguishable start copy survives beyond control and is ignored. On the remaining system the start has dephased the input to

$$
 \mathcal D(\rho)=H\rho H+N\rho N .
$$

For the paired complement $C_j=N+sH$, $s=\sqrt{1-j/20}$, the target is the subnormalized action $\mathcal C(\rho)=C_j\rho C_j^\dagger$. In the usual density-matrix description the exact best worst-case trace-norm error over recoveries $\mathcal R$ acting on the remaining system is

```math
 \inf_{\mathcal R}\ \sup_{\rho_{ER}}
 \|\big[(\mathcal C-\mathcal R\circ\mathcal D)\otimes\mathrm{id}_R\big]\,(\rho_{ER})\|_1=s .
```

Here recoveries are physical trace-nonincreasing operations on the system and the supremum is over normalized states with an arbitrary reference. To see the lower bound choose a unit $z\perp h$. Inputs $(h+z)/\sqrt2$ and $(h-z)/\sqrt2$ become identical after dephasing. The target outputs differ by $s(|h\rangle\langle z|+|z\rangle\langle h|)$ of trace norm $2s$, so one error is at least $s$. For equality take $\mathcal R=\mathcal C$. With $Z=H-N$ the error is $s(\rho-Z\rho Z)/2$, also with an identity on any reference. Its trace norm is at most $s$.

The gaps are $0.974679$ and $0.948683$ in full trace norm for $j=1,2$. The corresponding half-norms are half those values. This obstruction concerns the **full action on coherent preparations**. The immediate branch traces agree exactly under the Born rule. On inputs already block diagonal in the start sectors the gap vanishes. A reversible start flag that can be uncomputed without leaving any copy also escapes the obstruction. Establishing an actual shared record across all comparisons, or deriving an independent reason to equate different implementations, remains necessary to infer the game score from the calibrations.

## 5. Scope and checks

The exact proof uses ordinary finite Gram factorization. Related channel results concern Stinespring dilations with freedom on an environment and channel distance as input. See [Kretschmann, Schlingemann and Werner](https://arxiv.org/abs/quant-ph/0605009), [vom Ende](https://arxiv.org/abs/2308.15389) and [Singh](https://arxiv.org/abs/2606.16418). Here the protected coherent output is fixed pointwise and the adjustable unitary acts only on its orthogonal complement. The proofs above are direct. No priority claim is made.

Run **python dilation.py** with NumPy installed. The script checks 137 exact and 135 perturbed complex instances, the sharp examples, the five splitters, all eight losing rows in occupied output coordinates, and the trace-norm witness including an untouched three-level reference. The synthetic tests check calculations. No physical trials or formal proof checker were used in this note.
