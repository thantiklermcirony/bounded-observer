# A comparison that tolerates a false reversal

**R535 · Finite mathematical design and its physical cost**  
[Exact checks and rotations](rotations.py) · [Transcript](rotations.txt)

A machine might carry an advance copy of its questions and quietly erase the evidence during the supposed reverse. Can an observer make a useful comparison anyway?

For the eight questions in R534 there is a way. Combine the scored history with a reference history in which the **question labels are averaged before the writer acts**. Join the two histories before the suspect reversal. The whole remaining operation can now be arbitrary so long as it cannot increase the combined probability. This changes the experiment. It does not validate the old experiment from its answer records.

## 1. The operational bargain

Use the eight possible input and probe pairs $i=0,\ldots,7$ of the two-bit retrieval task. An ordinary writer sees the input and sends one bit to a reader who sees the probe. At any fixed strategy at most six answers are correct. To see this, the receiver can return only two distinct answer words as the message varies. The four inputs therefore incur at least two wrong digits in total. The script also checks all 256 rules.

Write launches as eight work vectors $x_i$ with $`\mathbb E_i\|x_i\|^2=1`$, where $\mathbb E$ means the uniform arithmetic average. This convention absorbs a factor of $\sqrt8$ in each vector. It imposes **no uniformity** on their lengths. Correlations between questions, strategy memory and other incoming records are unrestricted. Let $T$ replace every vector by their mean. It is an orthogonal projection in this normalization.

For the classical comparison, the common work space is a direct sum of orthogonal strategy labels with arbitrary multiplicities. The same label must specify a legal pair of writer and reader rules for every arm. Let $P$ retain the winning label components in each arm. Hence

$$
TPT\ \le\ \tfrac34 T .
$$

An allowed coherent superposition of strategies still obeys this inequality. Put $D=bI+(1-b)P$ with $b=3/4$. A miss keeps amplitude $b$. A hit keeps amplitude one. If $U$ is the forward isometry and $G$ the physical success filter on the reply, we require $G U=U D$ on the classical launch space. This follows for a reversible computation that keeps the rule orthogonal and scores its deterministic reply without changing the other work. Extra independent randomness can be included in the initial record. A device acquiring the current probe through another live channel violates this model.

Prepare two balanced coherent paths from the same incoming history. These are amplitudes in one computation, not copies of unknown states.

1. Run the usual forward computation on the first path and apply the score.
2. On the second, apply $T$ first, then run the **same** forward computation with scoring disabled. Keep only the successful labels on both paths, with no intermediate normalization.
3. Combine the paths at a balanced splitter and require the plus output. All failures count. Any subsequent accepted operation is a contraction $R$, including the purported reversal and final exit. It may mix arms or use extra memory.

The common map $F=RU$ has norm at most one. The probability paid from the original launch is

```math
p_+=\tfrac14\|F(D+T)x\|^2 .
```

This formula requires the two successes to use the same forward record conventions and leave no unaccounted path mark. The splitter must actually add the two histories. A path-dependent action before the join cannot be moved through it. No inverse of $U$ is required.

**Implementing the reference.** Write $S_k$ for the reversible permutation $i\mapsto i\mathbin{\mathrm{xor}}k$. The average of all eight $S_k$ is $T$ tensored with the identity on work. Split a calibrated three-bit control equally, use it to shift the question, recombine it and require its original equal state. The amplitude on success is precisely $T$. Equivalently project the original label onto its equal vector while retaining that vector. A coherent implementation requires no random source supplying new questions. It does require an independently characterized coherent operation on the actual label register. Shifting a visible copy while the writer sees the old label is insufficient.

## 2. One absolute count is enough

For $\lambda>0$ put $u=\lambda/4$. The norm of $T+\lambda D$ is at most

$$
L(\lambda)=\frac{1+7u+\sqrt{1+u+u^2}}2 .
$$

Here is a direct proof. At a fixed strategy the fraction of winning labels is $a\le3/4$. On the normalized uniform vectors on hits and misses, $T+uP$ has matrix

```math
\begin{pmatrix}a+u&\sqrt{a(1-a)}\\\sqrt{a(1-a)}&1-a\end{pmatrix}.
```

The other eigenvalues are $u$ or zero. The larger root is $(1+u+\sqrt{(1-u)^2+4au})/2$, increasing with $a$. If every answer is wrong the norm is one. Adding $3uI$ gives the bound. It is attained for a six-hit rule. The argument is the same for any multiplicity of each label.

Taking $\lambda=1$ gives the sharp ceiling

$$
\boxed{p_+\le ((11+\sqrt{21})/16)^2=0.948502598785\ldots .}
$$

The ideal two-level design of R534 has a clean uniform launch. Its scored branch has accepted amplitude $3/4+(1/4)(29/36)=137/144$ after the designed reverse and blank check. The unscored branch has amplitude one in the same direction. It therefore gives

$$
p_{+,\mathrm{ideal}}=(281/288)^2=0.951979648919\ldots .
$$

No use of $GU=UD$ is made for this ideal device. Its amplitude follows by taking the overlap of its forward state with its scored state. The ideal probabilities are predictions for a specified circuit.

**Robustness.** If the classical accepted vector can move by at most $\epsilon_C$ in norm from a permitted implementation, and the ideal one by at most $\epsilon_H$, separation survives when

$$
\epsilon_C+\epsilon_H<281/288-(11+\sqrt{21})/16=0.0017834635\ldots .
$$

This is the sharp margin for unrestricted displacements of the two accepted vectors towards one another in length. It is a whole-comparison budget. For example if only $T$ is replaced by $T'$ with operator discrepancy at most $\eta$, the cost is at most $\eta/2$ in each implementation by contraction. Unknown common reversal errors require no allowance for the classical upper bound. Such errors could still suppress the intended signal. Finite statistical uncertainty must be handled separately.

## 3. An alternative using eight separate shifts

If a coherent average is unavailable, compare the main branch against each shifted unscored branch in separate runs. The same launch law, operations and coherent path convention must hold across settings. Here the common accepted map must be used for both signs, so this route costs a separate stability assumption. Define absolute weights

```math
p_{k,\pm}=\tfrac14\|FDx\pm FS_k x\|^2,\qquad
s=\tfrac18\sum_{k=0}^7(p_{k,+}-p_{k,-}).
```

These can be collected by the two signs of a splitter with matched readouts. A run that fails before a sign is counted contributes zero. The signed difference averages linearly. Averaging the individual plus probabilities alone would give another quantity.

For a fixed launch, and therefore also after a common classical mixture,

```math
s=\mathrm{Re}\,\langle FDx,FTx\rangle
=\frac{\|F(T+\lambda D)x\|^2-\|F(T-\lambda D)x\|^2}{4\lambda}
\le\frac{L(\lambda)^2}{4\lambda}.
```

At $\lambda=1$ this is already below the ideal contrast $137/144$. The sharp signed ceiling is **0.9482200523174** to thirteen decimal places. To find it, minimize $(1+7u+\sqrt{1+u+u^2})^2/(64u)$ over positive $u$. Differentiating gives the equation $(7u-1)\sqrt{1+u+u^2}=1-u^2$. A solution must lie between $1/7$ and one. Squaring and dividing through by $u$ gives

$$
48u^3+35u^2+38u-13=0.
$$

This cubic is strictly increasing on the positive half-line and its root lies in the required interval. The objective diverges at either endpoint of the full positive half-line. The script brackets this unique minimum with exact rationals.

## 4. Both ceilings are attained by controlled rotations

This construction retains the equal final exit. Four fixed six-hit strategies suffice. Choose their miss pairs as $(0,2),(1,5),(3,7),(4,6)$ in the R534 ordering. Every question misses on exactly one of these four strategies.

For $\lambda>0$ put $\rho=(L-\lambda)/(L-3\lambda/4)$ with $L=L(\lambda)$. In arm $i$ take $x_i$ with three hit entries one and one miss entry $\rho$, divided by $\sqrt{3+\rho^2}$. Then $(T+\lambda D)x=Lx$. Indeed each coordinate of the averaged vector is $(3+\rho)/(4\sqrt{3+\rho^2})$, and the two component equations reduce to the ratio defining $\rho$ and the two-by-two characteristic equation above.

Let $e=(1,1,1,1)/2$ and let $u_i$ have entries one on hits and $-3$ on the miss, divided by $\sqrt{12}$. Then $u_i$ are unit vectors perpendicular to $e$ with zero mean. Write $x_i=c e+d u_i$, with

$$
c=\frac{3+\rho}{2\sqrt{3+\rho^2}},\qquad
d=\frac{\sqrt3(1-\rho)}{2\sqrt{3+\rho^2}}.
$$

Choose the faulty rotation $V_i$ in this plane sending $e$ to $ce-du_i$ and $u_i$ to $de+cu_i$, unchanged on the orthogonal complement. Thus $V_i x_i=e$. Take $Fz=\mathbb E_i V_i z_i$. Each rotation can follow an actual undo and precede a conventional equal exit. This is a physical instance of the allowed contraction in the finite model.

Now $Fx=e$, $FTx=c^2 e$ and $FDx=g e$ with $g=(3+3\rho^2/4)/(3+\rho^2)$. Indeed both $Tx$ and $Dx$ have arm vectors with common coefficients on $e,u_i$. After averaging the rotated vectors only their components along $x_i$ contribute. At $\lambda=1$ this attains the stated plus ceiling. For the optimizing $\lambda$ in section 3, differentiation of the normalized eigenvalue identity yields $L'=\langle x,Dx\rangle=g$. The terms from differentiating $x$ cancel by normalization. At the minimum $2\lambda L'=L$, hence $\lambda g=c^2$. The subtracted squared norm in section 3 vanishes, proving sharpness of the signed bound.

**A false shortcut.** Keep these same four strategies, set $\rho=0$ and choose the corresponding rotations. Every occupied component is a hit. Both the scored and the ordinary unshifted unscored paths give $e$. Comparing only those two would give a perfect plus return and a perfect signed contrast. With the averaging intervention, $FTx=(3/4)e$. The plus return drops to $49/64$ and the signed contrast to $3/4$. Merely removing the score on a second path fails.

## 5. What the observer has paid for

The observer has exchanged trust in the reverse for control over a specific earlier comparison. The common strategy interface, amplitude law, label action, coherent joining, correct score and absolute accounting still matter. In particular the reference uses a physical operation on all relevant label and memory histories. A demonstration on one convenient internal state does not establish this operation on an unbounded hidden register.

There is also a simpler use of good label control. If one can apply those same shifts to the scored trial and read ordinary correctness directly, a stable launch averaged over all shifts already limits the classical mean score to $3/4$. Likewise a trustworthy $T$ applied before scoring can enforce a constant launch on surviving histories, charging every failure. The advantage proved here concerns what can be inferred through a combined final return in the presence of an arbitrary common contraction. It does not show that interference is the cheapest experiment, derive a trustworthy splitter from bare boundedness, or identify the dynamics of nature.

This is a mathematical construction, with no new laboratory result. The checks distinguish exact combinatorics and rational enclosures from floating-point illustrations of the rotations.
