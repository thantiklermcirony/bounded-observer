# How much space does silence require?

**Daniel John Murray · Bounded Observer · R250 · 27 December 2026 UTC · Research draft**

[Overview](README.md) · [Calibrated launch](Launch.md) · [Sharpness proof](Sharp.md) · [Experiment](Test.md) · [Checks](Checks.md)

## Abstract

An excitation may leave a visible set of modes and return. A receiver prepared for one incident wave can miss that reuse completely. We construct a local example. For a different experiment, which starts at a random interface and monitors for a first return, we bound the hidden dimension using a single binary outcome per trial. The sharp lower envelope in a 256-step example follows from a projection construction, a known theorem on products of matrices and a finite certificate. At fixed fractional capacity the large-system limit has a fifth-power law near exact silence. The dimension theorem uses no embedding in space. A choice of clock, modes, tests and reversible dynamics is essential.

## 1 · What the observer is allowed to do

Fix a sequence of $n$ single-excitation isometries. At each interface split the states into $W$ visible modes and some hidden modes. Count one internal label throughout. No other storage or dissipative bath is available to the device. At the end there are $D$ hidden modes. This is a dimension of a carrier sector. It does not count bits or particles.

The layer dimensions cannot decrease. Pad every hidden space to $D$ by orthogonal spare axes, then extend each isometry to a unitary on the padded space. Extra incoming columns are completed arbitrarily. They cannot change the original experiment because both projections preserve the original spaces. Write

```math
 U_j=\begin{pmatrix} K_j&A_j\\ B_j&G_j\end{pmatrix},\qquad 0\le j<n,\quad N=nW.
```

The visible block $K_j$ is a fresh-input calibration. The apparatus and all preparations are fixed before the uniform random settings are drawn. Each independent trial begins with no earlier carrier or device record influencing it.

1. Choose one of the $N$ pairs of a step $j$ and a visible basis state $e_i$ uniformly. Insert that state just before $U_j$.
2. Read visible versus hidden immediately after that step. If visible, report zero and stop.
3. If hidden, monitor the same split after each later step. Report one at the first visible result. Report zero if none appears.

Call the unconditional probability of one $R$. The final step is among the possible starts and cannot give a return. We do not condition on an initial loss. This is a sequential measurement protocol. Amplitudes at distinct first-detection times do not interfere. One bit describes the result. The switches, dumps, detector, settings and repeated preparations have physical costs. [A small implementation](Test.md) makes these explicit.

## 2 · The exact accounting identity

Let $`Q=N^{-1}\sum_j\mathrm{tr}(I-K_j^*K_j)`$ be the mean probability of an initially hidden result. For each test input keep its unnormalised hidden state on the branch that stayed hidden. Sum the outer products of those states for all starts so far. At the next step the old branches propagate through $G_j$ and the new ones enter through $B_j$. Thus

```math
 Y_0=0,\qquad Y_{j+1}=B_j B_j^*+G_jY_jG_j^*,\qquad
 I-Y_{j+1}=G_j(I-Y_j)G_j^*.
```

The last identity uses the hidden rows of a unitary. Put $P=G_{n-1}\cdots G_0$. Then

```math
 \boxed{N(Q-R)=\mathrm{tr}\,Y_n=D-\|P\|_F^2\le D.}
```

In particular one could just measure the event “hidden on every check from insertion onwards”. Its probability alone times $N$ bounds the hidden dimension from below, even without a calibrated $K_j$. A blind or lossy detector could imitate this event. All alternatives must be accounted for. The [Lean file](Record.lean) checks the matrix recursion, trace and capacity inequality given the probability bookkeeping.

Exact silence has a stronger implication. If $R=0$, every escaped column from every insertion has zero visible component at every later step. By linearity that holds on the span of those columns. The next isometry preserves this span inside the hidden sector and takes the newly escaped columns to its orthogonal complement, because the new inputs are visible. Inductively

```math
 D\ge\sum_j\mathrm{rank}(I-K_j^*K_j).
```

Fresh orthogonal escape modes attain this count. That is a statement about reachable histories. No restriction was imposed on returns from unreachable initial states. In particular, for strict contractions the threshold is exactly $N$. Finite samples with zero returns do not imply $R=0$.

## 3 · A bound for imperfect silence

For the proof take $`0<s_{j\ell}<1`$ for the singular values of $K_j$. Now $D\ge W$. Pool the $N$ numbers $b_{j\ell}=-\log s_{j\ell}^2$ in descending order as $b$. Define $f(u)=1-e^{-u}$. We have $\sum f(b_i)=NQ$. Let $x$ be the descending list of negative logs of the squared singular values of $P$.

**Lemma.** After zero padding, $x$ majorizes $b$. Its first $k$ entries sum to at least the sum of the first $k$ entries of $b$ and the totals agree.

**Proof.** Since $`G_j^*G_j=I-A_j^*A_j`$ and $`A_jA_j^*=I-K_jK_j^*`$, the squared singular values of $G_j$ are precisely the $s_{j\ell}^2$ with extra ones. For $k\le D$, select the $k$ largest losses in the entire list. For each selected direction at step $j$ take the inverse image of its right singular vector under $G_{j-1}\cdots G_0$. The factors are invertible. A single initial $k$-plane can contain all these inverse images, extending their span if needed.

At step $j$ the transported plane contains all the selected orthonormal directions for that step. Complete them to an orthonormal basis of the plane. Its volume multiplier is at most the product of the selected singular values, by the Gram determinant bound and contractivity on the other directions. Multiply along the path. The least possible multiplier on a $k$-plane is the product of the $k$ smallest singular values of $P$. Indeed in the singular basis the squared volume is a convex combination of the squared $k$-fold products by Cauchy–Binet. Taking negative logarithms proves the prefix inequalities. Determinants give equality at the full total, which covers $k>D$ as well. ∎

**Theorem.** Suppose $`W\le D<N`$. Choose $\theta>0$ such that

$$
 \sum_i\min(1,b_i/\theta)=D.
$$

There is a unique solution since the left side decreases strictly once below $N$. Keep each entry strictly above $\theta$ and fill the remaining places of a length-$`D`$ vector $y$ with $\theta$. Its total equals $\sum b_i$. Every admissible device satisfies

$$
 \boxed{\displaystyle R\ge L_D=\frac{\sum_i f(b_i)-\sum_{i=1}^D f(y_i)}{N}.}
$$

For $D\ge N$ set $L_D=0$. Each weak contribution to the difference is $f(b)-b f(\theta)/\theta$, positive for $`0<b<\theta`$ by strict concavity. The bound decreases as more dimensions become available.

**Proof.** The accounting identity gives $N(Q-R)=\sum f(x_i)$. Concavity bounds the excess of that sum over $\sum f(y_i)$ by $\sum_i e^{-y_i}(x_i-y_i)$. The weights increase along the list. In summation by parts the total difference vanishes. What remains is minus the sum of prefix differences multiplied by the increases in weight. At every strict increase the prefix of $y$ is exactly the corresponding prefix of $b$. The lemma makes the result nonpositive. [Lean](Record.lean) formalises this argument from the required prefix inequalities. ∎

## 4 · What the bound predicts

Take alternating clipped steps $K=(I+S_W)/2$ and $`K^*`$, where $S_W$ shifts to the next site and drops the last. The singular values are $\cos(\ell\pi/(2W+1))$ for $1\le\ell\le W$. Indeed the Hermitian off-diagonal embedding of $K$ is the adjacency of a path on $2W$ vertices divided by two. Sine waves with vanishing endpoints diagonalise it. Counting squared entries gives $Q=1/2+1/(4W)$.

For $W=269$, $n=256$, $N=68,864$, the bound is the exact minimum for **unrestricted hidden rotations** at every integer capacity. This is an existence result. Locality, programming a particular launch or limiting the allowable couplings may raise the minimum. The [attainment proof](Sharp.md) includes a counterexample to treating the bound as sharp for every array.

| Hidden dimension at last interface | Minimum probability of a return, rounded |
|---:|---:|
| 538 | 49.31169% |
| 17,216 | 25.21672% |
| 34,432 | 6.07128% |
| 51,648 | 0.27565% |
| 61,977 | 0.003292% |
| 68,863 | about $8.5\times10^{-15}$ as a probability |
| 68,864 | 0 |

A single missing slot can be almost invisible. The [resolution calculation](Test.md) quantifies how many trials a finite observer needs. [Outward arithmetic](bounds.txt) gives brackets.

## 5 · Relation to previous work

For a fixed contraction, a unitary dilation matching its first several powers requires a dimension growing with the defect rank. [Levy and Shalit, Corollary 2.2](https://arxiv.org/pdf/1012.4514#page=4) give the precise theorem. Here the steps can change, and we ask about a monitored probability, including imperfect agreement. The distinction between observing an output and intervening at several times is also basic in [Pollock and colleagues' process description](https://arxiv.org/abs/1512.00589).

The spectral ingredients have substantial precedents. The product-to-sum result of [Klyachko](https://www.sciencedirect.com/science/article/pii/S0024379500002196), stated in its multifactor setting by [Fulton, §10.6](https://arxiv.org/pdf/math/9908012#page=38), also implies the lemma by splitting positive summands into rank-one terms and applying Schur–Horn to their Gram matrix. The flattening operation is familiar in [frame completion with prescribed norms](https://arxiv.org/pdf/1408.2882#page=5). The question here is how these facts constrain an observer's return measurement and when the original grouping of simultaneous modes permits equality. No claim of priority is made.
