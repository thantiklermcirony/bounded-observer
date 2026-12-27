# When an unread record changes the explanation

**Daniel John Murray · The Bounded Observer · R282 · Research draft**

[Overview](README.md) · [Physical implementation](Instrument.md) · [Local experiment](Test.md) · [Reproduction](Checks.md)

Suppose three paths leave different records outside a detector. What must the outside world be able to learn before the detector loses its ability to distinguish our source from a simpler one?

For one finite experiment the answer has three exactly equivalent forms. An outside reader with full access to the pure records could **always rule out one path**. The three observed overlaps obey a sharp inequality. And one fixed, adaptive Gaussian instrument can reproduce every specified detector outcome at its actual rate. The reader need never conduct that measurement. The possibility of obtaining this information is enough.

## 1 · Specify what the observer keeps

An unknown single excitation occupies three degenerate paths with unit amplitude column $(x,y,z)$. There is no message telling the source which input was chosen. Observe two fermionic doublets $A_0,A_1$ and $B_0,B_1$, costing one and three energy units per particle respectively. A pair of occupied spectators can shift all the energies by ten. The labels AA, AB, BB describe two particles. Empty and full mean zero and four in the detector. A hard upper cutoff can remove BB and full, with the other named even outcomes transmitted intact.

Take the explicit source of [the dynamical construction](Motion.md). Its three AB amplitude columns in order $00,01,10,11$ are

```math
 T=\frac12\begin{pmatrix}
 1&0&0\\0&1&0\\0&1&0\\0&0&1
 \end{pmatrix}.
```

The simultaneous construction realizes equal nonnegative overlaps. For a general complex Gram, first apply rail-controlled, number-preserving rotations of a degenerate marker as in [the action model](Capacity.md), including relative path phases if needed. Use the unmarked source pulse afterwards. Each column $i$ leaves a unit vector $m_i$ in an unread register, common to both alternatives within the second column. Use $G_{ij}=\langle m_j|m_i\rangle$, the transpose of the conventional column Gram. Conjugating all entries does not change the criterion. For any input density matrix $X$ the observer records

$$
 R=T(G\circ X)T^\dagger,\qquad c=(X_{11}+X_{22})/4,\qquad a=0.
$$

Here the circle denotes entrywise multiplication. The trace of $R$ is the absolute AB probability, $c$ is the empty probability and $a$ the AA probability. Each start is in the denominator. The remaining probability has a single unclassified label. We do not record its composition or cross-sector coherences. [Separating single-particle events](Test.md) changes the theorem.

The rival uses a fixed preparation instrument with pure Gaussian branches after refinement, followed by the same cutoff. Classical randomization, pairing rotations and measurements inside the rival are permitted. This gives it access to external work. On every branch the four-mode pure even amplitudes obey

$$
 w z_f = u v-\det M ,
$$

where $w,u,M,v,z_f$ are empty, AA, the reshaped AB entries, BB and full. Each is linear in the input before normalization. This is the four-mode Gaussian condition from the pair-creation Pfaffian or the invariant of the even spin representation. [Bravyi](https://arxiv.org/abs/quant-ph/0404180) and [Oszmaniec, Gutt and Kuś](https://arxiv.org/abs/1406.1577) give background. Refining individual unused occupations preserves the pure Gaussian condition. An arbitrary coherent projection inside a retained sector is a different resource.

## 2 · Equivalence theorem

Put $r=|G_{12}|,\ s=|G_{13}|,\ t=|G_{23}|$. For the stated experiment the following are equivalent.

1. A single rival matches the observations at the actual rates for all inputs.
2. The same is possible at some common positive multiplier on all named blocks.
3. $G$ is a sum of outer products of three-entry vectors with at most two nonzero entries each.
4. A measurement of the entire marker can name a path that certainly did not occur on a basis input. No inconclusive outcome is permitted.
5. The measured magnitudes satisfy
$$
 r^2+s^2+t^2+2rst\le1.
$$

Equivalently the three angles $\arccos r,\arccos s,\arccos t$ sum to at least $\pi$. This is an angle in the space of quantum rays. It is not a determination of the curvature of physical space. For equal magnitudes $v$, the allowed range is exactly $0\le v\le1/2$.

The connection between 3 and 4 is established quantum state exclusion, or antidistinguishability. See [Johnston, Russo and Sikora, Quantum 9, 1622 (2025)](https://quantum-journal.org/papers/q-2025-02-04-1622/) and the earlier [compatibility analysis of Caves, Fuchs and Schack](https://doi.org/10.1103/PhysRevA.66.062111). The application here joins that criterion to a particular censored fermionic channel and constructs the rival at full rate. No claim of priority for state exclusion or its three-state boundary is intended.

### From a fixed instrument to two-entry vectors

The first implication is immediate. On basis inputs the AB block is supported on one ray. A sum of positive matrices can have that support only if every nonzero component does. The absence of AA also holds branch by branch. After factoring out half the square root of the common multiplier, each AB column family must therefore be

$$
 (p x,\ q y,\ q y,\ h z)^T.
$$

The Gaussian equation requires that $q^2y^2-phxz$ be a product of two linear forms. The symmetric matrix has rank three if $p,q,h$ are all nonzero. A product of linear forms has rank at most two. Thus at least one coefficient vanishes. Equality of the AB channel on every input fixes $G=\sum_j v_j v_j^\dagger$ with $v_j=(p_j,q_j,h_j)^T$. In fact the three basis results and tomography on just $(1,1,1)/\sqrt3$ suffice. The latter gives $G=3T^+R(T^+)^\dagger$ at the original rates since $T$ has full column rank. With common scale $\eta$ the same expression yields $\eta G$. Divide by the common diagonal to recover $G$.

[Lean](Record.lean) verifies the coefficient obstruction in **pair_support** by direct complex polynomial evaluation. For continuous mixtures the finite list of zero-probability conditions holds almost everywhere. Grouping contributions by their missing coordinate gives three positive two-by-two blocks and therefore a finite decomposition.

### From vectors to a measurement and back

Factor each exclusion effect into rows. Their stack is an isometry because the effects sum to the identity. Acting on the marker columns gives rows with a zero on the excluded label. Their Gram is exactly the required sum with our orientation. Conversely stack the two-entry vectors as rows, without conjugating. The resulting columns have the same ordinary Gram as the marker columns. The linear map taking one set to the other is an isometry on their span, even if they are dependent. Read the row index and announce any zero position in that row. Complete the measurement arbitrarily outside the span. This construction requires access to any purifying record. A reader holding only a mixed fragment may be unable to perform it.

### From the decomposition to the inequality

Assign each row to an edge of the triangle containing its support, breaking ties arbitrarily. Write $a_1,b_2$ for the diagonal budgets for edge 12 at vertices 1,2, and $d_3$ for the budget at vertex 3 on edge 13. For brevity write them as $a,b,d$ here. Unit diagonals and positivity give

$$
 0\le a,b,d\le1,\qquad
 r^2\le ab,\quad s^2\le(1-a)d,\quad t^2\le(1-b)(1-d).
$$

These conditions also suffice. Make one Hermitian two-by-two block per edge with those diagonal resources and the prescribed complex off-diagonal. Each is positive and factors into edge vectors. All three phases can be chosen independently.

The identity

$$
 1-ab-(1-a)d-(1-b)(1-d)=a(1-b)d+b(1-a)(1-d)
$$

bounds the residual below by $2rst$ using the arithmetic-geometric mean. For the converse, when $r>0$ and at least one of $s,t$ is positive, use

$$
 a=\frac{r(t+rs)}{s+rt},\qquad
 b=\frac{r(s+rt)}{t+rs},\qquad
 d=\frac{s(s+rt)}{1-r^2}.
$$

The inequality forces $r<1$ here. The first two edge products are exact and $d+t(t+rs)/(1-r^2)\le1$. If $r=0$, use $a=b=0,d=s^2$. If only $r$ is positive, use $a=b=1,d=0$. The full scalar equivalence including these boundaries is [machine checked](Record.lean) in **packed_iff**. The identity

$$
 1-r^2-s^2-t^2-2rst=(1-r^2)(1-s^2)-(t+rs)^2
$$

and the cosine addition rule give the angle criterion. For equal magnitudes the residual factors as $(1+v)^2(1-2v)$.

### Back to one actual device

[The instrument proof](Instrument.md) synthesizes the branch vectors at the original absolute rates. It supplies the missing implication from 3 to 1. Merely preparing a separate state for each input would not prove this.

## 3 · How much information is enough?

For a uniform label, any perfect exclusion outcome leaves at most two labels possible. Its mutual information is therefore at least $\log_2(3/2)=0.58496$ bits. The symmetric boundary has an exclusion reading attaining this lower bound, with each output leaving two equiprobable labels. Identifying the original label is a different task.

A larger information value can still fail. Let the first two marker states both be $|0\rangle$, the third $|0\rangle/4+\sqrt{15}|1\rangle/4$. Measuring in that basis gives about **0.784 bits** yet the residual is $-1/4$, so perfect exclusion is impossible. [Arithmetic](information.txt)

The sum of overlap magnitudes is also insufficient. The physically allowed positive real triple $(0.8,0.5,0.2)$ has sum 1.5 but residual $-0.09$. The exact triangle catches this case. [Marker replay](gram.txt) checks 1,609 triples, including rank loss, asymmetric overlaps and complex phases.

The conclusion concerns the observational equivalence of two specified explanations. Even above the boundary an individual preparation may still admit its own Gaussian explanation. Below it an interacting emitter can still be the actual cause. The test says what the retained evidence can force.
