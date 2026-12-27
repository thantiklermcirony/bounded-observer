# Which finite tables can come from one repeated law?

[Guide](README.md) · [Calibration](Test.md) · [Sharp example](Fork.md) · [Implementation](gram.py) · [Results](gram.txt)

A measurement report may give only ranges of values, or only a few observed probabilities. There is an exact finite test of compatibility with the [specified controlled interface](Test.md) when the hidden dimension is unrestricted. The test gives a rival device when one exists. It does not infer how nature builds that device.

## A finite feasibility theorem

List the finite words needed for the questions. Take their prefixes, including the empty word. Whenever a parent $u$ is queried at a control $a$, include every sibling $u(a,y)$ with that control. Call the resulting set $U$ and the parents queried at $a$ the set $I_a$. A terminal sibling need not itself be extended.

A complex table $M$ indexed by $U$ can be the table of all inner products $\langle w_u,w_v\rangle$ for the **same** repeatedly used instrument at every time if and only if

$$
 M=M^\dagger\succeq0,\qquad M_{\varnothing,\varnothing}=1,\qquad
 \sum_y M_{u(a,y),v(a,y)}=M_{u,v}\quad(u,v\in I_a).
$$

No dimension is specified in advance. The least dimension for that complete table is its rank. A bound on a *partly* known table's rank would introduce a further nonconvex constraint.

**Proof.** Necessity is the inner product identity for the complete outputs of a call. Conversely factor the table as a Gram matrix in dimension $`r=\mathrm{rank}\,M`$ and take the empty column as source. For each control the list of inputs $w_u$ for $u\in I_a$ has the same Gram matrix as the list of stacked outputs $\bigoplus_y w_{u(a,y)}$. Their span map is well defined and isometric. In particular every linear dependence has zero image norm. Put the input in one designated output slot first. [Lean's gram_extension](Record.lean) extends equal-Gram lists in the same ambient space to one linear isometry. Restrict this extension to the designated slot and read its blocks as $T_{ay}$. Do this once per setting. Prefix induction recovers all words, including a parent reused at different lengths. A Gram matrix cannot have rank exceeding the memory dimension.

The use of a *single* extension on the union of all parent levels is essential. A balance check on each diagonal alone would lose cross terms. The setting label is retained as an orthogonal output, so no cross-setting isometry constraint is needed. If the device consumes that label within a single reversible port transformation, additional cross-setting constraints are required.

The argument uses the classical equal-Gram criterion for matching lists of quantum vectors, also used by [Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227). Related uses of positive matrices include [flat extension of positive functionals](https://arxiv.org/abs/1406.4975) and [Barnum's query feasibility programme](https://arxiv.org/abs/quant-ph/0703141). Here the unknown is a repeatable instrument with only forward word data. The rank need not have stabilized to guarantee some extension. Uniqueness of future predictions is a different question.

## A finite optimization that returns a witness

Every path superposition with coefficients $b$ has squared norm $b^\dagger M b$. For any fixed finite adaptive reader, purify the external operations and group final amplitudes by history. The final joint vector has the form $\sum_u w_u\otimes r_u$ with known external vectors $r_u$. The expectation of an external effect $E$ is the linear functional

$$
 \sum_{u,v} M_{uv}\langle r_u,E r_v\rangle .
$$

Hence fit confidence intervals, anchor readings, response probabilities and pooled residuals by linear inequalities. Minimize and maximize the forecast of another specified finite reader over the resulting positive matrices. This is a semidefinite programme. The feasible set is compact for closed intervals, since every diagonal lies between zero and one by the prefix identities. Every attainable endpoint has a device realization. Including longer candidate forecasts in $U$ is essential. An exact fit to a smaller table alone need not give a unique extrapolation. Conditional probabilities require a positive denominator and can be tested against a proposed threshold by cross multiplication.

This test does not require actual interference access to use known diagonal probabilities as constraints. Unknown cross terms remain free. With ordinary outcomes alone, a hidden finite counter can reproduce a constant zero output for any stipulated number of steps and then switch to one. A cyclic shift with an output label tied to each site realizes that example isometrically. No fixed finite diary of those zeros excludes all delayed changes at unrestricted hidden dimension.

## Independent check

[The calculation](gram.py) reconstructs 48 finite tables by factorization and completion. It then solves the [fork](Fork.md) optimization on nineteen words, the empty path, all six first outputs and all six continuations of each of the two chosen branches. The four unused first marks still count. No orthogonality between hidden branch vectors is imposed. Real coefficients permit averaging the table with its conjugate. Five numerical optima matched the analytic minimum numerator to within $10^{-8}$. These solver results are checks. The exact certificate is the inequality and attaining construction in the paper.

For large horizons the number of words can grow exponentially. [A second approach](Precision.md) uses a fixed candidate basis and a bound uniform over readers to avoid a full horizon table.
