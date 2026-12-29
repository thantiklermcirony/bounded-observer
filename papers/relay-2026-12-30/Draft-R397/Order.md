# Can the observer check the reconstruction from inside?

**Daniel John Murray · Bounded Observer R397 · General decision theorem · 30 December 2026**

[What a pass implies](Spectrum.md) · [Examples and failures](Tones.md) · [Supporting ring identities](Order.lean) · [Chronological calculation](order.py) · [Log](order.txt)

This result drops the chosen harmonic profile, the restriction on simultaneous changes, the specified frequency list and the dimension bound. It replaces them by an observable algebraic test. It retains finite dimension, a common time standard, an exactly reproducible tracial preparation and ideal projective measurements. No precision or efficiency guarantee is implied.

## 1. Statement

Suppose that $m$ commuting binary signs $Q_i$ on a finite complex quantum system evolve as $Q_i(t)=e^{itH}Q_i e^{-itH}$ for an unknown fixed Hermitian matrix $H$. Use binary Lüders reads with their outcomes retained. Equal-time commutation and projectivity can also be checked first under the instrument assumptions of [Pair](Pair.md). Write $\tau$ for normalized trace throughout this paper.

For the proof introduce anticommuting Hermitian signs $\gamma_i$, and set $a_i(t)=Q_i(t)\otimes\gamma_i$. Consider the condition

```math
 \boxed{[\{a_i(s),a_j(t)\},a_k(u)]=0\quad
             \text{for all labels and all real times}.} \tag{C}
```

The auxiliary letters specify the test and need no physical hardware.

There is an **adaptive finite procedure using only probabilities of chronological records of at most six binary outcomes per setting** deciding (C). Here a probability is an exact number. The number of different settings is finite for each input model but can depend on its unknown dimension. No promise that (C) holds is required. A pass is equivalent to the stationary Clifford representation described in [Spectrum](Spectrum.md), including direct sums, energy offsets and multiplicities. A failure rules out that representation for these questions and dynamics. The energy spectrum by itself can still agree with that of a quadratic model.

## 2. Learn a finite span and stop

Use the real inner product $\langle X,Y\rangle=\tau(XY)$ on Hermitian matrices. It is faithful. For each label $i$ measure the two-answer correlation $f_i(t)=\tau(Q_i Q_i(t))$. This is even by cyclicity. The inner product of any two translates of the same sign is $f_i$ of their time difference. Pick two positive times $v,w$ of irrational ratio. At order $n$ use the delays

```math
 T_n=\{pv+qw:p,q\ge0\text{ integers},\ p+q\le n\}.
```

Compute the Gram ranks for $T_n,T_{n+1}$ from these correlations. Stop separately for each label as soon as the ranks agree. This happens since the ranks increase weakly and are bounded by the finite real dimension of Hermitian matrices. If equality occurs, the real span of the earlier list is invariant under both forward translations. These are isometries, hence bijective on this finite span. Integer combinations of the two delays are dense in the real line. The span is closed and the motion continuous, so **every** translate belongs to it. Choose a basis of actual translates by retaining independent columns.

By trilinearity, checking (C) on all basis triples suffices. A basis for each label separately avoids confusing letters even if some physical signs agree. The checks below are made in the order given. The first row is a prerequisite for the third.

## 3. Three tests

Write $A=Q_i(s),B=Q_j(t),C=Q_k(u)$, $X\circ Y=(XY+YX)/2$, $`\|X\|_2^2=\tau(X^\dagger X)`$. A test passes when the indicated squared norm is zero. Removing the auxiliary letters gives exactly three cases.

**Same first two labels.** If $i=j$ the test is $[A\circ B,C]=0$. For $X=A\circ B$ its squared norm is

```math
 4(\|X\|_2^2-\|C\circ X\|_2^2).
```

This follows by expanding and using $C^2=I$.

**Three distinct labels.** The test is $[[A,B],C]=0$. Its squared norm is

```math
 16\|A\circ(B\circ C)-B\circ(A\circ C)\|_2^2 .
```

**A repeated outer label.** If $i\ne j$ and $k$ equals either of them, swap $A,B$ if necessary so $k=i$. The auxiliary product $\gamma_i\gamma_j$ anticommutes with $\gamma_i$. The test is $`\{[A,B],C\}=0`$. The first row already ensures that $A\circ C$ commutes with $B$. Under just this condition its squared norm is

```math
 \boxed{4\left(1-\langle ABA,B\rangle+\langle ABA,CBC\rangle
       -2\|A\circ C\|_2^2+\langle ACA,BCB\rangle\right).} \tag{1}
```

For the last formula put $D=[A,B]$. Then $`\|DC+CD\|_2^2=-2\tau(D^2)-2\tau(DCDC)`$ and $\tau(D^2)=2\langle ABA,B\rangle-2$. In the second term the two negative words each have trace $\langle ACA,BCB\rangle$. The two positive words are conjugate in trace. One of them gives

```math
 \tau(ABCABC)=\tau(AB\{C,A\}BC)-\tau(ABACBC)
             =2\|A\circ C\|_2^2-\langle ABA,CBC\rangle.
```

The second equality commutes $`\{C,A\}`$ past $B$, cancels $B^2$ and uses cyclicity. This proves (1). [Order.lean](Order.lean) checks the underlying ring expansions. The trace argument and the reduction to physical records are written proofs.

## 4. All terms come from forward measurements

Each required Hermitian vector is a linear combination of chains $L_{X_1}\cdots L_{X_p}I$ with $L_X Y=X\circ Y$ and $p\le3$. In particular $ABA=2A\circ(A\circ B)-B$. Each $L_X$ is self-adjoint for the trace inner product. Hence an inner product of two such chains is the trace of one chain of length at most six, with the first list reversed. For a chronologically ordered list of Heisenberg signs, this trace is precisely the mean product of all read outcomes. Indeed the read map weighted by its sign sends an effect $Y$ to
$$
 \frac{I+X}{2}Y\frac{I+X}{2}-\frac{I-X}{2}Y\frac{I-X}{2}
   =X\circ Y .
$$

The lists in the algebra can be out of time order. For each successive position choose a translated copy of that label's basis with all its times later than all the times in the preceding position. It remains a basis of the same span by section 2. Expand the desired earlier sign in this later basis by solving its Gram system. Every entry and right hand side is supplied by two-read correlations at nonnegative delays. Multilinearity now writes the chain as a linear combination of chronological means. Negative coefficients are applied to means in the analysis. The device is never run backwards and the apparatus never implements a negative probability.

This proves finite decidability with exact probabilities. It does not supply the exact rank of a noisy table. Near-dependent columns may make the coefficients very large. Two incommensurate delays and exact timing are mathematical inputs. The reset state and the cost of all preparations, measurements and storing the estimates matter if the procedure is to be implemented.

## 5. A failure hidden from the first two tests

Take $Q_1=Z_1,Q_2=Z_2$ and $H=(Z_1+X_1+Y_1X_2)/\sqrt3$. The three terms anticommute and $H^2=I$. For either sign the odd part of $H$ squares to a scalar (respectively $2/3$ and $1/3$). Expanding $e^{itH}$ gives a scalar same-label anticommutator at every pair of times. There are only two labels. Yet (1) for $A=Q_1(0),B=Q_2(\pi/4),C=Q_1(\pi/2)$ equals $128/27$ by Pauli multiplication. The last test is essential.

The [replay](order.txt) obtains ranks 1, 3, 3 and reconstructs the last number as 4.740740741 from 1,800 ordered product means in a synthetic example. This count excludes calibration and repeats needed to estimate a mean. The calculation also checks all 729 triples built from three times and three labels of [the asymmetric example](Tones.md). Neither example constitutes a measurement of nature.
