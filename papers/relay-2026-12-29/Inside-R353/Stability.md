# From the record law to an imperfect internal choice

**R353 · Formal interface, stability and limits**

[Paper](Inside.pdf) · [Integrated theorem](Synthesis.lean) · [Noise checks](steady.py) · [Output](steady.txt) · [Calibration](Calibration.md)

## 1. Which numbers suffice?

Take the finite [record law](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/THE_ONE_LAW.md). Its mathematical content includes a finite representation with ordinary unnormalized trace. It does not supply the instruments below. For two chosen records $p,u$ define

```math
d=\Re F(1),\quad N(x,y)=F(x^*x)-F(y^*x)-F(x^*y)+F(y^*y).
```

Require $d>0$ and $`N(p^*,p)=N(pp,p)=N(u^*u,1)=0`$. The squared matrix norm interpretation of $N$ gives a sharp projection $P$ and unitary tick $U$. Use the two formal expressions $p_+=p,p_-=1-p$. Expand products and differences by distributivity. Each expression $k$ has a scalar weight $`\Re F(k^*k)/d`$ after expansion. No physical availability of a sum of monoid elements is implied. Define

$$
\Delta=\sum_{a,b}\mathrm{weight}(p_{-a}u p_b u p_a)
-\sum_a\mathrm{weight}(p_{-a}u u p_a).
$$

Thus the number used in the paper is defined **before** choosing the matrix realization. It uses the trace preparation. Estimating it with a device requires access to the indicated interventions, stable instrumentation and an appropriate input. On other preparations the measured score has the same bound, but need not be the same number.

The [Lean synthesis](Synthesis.lean) proves the bound, both equality criteria, balanced rank and the identity of the two output maps against any finite reference. The [change proof](Change.lean) handles coverage. The last step choosing tensor coordinates is the basis argument in the [paper](Inside.md). That basis is a mathematical identification. It need not be realizable by spatially local operations.

**Why require the same tick?** With distinct ticks $U_1,U_2$, the replacements $U_1\mapsto J U_1$, $`U_2\mapsto U_2 J^*`$ for any side-preserving unitary $J$ leave both endpoints and every middle branch unchanged. A complex phase on one side alone can make the first tick have nonzero trace in a two-dimensional example starting from two Hadamards. It then cannot be conjugate to a phase times a Hadamard. The equality of branch maps needs less than the repeated-gate conclusion.

**Why require a physical model of the reading?** A classical device could hold a private tape of balanced bits, use one bit as the reported middle whenever probed and flip the output on a separate bit only when probed. It reproduces the extreme endpoint counts while another copy of the tape predicts the choice. The operation in that example has extra memory and disturbance. Two frequency tables alone cannot certify the physical hypotheses.

## 2. A uniform stability estimate

Write $`\alpha=\max_a\|P_{-a}U^2P_a\|`$ and $`\beta=\max_a\|P_a U A U P_a\|`$ in operator norm. Set $r=\alpha+\beta$. Suppose $r<1$. Then the two sides have equal rank. After a basis change within the sides, if

$$
h=r+1-\sqrt{1-r^2},\qquad h+\alpha<1 ,
$$

there is a unitary $V$ for which $`\|U-H_2\otimes V\|\le 2(h+\alpha)`$, with $H_2$ the ordinary Hadamard. This sufficient estimate is generally loose. For $r=0$ the exact theorem is recovered.

**Proof.** Use $`B=U^* A U`$, $W=U^2$, $D=UAU=WB$. Block multiplication gives $`\|[A,W]\|=2\alpha`$ and $`\|\{A,D\}\|=2\beta`$. Here braces denote the anticommutator. Since $`\{A,D\}=[A,W]B+W\{A,B\}`$, both diagonal blocks of $B$ have norm at most $r$. The identity $B^2=I$ bounds both products of the off-diagonal block with its adjoint below by $(1-r^2)I$. Thus it is invertible between equal-dimensional sides. Replace this block by its polar unitary, the other by the adjoint and the diagonals by zero, obtaining $X'$ with $`\|B-X'\|\le h`$.

In the matched basis $X'=X\otimes I$. Put $H'=(A+X')/\sqrt2$ and $L=UH'$. Conjugation by $U$ in the Heisenberg convention takes $A$ within $h$ of $X'$ and $X'$ within $h+2\alpha$ of $A$, since $`U^*BU=W^*AW`$. Thus $`\|[L,A]\|\le h`$ and $`\|[L,X']\|\le h+2\alpha`$. Average conjugations of $L$ by $I,A,X',AX'$. The average is $I\otimes T$ and the norm of its difference from $L$ is at most $h+\alpha$ by the triangle inequality. Every singular value of $T$ lies within that distance of one. Replacing it by its polar unitary costs at most that much again. Multiply back by $H'$.

This is a uniform statement in operator norm. A small average in a large, poorly sampled space need not give a small $r$. See the explicit hidden block in [Calibration](Calibration.md).

## 3. Choosing from one imperfect comparison

The endpoint sectors and their classical record copies are kept distinct. Replace a binary pointer by any finite set of labels. Take $G=|s\rangle\langle s|$ for a normalized uniform superposition of the labels. Couple the negative middle side to the reflection $I-2G$. The entire two-step motion before reading endpoints is

$$
U^2\otimes(I-G)+UAU\otimes G .
$$

Accept a change of side. For arbitrary initial correlations with the pointer and a reference, the squared output weight in $I-G$ on an accepted launch is at most $\alpha^2$ **before normalization**. Each input side contributes at most its weight times that bound, and the endpoint records add orthogonally. If the conditional probability of acceptance given the past is $s_0>0$, the normalized unwanted weight is at most $\min(1,\alpha^2/s_0)$. Exact silence therefore prepares a uniform label independent of the residual whenever there is success. A pointer initially orthogonal to $G$ gives no successes at exact silence. Uniformity does not guarantee a rate.

For two labels one can instead keep both endpoints. Use the regular coordinate interchange, whose two eigenvectors both have uniform coordinate probabilities. The unwanted sector for a return is now the antisymmetric one and the unwanted sector for a change is the symmetric one. Their combined weight is at most $\max(\alpha^2,\beta^2)$ for an arbitrary initial pointer, or $(\alpha^2+\beta^2)/2$ for a clean coordinate input. Only the latter estimate is used in the smaller calibration design.

After conditioning on the past, let the good subspace compress the controlled hit projection to at most $qI$. The hit ceiling for undesired weight $z$ is

$$
f(z)=(\sqrt{q(1-z)}+\sqrt{(1-q)z})^2
$$

for $z\le1-q$, and one above that. This follows by resolving a hit vector into its good and orthogonal parts, as in [Choice](Choice.lean). Endpoint-dependent phases are harmless for a label-diagonal hit projection. The paired detector gives $q=(1+c)/2$. For two full frames of $n$ directions one gets $(1+c)/(2n)$. Consequently the [deadline calculation](Budget.md) applies to the heralded selector with $\epsilon=\alpha^2$. A rare success can concentrate almost all the error.

## 4. What cannot be borrowed from the future

Initial correlations are allowed at generation. The signal may be the surviving system itself or a separate entangled system. The bit is independent of the specified residual **at the end of the recording procedure**. A subsequent coupling can change that fact. Protect the coordinate records from the signal until the controlled hit is performed. A later herald chosen using earlier results must be included in the deadline calculation. A transcript selected because it finished is a biased sample.

If comparing only the unrecorded paths, a different exact result still holds. For a fixed tick with $[P,U^2]=0$, equal-count histories have identical residual maps. The [word proof](Order.lean) and [optimal grouping](Types.md) quantify what can be done with this weaker condition. The particular agreement probabilities also occur in [Marriott and Watrous, Section 3](https://arxiv.org/pdf/cs/0506068#page=11) for alternating verification. The present synthesis links the signed operator relation to one tick, trace records, an internal experimental choice and the separate issue of protected memory.
