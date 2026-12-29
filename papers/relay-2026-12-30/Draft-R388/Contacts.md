# Mapping interactions by exchanging parts

**Daniel John Murray · Bounded Observer · R388 · 29 December 2026 · Written proof and numerical tests**

[What identifies a part?](Parts.md) · [The full motion theorem](Motion.md) · [Two realisations of the same records](Twins.md) · [Code](contacts.py) · [Output](contacts.txt)

Two neighbouring pairs of lights can switch together because of a single three-way interaction. Adding up pairwise coincidences can miss the difference. Here one signed score, calculated from two ordinary sets of exchange readings, asks whether **all the chosen parts occur together** in a term of the generator. It works with no spatial layout or chosen local axes. The same readings can be reused to check many groups of parts.

## 1. A test anyone with the specified access can repeat

Take a finite tensor product of parts of dimensions $d_i\ge2$. The [exchange tests](Parts.md) can supply these labels and dimensions. Use two independent copies, initially maximally mixed on the entire product. At time zero jointly read the local exchange operators $F_i$ between corresponding parts, obtaining signs $s_i=\pm1$. Wait a time $t$ while both copies evolve under the same time-independent Hermitian generator $H$ on each. Read the signs $s_i'$ again. A sign is the symmetric or antisymmetric exchange sector. Use ideal projective readings preserving coherence within the reported sectors. These measurements can require coherent hardware. They do not require preparing the carriers in any selected local basis.

Set $\hbar=1$. Expand $H$ in products of local Hermitian matrices orthonormal for normalized trace, the first being the identity and the rest traceless. Group by the set $A$ of nonidentity factors into $H_A$. The **weight**

```math
w_A=\mathrm{tr}_{\rm norm}(H_A^2)
```

is independent of the chosen bases. These are unique orthogonal components. A term written with redundant identity factors only contributes on its actual support. Interactions here mean the terms of the effective Hamiltonian on the given parts.

Choose a set $T$ of at least two parts and any $i\in T$. Write $f_i=1$ if the sign at $i$ changed, zero otherwise. For the other parts use

```math
z_j=\begin{cases}
1 & s'_j\ne s_j,\\
d_j s_j-1 & s'_j=s_j.
\end{cases}
\qquad
X_T=f_i\prod_{j\in T\setminus\{i\}}z_j .
```

**Contact identity.**

$$
C_T=\lim_{t\to0}\frac{\mathbb E X_T}{t^2}
=\sum_{A\supseteq T}w_A . \tag{1}
$$

The finite-time score can be negative. Its leading coefficient is nonnegative, and vanishes exactly if no term contains all of $T$. The coefficient is independent of the designated $i$. A pair gives a direct edge in the interaction graph even when that edge comes from a higher-order term. To recover exact supports solve from largest to smallest by $w_T=C_T-\sum_{A\supsetneq T}w_A$. There is no inference of a spatial distance from a coefficient alone.

Each trial produces scores for every measured group. For a single $T$, reading just its parts at both times yields the same marginal probabilities because the initial state is tracial and the projectors commute at each reading. This does not grant access to an initially fixed legal subspace. [Twins](Twins.md) gives another experiment starting from legal words.

## 2. What if the copies disagree?

Let the two laws be $H,K$ in the same calibrated factorization. For $|T|\ge2$ the right side of (1) becomes

```math
\sum_{A\supseteq T}\frac{\|H_A\|_2^2+\|K_A\|_2^2}{2},
```

with normalized Hilbert–Schmidt norms. Use all the sign readings to form a second score

$$
Y_T=\mathbf1_{\prod s_i\ne\prod s_i'}\prod_{j\in T}z_j .
$$

For any $T$, including the empty set,

```math
\lim_{t\to0}\frac{\mathbb E Y_T}{t^2}
=\frac12\sum_{\substack{A\supseteq T\\A\ne\emptyset}}\|H_A-K_A\|_2^2 .
\tag{2}
```

Thus one can check the matching of the two laws up to scalar energy shifts, and locate discrepancies by the same subtraction. Whole exchange commutes with identical free evolution, so its sign never changes in that case. The statement about differences is in the relative basis fixed by the exchange devices. Changing those devices can change the verdict. Notice that (2) with $T=\emptyset$ is a zero-time statement. A perfect whole return at one later time can be an accidental recurrence.

## 3. Proof

Let $G=H\otimes1+1\otimes K$ and $P_s$ be the joint sign projection. The probability for signs $s,s'$ is

```math
\|P_{s'}e^{-itG}P_s\|_2^2 .
```

For different signs the $t^2$ coefficient is $`\|P_{s'}G P_s\|_2^2`$. Both scores vanish unless the two lists differ. We can calculate that coefficient by orthogonal expansion.

At one site write the normalized local traceless basis factor $B$ as the first-copy operator $B\otimes1=B_++B_-$ with

$$
B_\pm=(B\otimes1\pm1\otimes B)/2 .
$$

The second-copy operator is $B_+-B_-$. Plus preserves the exchange sign, minus flips it. Both have squared norm $1/2$. If the initial sign projection is $P_s=(1+sF)/2$, the following entries give the local factors in the sum over initial signs.

| Operator $L$ | $`\sum_s\|L P_s\|_2^2`$ | $`\sum_s s\|L P_s\|_2^2`$ | change |
|---|---:|---:|---|
| identity | 1 | $1/d$ | no |
| $B_+$ | $1/2$ | $1/d$ | no |
| $B_-$ | $1/2$ | 0 | yes |

The second column of numbers with the sign is $`\mathrm{tr}_{\rm norm}(F L^\dagger L)`$. Use $\mathrm{Tr}(F(C\otimes D))=\mathrm{Tr}(CD)$ for unnormalized traces. The same calculation with two different orthogonal basis elements makes every cross term vanish, also with the sign inserted. The identity has zero cross term with $B_+$ by tracelessness. Different choices of the flip set have disjoint outcomes.

Weighting a preserved sign by $ds-1$ now kills a missing site and leaves the plus weight $1/2$ unchanged. Weighting a changed sign by one leaves the minus weight $1/2$ unchanged. Thus multiplying by $z_j$ exactly filters for membership in the support in this **leading coefficient**.

For one product basis string of support $A$, write $h,k$ for its real coefficients in $H,K$. A specified flip set $B\subseteq A$ has weight

$$
2^{-|A|}\big(h+(-1)^{|B|}k\big)^2.
$$

For $X_T$, the designated part must belong to $B$ and every other part of $T$ must belong to $A$. Once $T\subseteq A$, there is at least one additional active part besides $i$. Toggling its membership in $B$ pairs the even and odd possibilities. The sum is $(h^2+k^2)/2$. For $Y_T$ keep just odd sets. They give $(h-k)^2/2$ for any nonempty support containing $T$. This proves both identities. If $T$ is just the designated site, its own one-body contribution to $X_T$ is instead $(h-k)^2/2$, invisible for matched copies.

## 4. A finite decision about a contact

Assume an upper bound $k$ on the number of parts touched by any Hamiltonian term, and a bound $J$ on the sum of term operator norms meeting any one part in either single carrier. Knowledge of which parts meet is unnecessary. For $l=|T|$, put

```math
M=\prod_{j\in T\setminus\{i\}}(d_j+1),\qquad
R_T=\frac{M(4J)^4}{24}\prod_{a=0}^3(l+a(k-1)).
```

For $t>0$,

$$
\left|\mathbb E X_T/t^2-C_T\right|\le R_T t^2 .
$$

Indeed $f_i=(1-s_i s_i')/2$ and $z_j=d_j(s_j+s_j')/2-s_j s_j'$. The sum of absolute coefficients after expanding the score is at most $M$. Each monomial expectation is a normalized correlation of an initial product of swaps with a final product evolved for time $t$. Each product has norm one. To bound four time derivatives, commute with $G$ four times. A term must meet the current set of parts. From $u$ parts this costs at most $4Ju$ in total norm, including both carriers and the commutator factor, and enlarges each individual support by at most $k-1$ parts. Evolution preserves the final derivative norm. The tracial probability table at $-t$ is the transpose of that at $t$. The score is symmetric in the two readings, hence its expectation is even. Taylor's theorem proves the bound.

Suppose the question is whether $C_T=0$ or $C_T\ge\gamma>0$. Choose $R_Tt^2\le\gamma/8$. For $L$ tests using the same data take common upper bounds for $R_T,M$ and a common gap. Since $|X_T|\le M$, Hoeffding's inequality and a union bound give sufficient fresh trials

$$
N\ge\frac{128 M^2}{\gamma^2 t^4}\log\frac{2L}{\delta}.
$$

The sampling error of each estimate after division by $t^2$ is at most $\gamma/8$ with joint probability at least $1-\delta$. The threshold $\gamma/2$ separates the cases. This bound has no factor growing with the volume except the number of tests in the logarithm for fixed local parameters. Reading all sites still requires all those contacts and storage. This guarantee applies to inclusion weights. Inverting many nearly equal values to extract exact supports can amplify errors. Identifying unknown weak edges without a lower gap is a separate problem.

## 5. Calculations and limits

On three qubits compare $XXX$ with $(XXI+XIX+IXX)/\sqrt2$. Each single sign changes with the same leading coefficient one in both systems. Even the leading distribution of **which** signs change agrees. Each pair alone changes at rate $1/2$ and there is no odd change. The coefficient of $`X_{\{1,2,3\}}`$ is one versus zero. The information comes from the values of the signs that did not change.

For the [R387 line and triangle](../Draft-R387/Boundary.md#3-three-switches-and-a-discriminating-observation), the middle term is $X_2(Z_3-Z_1)$ on the line and $X_2(1-Z_1Z_3)$ on the triangle. In matched copies the scores for $`T=\{1,3\}`$ and $`T=\{1,2,3\}`$ both have leading coefficient zero on the line and one on the triangle. At a finite delay $t=1/4$ the respective calculated expectations for the three-site score are about $0.00536$ and $0.05586$. An indirect path can give a nonzero answer at finite time even without a direct contact. This is why a nonzero raw score alone is insufficient.

[The verifier](contacts.py) forms all exchange projections explicitly, tests both identities for nonempty sets against direct generator decomposition on matched and mismatched qubit and qutrit systems, and computes the examples. [Score.lean](Score.lean) checks selected scalar identities and the gap test. The general argument is written mathematics. See also the earlier work on [reading a record inside a register](../Draft-R370/Record.md), [two-copy entropy measurements](https://arxiv.org/abs/1205.1521), [operator-size measurements](https://arxiv.org/abs/1906.00524) and [Hamiltonian learning with prepared states and local observables](https://www.nature.com/articles/s41467-023-44008-1). They use different resources. No new laboratory result or priority claim is made.
