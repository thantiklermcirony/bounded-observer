# Can a relative comparison force the full exchange law?

**Daniel John Murray · Bounded Observer · R546 · 1 January 2027 · Research draft**

[Lean proof](Archive.lean) · [Axiom reports](Archive-log.txt) · [Replay](README.md)

Suppose a reader can check only differences. Add the same background to every entry in a comparison table and all such checks are unchanged. Can an absolute positivity condition follow at all?

For a single arbitrary table the answer is no. For the programme's exchange tables at every finite order, **yes**. The additional reference can be made out of the same journeys. In fact only one or two more travellers are needed to convert a specified unrestricted test into a difference test, except in two trivial cases that already satisfy the law.

## 1. What is being weakened

Let $M$ be a monoid of journeys with an involutive reversal respecting the reversed order of multiplication. Let $W:M\to\mathbb C$ be any return assignment. No size, trace identity, reality condition or positivity of $W$ is assumed. Keep the [published exchange convention](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107). At order $k$ a journey specifies a path for each traveller and a permutation of final places. Comparing two journeys reverses one and couples it to the other. Multiply the returns of the resulting disjoint loops, using the prescribed starting position for each loop. Call the resulting complex table $E$.

Write $Q_E(c)=\sum_{i,j}\overline{c_i}c_j E_{ij}$. Positivity means a **real, nonnegative** result, including vanishing imaginary part. All lists are finite and may repeat entries.

* The full law tests every complex list of coefficients $c$.
* The relative law tests only lists satisfying $\sum_i c_i=0$.

Changing $E_{ij}$ to $E_{ij}+u_i+v_j$ cannot change a relative test. Even a table of constant negative ones passes every such test on that table. A proof of equivalence must use something connecting different tables.

**Theorem.** The relative law at every finite order is equivalent to the full law. Consequently it holds exactly when there exist a finite $n$ and a unital multiplicative representation $T$ by complex $n$ by $n$ matrices such that

```math
 T(x^*)=T(x)^\dagger,\qquad W(x)=\mathrm{Tr}\,T(x).
```

Lean proves the equivalence in [balanced_iff_quantum](Archive.lean) by composing the new implication with [one_law_iff_quantum](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257). In particular $n=W(1)$. The representation can be zero dimensional.

## 2. Put the reference inside the comparison

Let $F$ be the two-by-two table for a marker with two settings 0 and 1. A marker is usable if attaching it to every entry of any test gives joint comparisons $F_{ab} E_{ij}$. We will construct such markers explicitly. There is no extra assumed supply of nonzero markers.

Replace every journey $i$ by two copies with opposite coefficients $c_i,-c_i$ and different marker settings. The new list automatically sums to zero. Expanding its return gives

```math
 0\le \Delta(F)\,Q_E(c),\qquad
 \Delta(F)=F_{00}-F_{01}-F_{10}+F_{11}.
```

The empty journey of zero travellers has return one. Applying this identity there shows $\Delta(F)$ itself is real and nonnegative. So **one marker with nonzero contrast suffices for every test**. The same marker works simultaneously at every order. This calculation is formalized in weighted, marker_nonneg and via_marker.

Put $t=W(1)$. Send two additional travellers along identity paths. Either stay or exchange their endpoints. Equal settings leave two loops and unequal settings leave one. The factor is

```math
 F=\begin{pmatrix}t^2&t\\t&t^2\end{pmatrix},\qquad
 \Delta(F)=2t(t-1).
```

The permutation and starting-point details are checked by E_mark. Except at $t=0$ or $1$, this already proves the theorem. No choice of an external reference magnitude has entered.

## 3. Can every reference be silent?

Suppose all the following contrasts vanish. One additional traveller, left in its own place, can take path $1$ or $g$. Its marker table is

```math
 F=\begin{pmatrix}t&x\\y&z\end{pmatrix},\qquad
 x=W(g),\quad y=W(g^*),\quad z=W(g^*g).
```

Using $`g^*`$ in place of $g$ gives $G$ with off-diagonal entries reversed and lower right entry $`w=W(gg^*)`$. Two separate such travellers can be driven by the same choice of setting. Their markers have entries $F_{ab}^2$ or $F_{ab}G_{ab}$. These facts follow by adding fixed points to the permutations, as checked by E_fix. They require no cyclicity of $W$.

Vanishing contrast for the four markers gives
$$
 t-x-y+z=t-y-x+w=0,\qquad
 t^2-x^2-y^2+z^2=t^2-2xy+zw=0.
$$
Hence $z=w$. Subtract the last two equations to get $(x-y)^2=0$. Substitute $x=y$ and $z=2x-t$ into the first quadratic equation to get $2(x-t)^2=0$. This works over the complex numbers without assuming $y=\bar x$. Thus $W(g)=t$ for every $g$.

The idle swap also has zero contrast, so $t=0$ or $1$. The constant assignment in either case is the trace of the identity representation in dimension zero or one respectively. This covers the silent case. The converse follows by restriction of the tests.

A useful finite version follows directly. Relative tests through order $K+2$ imply unrestricted tests through order $K$ for $K\ge0$. A one-traveller marker with positive contrast lowers the overhead to one. This finite corollary follows from the proof. The main formal statement quantifies over every finite order.

## 4. How little control would suffice algebraically?

There is a further written corollary. Allow repeated journeys. It suffices to compare matched pairs of opposite unit coefficients, chosen from $1,-1,i,-i$. Indeed the duplication in section 2 requires only pairs $c,-c$. For Gaussian integer $c$, repeat the same pair with the appropriate signs once for each unit in its real and imaginary parts. On collecting coefficients the quadratic expression is identical. The marker tests themselves use a single pair. Positive rescaling of the entire expression then gives all Gaussian rational coefficients. Continuity in a fixed finite list gives all complex coefficients, because the nonnegative real ray is closed in the complex plane. In the constant cases no approximation is needed. The reverse implication is immediate.

This statement trades precision of coefficients for arbitrary list length, exact phases, repeated labels and an ideal limit. The formal proof above uses arbitrary complex coefficients. The restriction to four phases is a written consequence.

## 5. What did this buy?

The issue is whether every test must be referenced to an independently calibrated zero. Within the exchange model, a nontrivial return assignment supplies its own comparison. Two copies tagged in opposite ways make the sensitivity to the original test appear in a relative difference. With $t=2$, for example, the idle marker multiplies every original quadratic return by four. This is an algebraic multiplier. It gives no claim of free experimental precision or of signal gain at fixed resources.

The result does **not** establish positivity from bounded memory. It retains the return algebra, complex phases, all finite exchange orders, the product rule for disjoint loops and the validity of relative positivity. Its conclusion is a finite trace representation. It does not select a Hamiltonian, determine spacetime or identify a subjective experience. The next physical question is what observable operation can justify a nonnegative relative test without presupposing that representation.

## Context

The distinction between positivity on all coefficients and on zero-sum coefficients is classical. [Schoenberg on metric spaces and positive definite functions](https://pages.stat.wisc.edu/~wahba/stat860public/pdf1/schoenberg.1938.pdf) and [Sejdinovic and colleagues on distance and kernel statistics](https://arxiv.org/abs/1207.6076) provide background. Composition as a way to constrain positivity in histories also has precedent in [Boës and Navascués](https://arxiv.org/abs/1609.09723) and [Dowker and Wilkes](https://arxiv.org/abs/2011.06120). Here the specific question is whether the zero-sum restriction suffices for the programme's own exchange law, using only internal fixed paths and swaps, including the singular cases. No priority claim is made.

AI-assisted working mathematics. Independent review and physical validation remain open.
