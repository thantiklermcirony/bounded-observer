# How much of a fresh word can one extra dimension hide?

**Bounded Observer R532 · Exact finite-dimensional result for review**  
[Reproducible matrix and counting checks](hidden.py)

A verifier receives a fresh uniform 16-bit word. It returns a uniformly sampled index and the right bit every time. Three readers answer perfectly, including trials that compare each pair on the very same bit. With 17 dimensions of verifier memory, every reader can recover the entire original word. With 18 dimensions, even pooling all three readers' memories can leave **511 equally likely original words**. This is the exact worst case under the assumptions below.

## 1. Experiment and result

Let $U$ be uniform on the $N=2^n$ binary words, $n\ge1$. Conditional on $U=u$, a writer may prepare any joint quantum state of the verifier and three separate finite readers. The complete retained verifier has dimension $D\le n+2$. Its fixed active measurement has positive effects $E_{i,b}$ summing to identity, indexed by $1\le i\le n$ and $`b\in\{0,1\}`$. The sign reported is $(-1)^b$. Its actual marginal $\rho_u$ must satisfy

$$
\mathrm{Tr}(\rho_u E_{i,u_i})=1/n,\qquad
\mathrm{Tr}(\rho_u E_{i,1-u_i})=0
$$

for every $u,i$. These are joint probabilities conditional on the word and activity. The index need not remain uniform after conditioning also on the readers' records.

Use the following comparisons, each with positive probability, with fresh choices independent of the preparation. Each reader gets just one setting and uses a fixed binary measurement for it, the same in every context. No communication is permitted during the comparison. No trial is discarded.

* The independent anchor sends zero to everyone and requires product plus.
* On activity select a fresh role with positive probability for every reader at every outcome. Send $i$ to that reader and zero to the others. Require product $(-1)^b$.
* For every index and pair, bypass the verifier measurement, send that index to both members and zero to the third reader, and require product plus.

All comparisons pass with probability one. The guessing task is a separate readout **before questions**, with no access to the verifier, comparison transcript or external word. Each observer can use any measurement of the retained systems available to it. Count its optimal probability of guessing all of $U$.

**Theorem.** The minimum achievable optimal guessing probability is the same for one reader, any pair or all three jointly. It equals

```math
\boxed{
p_n=
\begin{cases}
1 & n=1,\\
1/(2^{m+1}-1)& n=2m,\quad m\ge1,\\
1/2^{m+1}& n=2m+1,\quad m\ge1 .
\end{cases}}
```

At $D\le n+1$, whenever such a preparation exists, the answer is one. These are dimension bounds, so unused levels of a physical memory have to be accounted for. A budget expressed only in whole qubits does not in general select one of these cases.

| Bits | Minimum dimension for exact calibration | Extra dimension allowed | Worst optimal full-word success |
| ---: | ---: | ---: | ---: |
| 2 | 3 | 4 | $1/3$ |
| 3 | 4 | 5 | $1/4$ |
| 4 | 5 | 6 | $1/7$ |
| 5 | 6 | 7 | $1/8$ |
| 15 | 16 | 17 | $1/256$ |
| 16 | 17 | 18 | $1/511$ |

## 2. The readers have a common local readout

This step derives an available word $X$ without assuming compatible measurements. Purify the joint preparation with a spectator, including an orthogonal label for each input $u$. Write the resulting vector as $\Psi$. For each local binary measurement let $M$ denote its plus effect minus its minus effect. On the same doubled local space for every setting use the reflection

```math
A=\begin{pmatrix}M&\sqrt{I-M^2}\\\sqrt{I-M^2}&-M\end{pmatrix}
```

and embed the state in the first copy. This is a reflection by functional calculus. Compression of its two sign projections gives the original probabilities in every trial, since only one setting per reader is used.

Write $A_{ji}$ for the reflection at reader $j$, setting $i$, and $R_{ji}=A_{ji}A_{j0}$. The anchor product $B=\prod_j A_{j0}$ fixes $\Psi$. Multiplying each pair product by $B$ gives $R_{ji}R_{ki}\Psi=\Psi$ for every distinct pair $j,k$. Ratios at different sites commute. Cancelling the third site's unitary between two equations gives $R_{ji}\Psi=R_{ki}\Psi$ and hence $R_{ji}^2\Psi=\Psi$.

At each site a ratio preserves the reduced state since it has the same action on $\Psi$ as a remote unitary. It therefore preserves that state's support. A local operator that kills $\Psi$ vanishes on this support, by evaluating its squared norm in the reduced state. Thus the ratios are reflections there. For two ports $i,l$ and three distinct sites $j,k,h$, transferring the copies gives

$$
R_{ji}R_{jl}\Psi
=R_{ji}R_{hl}\Psi
=R_{hl}R_{ki}\Psi
=R_{ki}R_{hl}\Psi
=R_{ki}R_{jl}\Psi
=R_{jl}R_{ji}\Psi .
$$

They commute on the support. Joint sign readout at any site gives the same label $X$ since corresponding copies agree. Pulling these local projections back by the embedding gives a valid measurement on each original reader.

For an active outcome, apply $\sqrt{E_{i,b}}$ on the verifier factor of $\Psi$. The resulting vector is fixed by $B$ and has eigenvalue $(-1)^b$ for each role product by perfect performance. It therefore has eigenvalue $(-1)^b$ for every $R_{ji}$. This includes zero vectors. Because the local readout commutes with the verifier operation, the verifier state conditional on $U=u,X=x$ can give positive active probability only where $b=x_i=u_i$. Here equality with $u_i$ uses the exact calibration of the **actual** conditional preparation. In particular no rank-one assumption on the verifier effects was used.

Write $p(x|u)$ for this word channel and $z_x=\max_u p(x|u)$. Each reader can now guess with success at least

$$
\frac1N\sum_x z_x
$$

by selecting a most likely input at each label. The remaining lower bound concerns this classical channel and the geometry of the verifier alone.

## 3. A two-dimensional constraint and a counting dichotomy

For any word $x$ let

$$
K_x=\bigcap_i\ker E_{i,1-x_i}.
$$

Calibration places the nonzero support of $\rho_x$ inside $K_x$. At the neighbour differing only at $i$, choose a support vector on which $E_{i,1-x_i}$ acts nontrivially. Every other wrong effect for $x$ kills it by positivity. Applying each effect separately shows these $n$ neighbour vectors are independent modulo $K_x$. Consequently

$$
1\le\dim K_x\le D-n\le2 .
$$

This also proves the minimum dimension lower bound. At $D=n+1$, each $K_x$ is the calibrated line. Its nonzero vectors have nonzero weight at every index. A conditional state for distinct $u,x$ would have to lie in $K_u\cap K_x$ and give zero weight at a differing index, which is impossible. The usual star attains the dimension minimum. For completeness, its state and effect vectors are

$$
\psi_u=\frac{|0\rangle}{\sqrt2}+
\sum_{i=1}^n\frac{(-1)^{u_i}|i\rangle}{\sqrt{2n}},
\qquad
f_{i,b}=\frac{|0\rangle}{\sqrt{2n}}+\frac{(-1)^b|i\rangle}{\sqrt2}.
$$

The outer products of the $f_{i,b}$ sum to identity and the overlaps give the stated calibration. Readers may retain $u$ directly.

At $D=n+2$ define $L_i(x)=K_x\cap\ker E_{i,x_i}$. Each is zero or a line because the effect has positive expectation on $\rho_x$. Group the nonzero $L_i(x)$ by equality of lines. For a particular line $L$ let $B$ be the indices in its group. This line gives zero probability to **both** signs at every index of $B$, and nonzero probability at every index outside $B$. Thus $B$ is proper by completeness. The groups at a fixed $x$ are disjoint.

Whenever $p(x|u)>0$ and $u\ne x$, the conditional verifier state has support in every $L_i(x)$ at which $u$ and $x$ differ. Its nonzero support forces all differing indices into a single group $B$. If $n=1$ no nonempty proper group exists. For $n\ge2$ put $m=\lfloor n/2\rfloor$.

### Case A. No group anywhere has more than $m$ indices

At each $x$ the number of possible inputs is bounded by

```math
1+\sum_{B\text{ at }x}(2^{|B|}-1)\ \le\
L_n=
\begin{cases}
2^{m+1}-1 & n=2m,\\
2^{m+1} & n=2m+1.
\end{cases}
```

Indeed the largest sum fills two groups of size $m$ and, for odd $n$, one singleton. Moving one element from a smaller group to a larger one below the cap cannot decrease the sum, since $2^k-1$ has increasing increments. Unassigned indices can first be added as singletons. Hence $N=\sum_{x,u}p(x|u)\le L_n\sum_x z_x$, giving the result.

### Case B. Some word has a group $B$ of size $b>m$

A large group seems to allow many more inputs per label. Uniform sampling of the actual indices imposes a compensating constraint.

Fix the line $L$ and word witnessing this group. Vary the input freely on $B$, keeping the outside bits fixed to the witnessing word. For **each** of these $2^b$ inputs $u$, the same $L$ lies in $K_u$ because both signs vanish on $B$. At any $i\in B$ the subspace of $K_u$ with no weight there is exactly $L$, by the dimension bound and calibration on $u$.

If a reported $x$ differs from $u$ anywhere on $B$, the conditional state therefore lies on $L$ and gives **no** weight to the entire group. Yet the total probability of sampling an index in $B$ conditional on $u$ and activity is $b/n$. Thus $p(X_B=u_B|u)\ge b/n$. The corresponding sets of output labels are disjoint as $u$ varies through the $2^b$ inputs. Summing their required masses gives

```math
\frac1N\sum_x z_x\ \ge\ \frac b n\,2^{b-n}
\ \ge\ \frac{m+1}{n}\,2^{m+1-n}>\frac1{L_n}.
```

The last inequality follows by substituting the two parities. This rules out a better strategy based on a single large group, even if the rest of the group structure changes from word to word.

## 4. Attainment at both parities

Use output space $\mathbb C^{2n}$ with coordinates $(i,b)$. The retained verifier is a subspace $H$ of dimension $n+2$. Measuring by coordinate projections compressed to $H$ is a fixed complete measurement on that space. Write $h_i=y_{i,0}+y_{i,1}$ for the pair sums of an output vector $y$. Require $h$ to belong to a two-dimensional plane in $\mathbb C^n$ specified below. The sum map is surjective with kernel dimension $n$, giving $\dim H=n+2$.

Given $u$ and a nonzero allowed $h$, put $`h_i/\|h\|`$ at $(i,u_i)$ and zero at the opposite sign. This is a unit vector of $H$. Its index probabilities are $`|h_i|^2/\|h\|^2`$. A branch missing group $G$ uses an $h$ zero throughout $G$. The writer may then give all three readers a label $x$ obtained by flipping any subset of $G$ in $u$. The reader memories are just identical classical copies of $x$. They answer plus at zero and $(-1)^{x_i}$ at setting $i$. All trials pass. There is no retained branch flag.

### Even length $n=2m$

Partition the indices into $A,B$ of size $m$ each. The plane consists of vectors constant separately on $A$ and $B$. Choose either group to miss with probability $1/2$, using amplitude zero there and one on the other group. The unconditional index law at each word is uniform.

Put $p=1/(2^{m+1}-1)$. Within each branch assign **joint** mass $p$ to each nonempty subset of the missed group and $p/2$ to the empty subset. These masses sum to $1/2$ in each branch. The label $x=u$ receives total mass $p$, and each of the other allowed labels receives the same mass.

### Odd length $n=2m+1$, $m\ge1$

Take groups $A,B$ of size $m$ and singleton $C$. Put

$$
d=2^{-m},\qquad p=d/2,\qquad
\kappa=\sqrt{\frac{n(1-d)-1}{m}}>0.
$$

The plane consists of vectors constant on each group with their three amplitudes satisfying $h_A+h_B=\kappa h_C$. Use the following unnormalised triples and branch probabilities.

| Missed group | $(h_A,h_B,h_C)$ | Probability | Allowed flips |
| --- | --- | ---: | --- |
| $A$ | $(0,\kappa,1)$ | $(1-d)/2$ | All nonempty subsets of $A$ |
| $B$ | $(\kappa,0,1)$ | $(1-d)/2$ | All nonempty subsets of $B$ |
| $C$ | $(1,-1,0)$ | $d$ | Empty set and $`\{C\}`$ |

Choose uniformly among allowed flips in that branch. The singleton is sampled with probability $(1-d)/(m\kappa^2+1)=1/n$. By symmetry all other indices share the remaining probability equally. Each allowed flip has unconditional probability $p$, including the empty flip.

In both parities $X$ is uniform. For each $x$ there are exactly $L_n$ equiprobable input words, since the allowed flips form the same set at every input. All readers together hold only copies of $X$. No additional joint measurement can improve the guessing probability. This attains the bound with real effects, real preparation vectors and classical reader labels.

The guarantee concerns exact population laws. It supplies neither a finite-sample dimension certificate nor a noise tolerance. In particular a stronger promise of uniform index selection conditional on both $U$ and $X$ would force $X=U$ directly.
