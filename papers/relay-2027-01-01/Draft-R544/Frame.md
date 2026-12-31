# Finding one set of parts when the readings are imperfect

**Daniel John Murray · Bounded Observer R544 · Finite records and imperfect comparisons**

[Calculation](frame.py) · [Transcript](frame.txt) · [Motion on the same parts](Join.md)

Suppose an observer makes a list of ways to prepare a device. Applying another operation should move one preparation to another, possibly changing a relative phase. A list of 27 names is cheap. How do we know the device has room for the 27 distinctions? Do the same physical operations act on a single set of parts, or does the interpretation change with the question?

Here is a finite error bound for **one common identification**. Preparations may overlap, the source can be mixed and the physical operations need not have the intended orders or commute with one another.

## The test

Use the finite matrix model from [the ordered returns](Before.md). The physical dimension $D$ is unknown. Fix $q$ preparation names $x$, a physical preparation unitary $P_x$ per name and physical unitary actions $G_j$ on the same device. A fixed unknown density matrix $\rho$ starts each trial. The preparation cannot read the next action, and $G_j$ cannot look up $x$ in a separate register. All memory accessible to these operations belongs in $D$.

Write down a candidate table. Each action permutes the names by $\pi_j$ and supplies phases $\lambda_{jx}$ of modulus one. On the abstract list space set $R_j|x\rangle=\lambda_{jx}|\pi_j x\rangle$. Choose $j$ by a fixed distribution, then sample $x$ uniformly and independently. Coherently compare two paths
$$
 G_jP_x \qquad\hbox{and}\qquad \lambda_{jx}P_{\pi_j x}.
$$
A balanced phase-calibrated control with no other route information has mean negative probability

```math
 p=\frac1{4q}\mathbb E_j\sum_x
 \|(G_jP_x-\lambda_{jx}P_{\pi_j x})\sqrt\rho\|_F^2 .
```

Here $`\|\cdot\|_F`$ is ordinary Frobenius norm. This follows by projecting the two equally weighted branches onto their difference. A path-dependent gate or an untracked relative phase invalidates the model. This test requires coherent preparation comparisons. It uses more control than [changing the order](Phase.md). Freeze a fitted list before independent validation.

We need one property computed entirely on the **candidate** table. There must be a gap $g>0$ such that

```math
 \mathbb E_j \|A-R_j^* A R_j\|_F^2
 \ \ge\ 2g\left(\|A\|_F^2-|\mathrm{Tr}\, A|^2/q\right)
```

for every Hermitian $A$. A table with a nontrivial common invariant subspace cannot meet this requirement. Its projector would contradict the inequality.

## Theorem

Let $\delta=4p(1-p)/g$. Then
$$
 D\ge q(1-\delta).
$$
If $\delta<1/q$, or if $D\ge q$ is known independently, there is a **single isometry** $V:\mathbb C^q\to\mathbb C^D$ for which

```math
 \left(\mathbb E_j\|G_jV-VR_j\|_{2,q}^2\right)^{1/2}
 \ \le\ 2\sqrt p+2\beta,\qquad
 \beta=\sqrt{2-2\sqrt{\max(0,1-\delta)}} ,
```

where $`\|L\|_{2,q}=\|L\|_F/\sqrt q`$. This controls physical actions, including leakage from the selected subspace. In a larger device it need not describe the action elsewhere. At $D=q$ it identifies the whole device. At zero error the table acts exactly. Two exact identifications at $D=q$ have a relative unitary commuting with every $R_j$. Its Hermitian parts are scalar by the gap condition. The uniqueness is relative to the named table.

## Proof

**A mixed source costs nothing in this argument.** The mean failure probability is linear in $\rho$, with effect $M$. Diagonalize $\sqrt\rho(M-pI)\sqrt\rho$ on the support. Its trace is zero. In the Fourier basis relative to this eigenbasis all diagonal entries vanish. For each Fourier basis vector $f$, the normalized vector proportional to $\sqrt\rho f$ has failure probability exactly $p$. These vectors with weights $`\|\sqrt\rho f\|^2`$ decompose $\rho$. This decomposition is used in the proof only. It is the same for all questions averaged in this test.

Take any such pure component $\psi$ and form the $D$ by $q$ matrix $B$ of columns $P_x\psi/\sqrt q$. Then

```math
 \|B\|_F=1,\qquad \mathbb E_j\|G_jB-BR_j\|_F^2=4p.
```

The positive matrix $`A=|B|=\sqrt{B^*B}`$ records the size and independence of the preparation directions.

For rectangular $C,F$ of Frobenius norm one,

```math
 |\mathrm{Tr}(C^*F)|^2\le
 \mathrm{Tr}(|C||F|)\mathrm{Tr}(|C^*||F^*|)
 \le \mathrm{Tr}(|C||F|).
```

Indeed write singular expansions with singular values $s_i,t_k$ and left and right vectors $u_i,v_i$ and $w_k,z_k$. Apply Cauchy–Schwarz to the sum of products of left and right overlaps weighted by $s_i t_k$. The sums of weighted squared overlaps are precisely the two traces. The second trace is at most one by matrix Cauchy–Schwarz.

Apply the inequality to $G_jB$ and $BR_j$. Averaging and squaring the mean real overlap gives

```math
 (1-2p)^2\le\mathbb E_j\mathrm{Tr}(A R_j^* A R_j).
```

Expanding the gap inequality with $`\|A\|_F=1`$ now yields

```math
 1-(\mathrm{Tr}\, A)^2/q\le 4p(1-p)/g.
```

Cauchy–Schwarz on the nonzero singular values gives $`(\mathrm{Tr}\, A)^2\le\mathrm{rank}\, B\le D`$. If $\delta<1/q$ then $D>q-1$ and the dimension is integral.

For $D\ge q$ the polar factor extends to an isometry $V$ with

```math
 \|\sqrt q B-V\|_{2,q}^2=2-2\mathrm{Tr}(A)/\sqrt q\le\beta^2 .
```

Insert $\sqrt q B$ between the two actions and use the triangle inequality in the root mean square over $j$. This proves the assertion. Different pure components can have different polar factors, but each witnesses a common identification for all actions.

**A source for subsequent tests.** At $D=q$ the uniform mixture of actual preparations for each pure component is $`BB^*`$. Its positive square root is within Frobenius distance $\beta$ of $I/\sqrt q$, by the same singular values. Hence for any fixed list of matrix tests $L_k$ with operator norms bounded by $c$, replacing the physical ensemble $`\sigma=q^{-1}\sum_x P_x\rho P_x^*`$ by $I/q$ changes the root mean square $`\sqrt{\mathbb E_k\mathrm{Tr}(L_k^*L_k\sigma)}`$ by at most $c\beta$. Apply the triangle inequality on the direct sum over components and tests, using $`L_k\sqrt{BB^*}`$ and $L_k/\sqrt q$ in each summand. In particular the cost scales with amplitude, which matters for rare failures. The new test choices must be independent of $x$.

## A concrete table with six actions

Let $x$ range over triples modulo three. For each digit take its cyclic shift $X_i$ and its phase $Z_i|x\rangle=\omega^{x_i}|x\rangle$ with $\omega=e^{2\pi i/3}$. No physical assignment of the digits to internal registers is required. The candidate can come from the [15-return calculation](Before.md) or be proposed in advance. It cannot be inferred simply by counting the names.

For a uniform choice among the six actions $g=1/4$. The 729 products of powers of shifts and phases are an orthogonal matrix basis. Each is an eigenvector under each ideal conjugation. A nonidentity product has a nontrivial cube-root phase for at least one generator, contributing $3/6$ to the average squared difference on that component. Single generators attain this minimum. The resulting gap also holds for Hermitian combinations. Testing all 729 products uniformly instead gives $g=1$, since any nonconstant character averages to zero. This controls the average over the full table, with a different distribution of physical actions. It need not give the same error guarantee on each of the six.

For the six-action test, $D\le26$ forces
$$
 p\ge(1-\sqrt{107/108})/2=0.0023201981\ldots .
$$
Thus **1,290 independent trials** with zero failures reject $D\le26$ at a worst-case probability below 5 percent under the ideal implementation assumptions. For the full-table test the corresponding counts use $(1-\sqrt{26/27})/2$ and **320 trials**. These are sufficient sample sizes from this argument. A rejection does not establish exact relations. For a zero-failure plan with $n$ trials and significance $\alpha$, the one-sided upper bound is $1-\alpha^{1/n}$. Add any justified systematic allowance before using it for ideal $p$. On an interval extending past $1/2$ use the maximum of $p(1-p)$ on the interval. No trial observations are reported here.

## What can break this inference?

* Drop the gap. Twenty-seven identity actions on twenty-seven names can pass on a single physical level.
* Let the physical action depend on the preparation label. One level now suffices even for the six-action table. Set all preparations to one and return the required scalar $\lambda_{jx}$ from a controller that reads both labels. The controller did the work.
* Allow a spectator. A direct sum of the correct table with arbitrary dynamics elsewhere passes exactly on a source supported on the first block. A clock that later couples the blocks needs its own test.
* The names and comparison phases are explicit inputs. A successful test gives physical content to those distinctions. It does not prove nature selects this table or that every observer can implement the comparator.

The approach is related to stability of approximate representations and the use of isometries in self-testing. See [Gowers and Hatami](https://arxiv.org/abs/1510.04085) and [the algebraic self-testing approach](https://arxiv.org/abs/2103.01729). The proof here uses a rectangular preparation matrix and a gap on a proposed finite table. It assumes trusted path comparisons and has no device-independent interpretation.
