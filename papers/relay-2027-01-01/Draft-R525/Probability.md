# How many comparisons fix a probability?

**Daniel John Murray · R525 · From finite records to a selected Born probability**  
[Guide](README.md) · [Mark test](Marks.md) · [A Bell experiment](Bell.md) · [Calculations](menus.py) · [Results](menus.txt)

## What we set out to remove

R524 used a familiar rule to translate an operation into a probability. Here we ask what a reader would actually have to compare to force that translation for **one selected event**. The answer can be finite even though the larger theory contains continuous quantities. Rational and irrational targets behave differently.

This paper counts distinct mathematical settings and constraints. It leaves the precision of the controls, the number of repetitions to estimate a frequency and the hardware needed to implement a mark as separate resources. All conclusions are conditional on the stated operations and consistency premises.

## 1. What is granted

Work in a nonzero finite complex representation of the [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257), or simply in the finite matrix model. Take a specified experiment on a fixed preparation. A list of two or three flagged paths $B_i$ can be used when it is physically available and

$$
\sum_i B_i^\dagger B_i=I.
$$

This can be checked by a scalar return test in [Marks](Marks.md). A reversible implementation uses the isometry $v\mapsto \sum_i B_i v\otimes|i\rangle$, extended to a unitary after adding a blank flag. Its calibration and the flag are resources. The matrices needed for a given construction may lie outside the original path set. The existence of a matrix representation alone does not grant the corresponding controls.

Assign a number $p(B)\in[0,1]$ to each specified path. Reusing the identical operation with a different set of alternatives gives the same assigned number. Repeated entries count as separate flags with the same number. Each listed sum of numbers equals one, or differs from one by at most $\epsilon$ for a robust comparison. If repeated physical implementations differ from their common assigned number by at most $\tau$, normalizing the actual probabilities implies $\epsilon\le 3\tau$ can be used. This is an operational consistency premise about observed probabilities. No hidden predetermined answers are assumed.

For a selected contraction $B$ in dimension $n$, write $E=B^\dagger B$ and $`t=\mathrm{tr}\,E/n`$. We want a finite prescription forcing $t$ as an average over specified inputs. We do not assume a formula for $p(B)$ or an unbiased initial state.

## 2. A scalar with a finite denominator

Let $`f(s)=p(\sqrt{s}\,I)`$ for the scalar filters used below, $0\le s\le1$. A pair with effects $(s,1-s)$ and a triple with effects $(u,v,1-s)$ give

$$
|f(u)+f(v)-f(s)|\le2\epsilon,\qquad s=u+v\le1.
$$

For $u+v\ge1$, set $s=u+v-1$. Use the two complementary pairs for $u,v$ and the triple $(1-u,1-v,s)$. This gives $|f(u)+f(v)-1-f(s)|\le3\epsilon$. Also $|f(0)|\le2\epsilon$ from $(0,0,1)$ and $(0,1)$. Every entry here denotes the square of the scalar amplitude.

For $t=m/q$ in lowest terms, produce $q$ copies of $t$ by doubling and adding following the binary digits of $q$, reducing modulo one at every step. End at zero. There are at most $2\lfloor\log_2 q\rfloor$ additions. Each needs at most three settings. The same smaller certificate can be used twice when doubling.

Subtract the scalar value at each step, writing $d(s)=f(s)-s$. Unfolding the reused calculation into a tree with $q$ leaves gives at most $q-1$ local errors. Thus $|q d(t)|\le3(q-1)\epsilon+2\epsilon$ and **$|f(t)-t|\le3\epsilon$**, independent of the denominator. The target 1 is also covered by the complementary pair for zero. For exact normalization this forces every selected rational value using at most $2+6\lfloor\log_2 q\rfloor$ settings.

For any real target instead use $s_0=t$, $s_{j+1}=2s_j\bmod 1$. Since $|2d(s_j)-d(s_{j+1})|\le3\epsilon$, after $m$ such steps

$$
|f(t)-t|\le 3\epsilon+2^{-m}.
$$

### Finite exactness has a limit

An exact finite list of these probability constraints is a rational polytope. Identify repeated path names. Each normalization row has nonnegative integer entries with sum at most three. If the polytope is nonempty and fixes an individual probability, a vertex gives that same value. Select independent tight rows at that vertex, including box faces. By Cramer's rule and the determinant bound by row lengths, the reduced denominator is at most $3^s$ with $s$ normalization rows. Thus exact irrational individual probabilities are impossible with these constraints alone and rational denominators cost at least $\log_3 q$ settings. For a fixed rational average an additional denominator factor from the averaging weights can appear. Constraints with specified irrational probabilities would change the question.

Only binary lists leave a large ambiguity. One can assign $p(B)=g(\mathrm{tr}(B^\dagger B)/n)$ with $g(x)=x^2/(x^2+(1-x)^2)$. All binary sums pass, and adjoints receive the same probability. The one-third effect gets one fifth. Three copies of it in a single list expose the disagreement. This claim concerns the allowed normalization comparisons. Larger theories can add sequential restrictions.

## 3. A fixed schedule independent of the target

Before choosing $B$, fix the following $N=n^2$ input rotations. In a chosen basis let $X$ cyclically shift the labels and let $Z$ multiply label $j$ by $\exp(2\pi i j/n)$. Use each $U=X^a Z^b$ once per balanced block, $`0\le a,b<n`$. The average of $U^\dagger E U$ is $tI$. Summing phases kills every off-diagonal entry, then the shifts average the diagonal. This is an identity of matrices. It supplies no probabilities. An abstract finite group version is checked in [Mix](Mix.lean).

Let $b$ be the arithmetic average of the assigned probabilities $p(BU)$, using the same source for every rotation. Operations with memory of the schedule require additional controls. We can impose the required comparison **without identifying any two of these probabilities with each other**.

For any two paths $A,D$, choose a path $C$ with $C^\dagger C=(A^\dagger A+D^\dagger D)/2$, for example the positive square root. Let $A'=A/\sqrt2$, $D'=D/\sqrt2$ and $Z_J=(I-J^\dagger J)^{1/2}$. Use six lists.

| Binary | Ternary |
|---|---|
| $A,Z_A$ | $A',A',Z_A$ |
| $D,Z_D$ | $D',D',Z_D$ |
| $C,Z_C$ | $A',D',Z_C$ |

Subtracting the shared complements proves

$$
|p(C)-(p(A)+p(D))/2|\le4\epsilon .
$$

Take $h=\lceil\log_2 N\rceil$ and $M=2^h$. Start with all $BU$ as leaves and pad to $M$ with extra copies of $\sqrt t I$. Build a balanced tree using the six lists at each join. The root is $\sqrt t I$. When $n=1$ and $B$ may have a phase, first identify it with $\sqrt t I$ by using the same complement in two pairs, at most $2\epsilon$ extra. In dimensions $n\ge2$ the last joining step already selects the scalar. The mean probability can shift by at most $4\epsilon$ per level. The padding leaves all share the root's assigned value. Therefore

$$
|b-t|\le(4hM/N+3)\epsilon+\delta
\le(8h+3)\epsilon+\delta,\qquad n\ge2,
$$

where $\delta=0$ for a rational target using the addition certificate and $\delta=2^{-m}$ for the $m$-step approximation. The tree costs at most $6(M-1)$ comparison lists in addition to the scalar tests. Every specified identity is a finite comparison. The input schedule, unlike the auxiliary filters, can be fixed before the event is selected.

The inference is about a balanced reference experiment. A single unknown input need not have this probability. No continuum of alternative measurements or prior density matrix for that input was invoked. The finite controls include square roots and calibrated mixtures with known path amplitudes. A change in which paths can actually be built can invalidate the construction.

## 4. Preparing a state and asking a question

A filter $Y$ with nonzero average success prepares the input to a subsequent operation $B$. To treat the observed successive branch as the same path as $BY$, require that their assigned probabilities agree. Keep every failed preparation in the denominator of the raw count. Apply the balanced test to $Y$ and to $BY$ using the same schedule. At exact calibration, when both values are forced, the conditional probability is

$$
\frac{\mathrm{tr}(Y^\dagger B^\dagger B Y)}{\mathrm{tr}(Y^\dagger Y)}
=\mathrm{tr}(\rho B^\dagger B),\qquad
\rho=YY^\dagger/\mathrm{tr}(YY^\dagger).
$$

If the two estimates each differ from their target by at most $e$, the error in the ratio is at most $2e/(a-e)$ where $a=\mathrm{tr}(Y^\dagger Y)/n>e$. A rare preparation can make the comparison costly. If a unitary and filter realization of $\sqrt\rho$ is available, this covers an arbitrary selected density matrix. Finite exactness applies when the required numbers are fixed by the finite comparisons. Convergence at arbitrary precision requires a family of increasingly precise experiments.

### The shorter route for a pure herald

If $Y=H$ is a rank-one projector, $(BH)^\dagger BH=t_H H$ for $t_H=\mathrm{tr}(H B^\dagger B)$. Every scalar comparison can now be made **inside** $H$ by replacing $sI$ with $sH$ and using the full complementary effect $I-sH$. For addition without carry the same pair and triple suffice. For a carry one can instead build both $m$ and $q$ by ordinary additions of $H/q$ up to $H$. This exact calculation forces $m/q$ after a successful herald for any nonzero starting chance. It avoids choosing an unbiased input. [The 19-setting Bell score](Bell.md) is the worked example, including the physical transfer assumptions and their sharp error threshold.

## 5. An appealing shortcut and its price

Here is a second derivation that initially appeared to use only six additional settings for any dimension. Order the eigenvalues $e_i$ of $E$ so that each next centered increment $e_i-t$ opposes the sign of the cumulative sum whenever it is nonzero. There is always such an increment until the sum returns to zero. With zero running sum take any remaining increment. All partial sums stay between $\min e_i-t$ and $\max e_i-t$. Shift them by their minimum to obtain numbers $h_i$ between zero and one. With cyclic indexing $e_i+h_{i-1}=t+h_i$.

In that basis take $Y$ mapping vector $i+1$ to $\sqrt{h_i/2}$ times vector $i$. Then

$$
E/2+Y^\dagger Y=tI/2+YY^\dagger\preceq I.
$$

Use the two splitting pairs and triples from section 3 for $B$ and $\sqrt t I$. Add two triples with respective first two entries $(B/\sqrt2,Y)$ and $(\sqrt{t/2}I,Y^\dagger)$ and the same third entry completing the lists. This yields

$$
|p(B)-f(t)-2[p(Y^\dagger)-p(Y)]|\le8\epsilon .
$$

**The weak point is the choice of state.** For an ordinary state $\rho$, the difference $2[p_\rho(Y^\dagger)-p_\rho(Y)]$ is precisely $\mathrm{tr}(\rho E)-t$. Requiring this chosen echo to have no bias can be equivalent to requiring the answer we were trying to establish. We retain the identity as a diagnostic. The main derivation uses the fixed balanced schedule or a pure herald. For the self-commutator context see [Nagy](https://arxiv.org/abs/math/0408435).

## 6. Prior work and checks

Generalized Gleason theorems by [Busch](https://arxiv.org/abs/quant-ph/9909073) and [Caves et al.](https://arxiv.org/abs/quant-ph/0306179) establish probability rules under consistency across generalized measurements. [Hrushovski and Pitowsky](https://arxiv.org/abs/quant-ph/0307139) address finite constructions and approximation. [Shrapnel, Costa and Milburn](https://arxiv.org/abs/1702.01845) study probability assignment to processes and updating. The present calculation gives explicit finite normalization lists, resource counts and errors for selected targets. We make no priority claim.

[menus.py](menus.py) produces exact linear certificates whose weighted normalization rows isolate the target probability. It also checks non-diagonal matrices and the balanced trees, with the matrix construction tested numerically and the row calculations done with rational arithmetic. [Output](menus.txt) · [Lean inventory](Kernels.md). Neither empirical validation nor implementation of the required controls is supplied by these tests.
