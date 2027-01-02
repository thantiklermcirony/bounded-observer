# Two complementary clock readings suffice

**R578 · A change in what an observer reads**  
[Clock model](Rates.md) · [Matrix proof in Lean](Dual.lean) · [Compiler report](Dual-log.txt) · [Tests](rates.txt)

The scalar clock comparison in [the sharp counting theorem](Few.md) can need many settings. The observer can save settings by measuring a second quantity at each. This requires a different physical capability. We spell it out because counting observations without counting the instrument can conceal almost the entire cost.

## 1. Two tests per direction, irrespective of the number of masses

Absorb a small nonzero tilt into $B$ so $`b=\|B\|_{\rm op}<1`$. Take $M$ Hermitian and invertible, $B$ traceless Hermitian, and $Y=I+B$ or $I-B$. Read the two dimensionless numbers

```math
 a(Y)=\frac{\mathrm{tr}(Y^{-1}M Y^{-1}M)}{\mathrm{tr}\,M^2},
 \qquad r(Y)=\frac{\mathrm{tr}(Y M Y M)}{\mathrm{tr}\,M^2}.
```

The first is the mean-square clock response normalized by its rest value. The second is the analogous response using the inverse metric of the pencil as its weight. It can also be obtained from a trace overlap of the two known operations $M$ and $YMY$. Neither access to $Y^{-1}$ as a second pencil weight nor the overlap is free. Both responses require a common rest reference or a verified relative scale. They need a calibrated simulator, matrix reconstruction, or a justified physical implementation. Ordinary reversal of the direction gives $I-B$ in place of $I+B$, generally **different** from $(I+B)^{-1}$.

**Theorem.** The two equalities $a(Y)r(Y)=1$, one for each sign, are equivalent to $BM+MB=0$ and $B^2=qI$. In particular there is no prior assumption about equal masses or pulse gain.

Write $U=Y^{-1/2}M Y^{-1/2}$ and $W=Y^{1/2}M Y^{1/2}$. Their Frobenius inner product is $`\mathrm{tr}\,M^2`$. Cauchy–Schwarz gives $\Delta=ar-1\ge0$ and, more precisely,

```math
 \|W-rU\|_F^2=r\,\Delta\,\|M\|_F^2 .
```

Equality means $YMY=rM$. With $C=MBM^{-1}$ the two sign equations become $(I\pm B)(I\pm C)=r_\pm I$. Subtract them. Since $B+C$ is traceless, $r_+=r_-$ and $C=-B$. Substitution gives $B^2=(1-r_+)I$. The converse follows by multiplying out. [Lean](Dual.lean) proves the algebra from the two proportionality identities and the two-sided inverse through to the free dispersion square.

**One sign really can fail.** Take $Y=\mathrm{diag}(3/2,2/3,9/5,5/9)$ divided by its mean entry. Let $M$ swap each consecutive pair, and $B=I-Y$. Since the pair products agree, $YMY$ is proportional to $M$. For $2I-Y$ they differ. The [calculation](rates.py) gives a reverse deficit of about 0.04778 and also defeats a single ordinary spread test with a binary rest gap.

## 2. What finite precision buys

Use $`\|T\|_2=\|T\|_F/\sqrt n`$ and define

```math
 e=(1+b)^2\|M\|_2\|M^{-1}\|_{\rm op}\sqrt{\max_\pm\Delta_\pm}.
```

Then

```math
 \|B+C\|_2\le e,\qquad
 \|B^2-q I\|_2\le (1+b)e,\qquad q=\mathrm{tr}\,B^2/n.
```

Indeed multiplying $W-rU$ on both sides by $\sqrt Y$ and on the right by $M^{-1}$ gives an error at most $e$ in each product equation, since $\sqrt r\le1+b$. Projection to the traceless part contracts the Frobenius norm. Taking the half difference bounds $B+C$. The half sum bounds the traceless part of $BC$. Use $B^2=B(B+C)-BC$ to finish. One also has $`\|\{B,M\}\|_2\le e\|M\|_{\rm op}`$. These are average matrix errors. An arbitrarily weak rest clock can make the estimate uninformative. Converting a tilt-scaled $B$ back to a physical generator divides the linear and quadratic errors by the tilt and its square respectively.

## 3. When ordinary spread alone already suffices

If $M^2=I$ after calibration, each of the two ordinary readings $R$ in [the first paper](Rates.md) satisfies $R\ge1$. For $U$ as above set $\rho=\det(Y)^{-2/n}$. The numbers $x_i=\lambda_i(U)^2/\rho$ have geometric mean one and mean $R$. Hence $\mathrm{mean}(\sqrt{x_i}-1)^2\le R-1$. Since $`\|U\|_{\rm op},\sqrt\rho\le1/(1-b)`$,

```math
 \|U^2-\rho I\|_2\le 2\sqrt{\rho(R-1)}/(1-b).
```

Multiplication on both sides by $\sqrt Y$ yields $M Y^{-1}M-\rho Y$. Multiply on the left by $M Y M$ and divide by $\rho$. Since $1/\sqrt\rho\le1+b$, the result bounds $M Y M Y-\rho^{-1}I$ in normalized Frobenius norm by

$$
 e_0=\frac{2(1+b)^3}{1-b}\sqrt{\max_\pm(R_\pm-1)} .
$$

Taking adjoints gives the previous product order. The same two error estimates apply with $e_0$ replacing $e$. Thus two ordinary spread readings exactly suffice for a binary rest gap.

A weaker **exact** sufficient assumption also exists. Let $b_i,P_i,m_i$ denote the eigenvalues, projections and multiplicities of $B$, and suppose $`\mathrm{tr}(P_i M^2)/\mathrm{tr}\,M^2=m_i/n`$. The weights $`\|P_i M P_j\|_F^2/\mathrm{tr}\,M^2`$ then have both marginals $m_i/n$. The weighted arithmetic to geometric mean ratio of $1/[(1-s b_i)(1-s b_j)]$ is precisely $R(s)$. Equality at two distinct nonzero tilts forces both the sum and product of each supported pair to be constant, by solving two linear equations. The common sum is zero by centring and the marginals. Every block is represented, so $B^2$ is scalar and $M$ connects opposite blocks. The [general counterexamples](Few.md) have no such marginal requirement.

## 4. The invisible sector

When $M$ has a kernel, equality $YMY=rM$ with $Y$ invertible implies $Y$ preserves that kernel. Passing in all tested directions therefore makes the zero-rest sector invariant under the generated controls. A nonzero proper kernel is excluded if the orbit of the range of $M$ under all controls spans the space. Otherwise the test cannot see the motion there. For instance $B=\mathrm{diag}(0.2,-0.2,0.8,-0.8)$ and $M$ swapping the first pair and vanishing on the second pass both complementary tests with unequal speeds. The calibrated volume test fails. Thus the two methods genuinely use different information, especially for massless sectors.
