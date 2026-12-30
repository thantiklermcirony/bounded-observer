# How many detectors does a complex return need?

**Daniel John Murray · Bounded Observer R413 · 30 December 2026 · Mathematical draft for review**

[Two clocks](index.html) · [Study guide](README.md) · [Formal proof](Orientation.lean) · [Log](Orientation-log.txt) · [Calculation](orientation.py) · [Output](orientation.txt)

An observer may have a clock and a working interference experiment yet see only half of a complex number. Waiting longer need never expose the other half. In the particular measurement interface below, one extra way to **combine** journeys recovers the whole missing table up to one common reversal of orientation. This is a precise example of a change in what the observer can do altering what the observer can know.

## 1. Two honest clocks that never disagree in one reading

Take two unitary clocks of dimension two with normalized trace returns. Their steps are $U=e^{i\theta}I$ and $V=\mathrm{diag}(e^{i\theta},e^{-i\theta})$. Include adjoints. Every word has a signed tick count $j$. Its two returns are $e^{ij\theta}$ and $\cos(j\theta)$. The real readings, including their binary interference statistics, agree for every possible word. Adaptive repetition on fresh launches gives identical distributions by conditioning on the past. Both satisfy the full exchange law at raw mass two.

A second real measurement can separate them. Interfere two independent copies together against the same bypass, asking for the real part of the **product** of their returns at the same tick. This gives $\cos(2j\theta)$ versus $\cos^2(j\theta)$, differing in magnitude by $\sin^2(j\theta)$. At a quarter turn the first answer is $-1$ and the second is zero.

Measuring each real part separately and multiplying the results loses this information. Nor does concatenating two commands on one system generally produce the product of the two traces. The physical resource here is coherent control of **both** independent systems on the same branch or a mathematically equivalent observable. A protected phase standard measuring the imaginary quadrature directly is another resource. See [Timing](Timing.md) for the assumed bypass and its costs.

## 2. What the two real measurements determine

Write $z_w=a_w+i u_w$. For any index set of journeys measure

```math
 a_w=\mathrm{Re}\,z_w,\qquad
 B_{wv}=\mathrm{Re}(z_w z_v).
```

Then $a_w a_v-B_{wv}=u_w u_v$. This is the real contribution of the identity-permutation product in the two-traveller table. The reconstruction itself uses no positivity assumption on exchanges. A finite exact input has some complex lift precisely when $aa^\top-B$ is real symmetric positive semidefinite of rank at most one. Factor it to recover the imaginary vector up to one simultaneous sign. Equivalently, if a diagonal entry is positive, take its positive square root as an anchor and divide the corresponding column by it. If all vanish, the imaginary vector is zero. Once an anchor is identified only that column is needed. A single externally oriented imaginary reading on the anchor resolves the remaining ambiguity.

All real observations made out of real-coefficient products are invariant under simultaneous conjugation. They cannot select that sign. Both the exchange property and the rank results are invariant too, since entrywise conjugation preserves positivity of Hermitian matrices. With known raw idle mass, rescale the reconstructed finite table and apply [Extension](Extension.md) to either lift. Include both lifts if predicting an oriented result. A rank-one factor alone does not guarantee words respect adjoints, positive kernels or the exchange law.

[Hardy and Wootters](https://arxiv.org/abs/1005.4870) study how pairwise measurements can restore information in real-vector-space quantum theory. The present question concerns a complex return function with restricted real measurements. We do not infer that the underlying state space is real.

## 3. A sharp error bound for the missing half

Let $u,v$ be the imaginary parts of two candidate lifts. Suppose
$$
 |u_i u_j-v_i v_j|\le d\quad\text{for every selected pair }i,j,\qquad d\ge0 .
$$
Here every ordered pair on the selected list, including the diagonal, is covered. Then

```math
 \boxed{\min_{\sigma=\pm1}\|u-\sigma v\|_\infty
       \le \sqrt{(1+\sqrt2)d}.} \tag{1}
```

This constant is best possible, even on a list of just two unitary commands with two-dimensional trace models and all single-command real readings identical.

Put $h=u-v,\ k=u+v,\ E=uu^\top-vv^\top$. The two products $h_i k_j$ and $h_j k_i$ have sum $2E_{ij}$ and product $E_{ii}E_{jj}$. Hence $t=|h_i k_j|$ satisfies $t^2\le2dt+d^2$, so $t\le(1+\sqrt2)d$. If any $|h_i|$ exceeds the square root in (1), every $|k_j|$ is below it. This gives a common sign even for an infinite index set. [Lean](Orientation.lean) verifies the real product identity, exact sign statement, minor estimate and uniform bound with the displayed constant.

For the sharp example let $b=\sqrt2-1$ and $`0<c\le1`$. In the first model choose two diagonal unitaries. Their two entrywise sines are $(c,-bc)$ and $(bc,c)$, taking the principal arcsines. In the second model conjugate the first diagonal entry of **each** command. The real parts of all words still agree. On the two selected commands $h=c(1,b)$ and $k=c(-b,1)$. The diagonal product errors have magnitude $bc^2$ and the off-diagonal one is $(1-b^2)c^2/2=bc^2$. Either sign costs $c$. This attains (1). Additional joint measurements on longer words may supply further constraints.

If normalized returns have modulus at most one, two candidate real lists differing by at most $e$ and product tables differing by at most $f$ give $d=2e+f$ by the triangle inequality. For candidates on opposite sides of one experimental interval, use its full width. For an anchor of magnitude $M>0$ in one model select the sign making anchor signs agree. The anchor difference is at most $d/M$. If $M$ bounds the magnitudes in **both** lists, comparison of its row gives the stronger linear bound $2d/M$ everywhere. Small imaginary parts explain the loss of a square root in (1).

## 4. Count the ambiguity when only single real returns are available

For full-law accounts the starting ambiguity is particularly simple. Decompose a finite star representation into distinct irreducibles with integer multiplicities. Conjugation of the matrices pairs irreducible types, with some types fixed up to equivalence. Taking twice the real part of its trace is the ordinary trace of the direct sum with its conjugate.

Equality of ordinary traces on all words implies equal multiplicities. Indeed in the simultaneous algebra of both representations take the distinct irreducible blocks. The image spans their full direct sum by the finite-dimensional double commutant argument in [R411](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Weights.md). Testing a minimal projection in each block reads its multiplicity. Equality on words gives equality on that projection by complex linear extension of the **doubled** traces.

Thus all single real readings fix every self-conjugate multiplicity and the total $m_j$ in each two-element conjugate pair. With a fixed command alphabet and no extra orientation constraints, exactly
$$
 \prod_j (m_j+1)
$$
different complex return functions remain. Distribute each total arbitrarily between its two conjugate types. The two-clock example has three possibilities, the two senses of uniform rotation and the balanced pair. All real product readings leave at most two possibilities globally. This describes an observational ambiguity of trace models. It supplies no preferred arrow of time or direction of physical space.
