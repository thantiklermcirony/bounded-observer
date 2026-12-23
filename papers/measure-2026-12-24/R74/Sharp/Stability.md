# How accurately must the source match?

[Exact theorem](README.md) · [Transfer clock](../Walk/README.md) · [Numerical controls](check.py) · [Lean](Sharp.lean)

Here is a finite tolerance version of the reference bound. The constants are conservative. Take $m=96$, the 192 slopes folded across 64 edge positions and the specified transfer weights. Remain in the history sector, with a pure global state and an arbitrary independent Hermitian reference. Measure the worst root mean square constraint error in units of the fastest individual exchange rate,

```math
\delta=\max_s \|L_s\Psi\|/(\gamma m).
```

The norm is essential. A small expectation does not suffice. Then the reference dimension $r$ obeys

$$
1-2r/D\le 7\cdot10^9\delta .
$$

For $\delta\le10^{-12}$ at least $0.993D/2$ dimensions remain necessary, still more than $2^{186}$. This tolerance is a stated condition. No apparatus is known from this calculation to meet it.

## 1. From constraints to commutators

Undo the gate dressing, trace out the reference alone and call the resulting clock and data state $Q$. Normalize all rates by $\gamma m$, so $w_j=\sqrt{j(192-j)}/96$ with $w_0=w_{192}=0$. Use $A_s$ for the normalized sum in slot $s$, with $`\|A_s\|\le3`$. Put $`d(Z)=\|[Q,Z]\|_1`$ for the trace norm of the commutator, with identity on the data. Then $d(A_s)\le2\delta$. Indeed the reference term drops out on tracing its commutator. The remaining difference of two rank-one operators has trace norm at most $2\delta$, and partial trace contracts this anti-Hermitian difference.

## 2. Separate terms without unstable high powers

In group $s$ pick one index $j$ to retain. Each competitor $k$ differs by at least 64. The difference of the left and right squared frequencies at each index equals $4(j-96)/96^2$. The difference between these quantities at $j,k$ is at least $1/36$ in modulus. At least one neighboring group $A=A_{s\pm1}$ therefore gives frequencies $u=w_{j\pm1},v=w_{k\pm1}$ with $|u-v|\ge1/144$.

Use the operation

$$
M_t(Z)=\tfrac12(e^{itA}Ze^{-itA}+e^{-itA}Ze^{itA}).
$$

By the [double commutator calculation](README.md), its action on the group multiplies each exchange by the cosine of its corresponding frequency times $t$. Choose $t=p\pi/(u+v)$ with $p$ positive odd. For $z=|u-v|/(u+v)\ge 1/2$ use $p=1$. Otherwise use the nearest odd integer to $1/z$. Then $1/2\le pz\le3/2$ and $t\le216\pi<680$. The separation $|\cos(tu)-\cos(tv)|=2|\sin(pz\pi/2)|$ exceeds one.

Apply $(M_t-\cos(tv)I)/(\cos(tu)-\cos(tv))$ to remove $k$ and retain $j$. The operator norm grows by at most two. Integrating the derivative of the exponential commutator yields $`\|[Q,e^{itA}]\|_1\le |t|d(A)`$. Hence one filter changes a defect bounded by $b$ into one bounded by $`2b+4\cdot680\|Z\|\delta`$. At most two filters are needed. Starting at $2\delta$ and using successive operator norms 3 and 6 gives $32648\delta$ for $w_jX_j$. Since $1/w_j<7$, every $d(X_j)$ is at most $228536\delta$.

## 3. Average to a nearby exact form

For each of the 191 pairs, conjugating by the sign $I-2X_j^2$ has trace norm cost at most $4d(X_j)$. Average over products of these signs. This removes all entries except those between identical or complemented strings. Next average over position permutations, each a product of at most $192\cdot191/2$ adjacent swaps $I-X_j^2+X_j$ of cost at most $3d(X_j)$ each. Both averages can be bounded by telescoping the **whole product** against the original state. There is no assumption that a partially averaged state has the original defects.

The resulting positive trace-one matrix $`Q_*`$ has the form $I\otimes A+C\otimes B'$ on clock and data, where $C$ is complementation. Each eigenvalue occurs with multiplicity at least $D/2$ since the two sectors give $A+B'$ and $A-B'$. Thus $`\|Q_*\|\le2/D`$. Taking half the trace norm gives

```math
\tfrac12\|Q-Q_*\|_1
\le \tfrac12(4\cdot191+3\cdot192\cdot191/2)\,228536\,\delta
<7\cdot10^9\delta
```

for positive $\delta$, with equality to zero when the defect vanishes. The support projection of $Q$ has rank at most $r$ by purity. It has probability one in $Q$ and at most $2r/D$ in $`Q_*`$. This proves the claimed inequality. Every clock probability, including readiness, differs from the uniform-cut prediction by at most the same trace distance. This estimate does not secure the much smaller ideal meter error against arbitrary state perturbations.

[Lean](Sharp.lean) checks the frequency gap implication, the numerical filter budget and the last conversion to a rank floor. The operator estimates and averaging argument are written proofs.
