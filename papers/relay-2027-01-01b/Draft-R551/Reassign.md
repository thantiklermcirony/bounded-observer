# Would the result survive a fresh choice?

**Daniel John Murray · Bounded Observer R551 · Local research edition · 1 January 2027**

[Guide](README.md) · [Start from real comparison scores](Lists.md) · [Formal result](Archive.lean) · [Calculations](reassign.py) · [Transcript](reassign.txt)

Two observers may agree because their apparatus responded to the route chosen in this trial. They can also agree because an old record predicted the route. How much success would remain if the route were reassigned while the rest of their world, including the old record, was left in place?

Two readings put exact limits on the answer. The first measures ordinary success. The second tests a complementary property of the selector just before use. A stable answer under reassignment may also come from a meter that always says yes. The experimenter must design a task where that strategy has a low score.

## 1. What is fixed across the three readings?

Let $S$ have $m\ge2$ named alternatives, $E$ include all remaining records and apparatus, and $\rho$ be their arbitrary joint state at a specified stage. Label bias, entanglement and correlations with the past are allowed. Use separate trials with the same preparation. Decide which question to ask independently of that preparation.

| Reading | Procedure |
|---|---|
| $r$ | Read $S$ in the label basis. At label $s$ use the yes effect $F_s$ on $E$. |
| $p$ | Instead test $S$ for the uniform superposition $|+\rangle=m^{-1/2}\sum_s |s\rangle$ with the specified relative phases. |
| $q$ | First shift the selector by a private uniform cyclic offset, including zero. Read it in the same basis, then apply the same rule as for $r$. |

All later operations, the scoring rule and the meter may be folded into $0\le F_s\le I$. The rule may see the final label. It must have no extra access to the offset or to which of the two response trials was chosen. Write $\rho_{ss}$ for a diagonal block and $\rho_E=\sum_s\rho_{ss}$. Averaging puts each old block at each label once. Therefore

$$
 r=\sum_s\mathrm{Tr}(F_s\rho_{ss}),\qquad
 p=\langle+|\rho_S|+\rangle,\qquad
 q=\frac1m\sum_s\mathrm{Tr}(F_s\rho_E).
$$

This is the success probability for a new independent uniform label with the old environment preserved in distribution. The value $r-q$ includes any change in the frequency of the labels. It does not identify individual causal effects. The complementary reading cannot be reconstructed from label frequencies. A coherent uniform selector and a uniform mixture have identical label frequencies and give $p=1$ and $p=1/m$ respectively.

**A necessary qualification.** The shift average can preserve coherences. A selector in $|+\rangle$ tested coherently for $|+\rangle$ survives every cyclic shift with certainty. Replacing it by a uniform mixture passes only with probability $1/m$. The independent-label interpretation above uses the label readout, or equivalently a response diagonal in that basis. The theorem for shifts below has wider scope.

## 2. The exact bounds

Put $`[x]_+=\max(0,x)`$ and define

```math
 L_m(p,r)=\frac r m+
 \frac{\big[|mp-1|\sqrt r-m\sqrt{p(1-p)(1-r)}\big]_+^2}{m(m-1)}.
```

Then the possible values are exactly

$$
 \boxed{\qquad L_m(p,r)\le q\le 1-L_m(p,1-r).\qquad}
$$

For a particular apparatus the range may be narrower. Both endpoints are possible at every $p,r$ in the unit square, even using uniform initial labels in the label basis.

| Four labels | $p$ | $r$ | Allowed $q$ |
|---|---:|---:|---:|
| Pure uniform selector | 1 | 1 | 1 |
| A perfect old copy is possible | 1/4 | 1 | 1/4 to 1 |
| No uniform component | 0 | 1 | 1/3 to 1 |
| High complementary and ordinary readings | 0.99 | 0.99 | 0.950928 to 0.9975 |

At $p=1$, $q=r$ for every $r$. At $p=1/m$ only the unavoidable contribution of the unshifted branch and its rejection counterpart remain. Zero uniform component need not be the least informative case. For two labels the antisymmetric pure selector at $p=0$ is unchanged as a density matrix by a flip.

## 3. Why it follows

The real version begins with unit vectors $z_g$ indexed by a finite group of size $m$, with $\langle z_{ag},z_{ah}\rangle=\langle z_g,z_h\rangle$, and one orthogonal acceptance projection $A$. Set

```math
 z=z_e,\quad u=m^{-1}\sum_g z_g,\quad p=\|u\|^2,\quad
 r=\|Az\|^2,\quad q=m^{-1}\sum_g\|Az_g\|^2.
```

The [comparison argument](Lists.md) obtains these vectors from integer tests on real tables. For the physical reading in section 1, purify $\rho$, translate the selector basis to obtain $z_g$ and use the real part of the inner product. The averaged translation is projection onto the uniform port. To realize any fixed effect $F$ as a projection, apply the same isometry $x\mapsto(\sqrt F x,\sqrt{I-F}x)$ to every input and retain the first summand. This preserves all input inner products. These translations and the isometry are mathematical descriptions. Implementing the port test is an additional experimental requirement.

Invariance gives $\langle u,z_g\rangle=p$ for all $g$. Set $x=\langle Az,u\rangle$. Cauchy–Schwarz on $Az-rz$ and $u-pz$ gives

$$
 (x-pr)^2\le p(1-p)r(1-r).
$$

The other $m-1$ assignments give $mx-r=\sum_{g\ne e}\langle Az,Az_g\rangle$. A second application yields

$$
 (mx-r)^2\le r(m-1)(mq-r).
$$

Use $|mp-1|r\le |mx-r|+m|x-pr|$. When $r>0$, divide by $\sqrt r$, move the first error term to the left, take its positive part and square. At $r=0$ use $q\ge0$. Applying this calculation to rejection gives the upper bound.

## 4. Realizing both ends

Choose regular simplex unit vectors $v_s$ with pairwise inner product $-1/(m-1)$ and sum zero. Take orthogonal unit vectors $a,f$ perpendicular to their span. Put

```math
 z_s=\sqrt p\,a+\sqrt{1-p}\,v_s,\qquad
 w_s=\sqrt r\,z_s+t(\sqrt{1-p}\,a-\sqrt p\,v_s)+\sqrt{1-r-t^2}\,f .
```

For the abstract problem use $A$ projecting onto $w_e$ and the displayed $z_s$. For a physical label experiment prepare $m^{-1/2}\sum_s |s\rangle z_s$ and at label $s$ project the memory onto $w_s$. The correct-label amplitude is $\sqrt r$. For every wrong label it is

```math
 \frac{(mp-1)\sqrt r+m\sqrt{p(1-p)}\,t}{m-1}.
```

Choose $t$ in $[-\sqrt{1-r},\sqrt{1-r}]$ to minimize the absolute numerator. If the coefficient vanishes, use zero. Otherwise take its root clipped to the interval. The result is exactly $L_m$. Complement the test built at $1-r$ for the other endpoint. A classical mixture of the two realizations with a flag in the apparatus fills the interval.

The [Lean proof](Archive.lean) checks the abstract bounds and explicit attaining trials for **every finite group** with at least two elements. The physical identification, mixing, inference from comparison tables and counting-statistics design are written arguments. [Compare.md](Compare.md) gives the full distribution version. It explains why checking each yes-or-no event can miss an inconsistency between the events.

## 5. What can an old notebook predict?

If $F_s$ is the effect for the notebook guessing $s$, then $\sum_s F_s=I$ and $q=1/m$. For a guess success $g=r$ the exact upper bound is

$$
 g\le\frac{(\sqrt p+\sqrt{(m-1)(1-p)})^2}{m}.
$$

For a direct proof dilate the guesses to mutually orthogonal outcomes by the isometry $x\mapsto\sum_s |s\rangle\sqrt{F_s}x$. Let $P$ project onto the uniform selector and $A$ onto agreement with the guess. Then $PAP=P/m$. When $p>0$, split the overlap of the prepared unit vector with its normalized $P$ component into agreement and disagreement parts. This gives $\sqrt p\le(\sqrt g+\sqrt{(m-1)(1-g)})/\sqrt m$. For the full stated upper bound at **all** $p$, use the complementary split instead. The normalized $A$ component has $P$ weight $1/m$ because $APA=A/m$. Splitting its overlap with the prepared vector across $P,I-P$ gives the result directly, with $g=0$ trivial.

Equality is possible. Start with $m^{-1/2}\sum_s|s,s\rangle$, project it onto $P$ and its complement, normalize each component, and combine them with amplitudes $\sqrt p,\sqrt{1-p}$. Measuring the second label gives the claimed success. In particular a perfect old copy requires $p=1/m$. If the old archive is shifted along with the selector, the equal-label state survives common translation and that conclusion fails. Many duplicate notebooks may carry one piece of information. They need not be independent witnesses.

The familiar discrimination case helps locate the result relative to [Bagan and colleagues](https://arxiv.org/abs/1708.03968). The interval also allows unrelated effects $F_s$ whose sum need not be identity. The extremizers have the [quantum pyramid geometry](https://arxiv.org/abs/0905.0510). After averaging the nonidentity vectors the optimization is a [two-pure-state test](https://arxiv.org/abs/2009.06776), as detailed in [Compare.md](Compare.md). These connections matter for evaluating originality. No claim of priority is made.

## 6. A prospective check

Here is a deliberately simple illustration with independent, identically prepared trials and fixed probabilities per procedure. Randomize the order of 400 trials of each of the three procedures for four labels. Predeclare a flag only if both the port and ordinary tests pass 400 times each and reassigned success is at most 369 of 400. No retries or excluded outcomes.

If either first probability is below 0.99, the corresponding perfect run has probability at most $0.99^{400}$. If both are at least 0.99 the lower formula is nondecreasing in both arguments in this corner, so $q\ge0.950928$. The last binomial tail is at most 0.008949. A conservative union bound is below 0.04485. [Reproduce the arithmetic](reassign.txt). This illustration has little power unless the first two probabilities are very close to one. It tests the combined preparation, readout, isolation and statistical assumptions. It cannot by itself attribute a failure to one of them.

A platform that makes the same answer repeatedly during a single reversible cycle has not supplied 1,200 independent trials. [Closed.md](Closed.md) models that issue explicitly. For a different targeted question with conditional bounds across launches see the [late echo](Check.md). The echo probability is a different observable from $p$ here.

No physical measurements have been taken for this edition.
