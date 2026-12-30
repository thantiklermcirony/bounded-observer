# When a finite table forces its own continuation

**Daniel John Murray · Bounded Observer R413 · 30 December 2026 · Written theorem for review**

[Study guide](README.md) · [A shorter bound and an obstruction](Length.md) · [Rank and noise](Saturation.md) · [Lean steps](Closure.lean) · [Test code](table.py) · [Output](table.txt)

Imagine a device with a finite menu of commands. A reader can concatenate commands, reverse a journey and compare two journeys coherently. Can a finite table of readings answer a question about **all lengths and every number of identical travellers**?

There are two distinct questions. Does the table have a consistent extension? If an actual device gave these readings, must it realize that extension? For the second question a premise about the device at unmeasured lengths is indispensable. The first admits a finite matrix criterion, even if the input is just an arbitrary list of numbers.

## 1. One finite matrix

Take words over a finite alphabet closed under involution. The empty word is $1$ and star reverses the order and involutes each letter. Use the free word algebra over the complex numbers. Write $V_j$ for the span of words of length at most $j$. Fix $k\ge2$, $r\ge1$. The input table gives **complex** values $W(w)$ through length $2kr$ and $W(1)=d\ge1$. Extend by linearity where defined.

Make the order-$`k`$ matrix from the [published convention](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Weights.md). Each row is a permutation $\sigma$ and a list of $k$ words $a_i$ of length at most $r$. For column $(\tau,b)$ set $g=\tau\sigma^{-1}$ and $`z_t=a_{\sigma^{-1}t}^* b_{\sigma^{-1}t}`$. For each cycle start at its largest index and multiply the $z$'s following $g$ forward. The entry is the product, over cycles, of $W$ applied to the corresponding product. Call positive semidefiniteness of this whole matrix $P_{k,r}$. It includes coherent mixtures of the rows. Its size is $`k!\,(\dim V_r)^k`$ on each side. A finite test can still be extremely expensive.

**Finite extension theorem.** Suppose $r\ge\lfloor d^2\rfloor$. Then $P_{k,r}$ is necessary and sufficient for an extension satisfying the order-$`k`$ clause on all words. If it passes, the extension is **unique even among globally positive single-traveller kernels**. The same results hold at any smaller $r$ where the ordinary Gram rank at $r$ equals its rank at $r-1$. A stronger sufficient depth follows in [Length](Length.md).

**All orders.** For known integer $d=N\ge1$, take $k=\lceil N/2\rceil+1$. By the [R411 fixed-order classification](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Weights.md) and [cutoff](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Cutoff.md), the same finite condition is equivalent to existence of an extension obeying the full exchange law. Its returns are ordinary unnormalized traces of a unital $N$-dimensional star representation. The unique object here is the return function. Extra inaccessible apparatus need not be unique. [Saturation](Saturation.md) shows when two travellers already suffice.

For $N=3$ the elementary bound asks for three travellers and slots of depth nine, so words through 54. The improved bound in [Length](Length.md) gives depth five and length 30. If the ordinary rank has already stopped at depth two, words through 12 suffice for this particular test. The cost in number of entries can dominate the cost in length.

## 2. Why the matrix stops new directions

Necessity follows by restriction. Assume $P_{k,r}$. Freeze all but two travellers to idle and keep their indices fixed. This gives the depth-$`r`$ pair matrix times $d^{k-2}$. Freeze one more to get positivity of $`G_r(u,v)=W(u^*v)`$. Write $[v]$ for the class in $H=V_r/\ker G_r$, with inner products linear on the right.

**The useful extra information is where zeros have to stay zero.** For $x\in V_r$ with $[x]=0$, a row containing $x$ in one slot has zero squared norm, by its diagonal product. Its pairing with every column vanishes, and likewise with row and column interchanged. A two-cycle cross entry is $`W(b^*e\,a^*c)`$. Taking $e=x$ and $`b=a=1,c=x^*`$ gives $`W(xx^*)=0`$. Hence $`[x^*]=0`$ as well. A single $k$-cycle can put arbitrary short factors, alternating starred and unstarred slots, in any prescribed order by assigning the factors to those slots. Consequently
$$
 W(x_1\cdots x_{2k})=0
 \quad\text{if all }x_i\in V_r\text{ and some }[x_i]=0. \tag{1}
$$
Use identities for empty positions. No commutation or rotation under $W$ is used.

**Rank budget.** Take an orthonormal basis $u_1,\dots,u_R$ of $H$ represented by short mixtures. In the pair matrix the identity-permutation rows $(u_i,u_j)$ are orthonormal. Their cross terms with the swapped idle row have moduli $|W(u_i u_j)|$. Bessel's inequality bounds the sum of the squares by $d^2$. Star acts as $z\mapsto A\bar z$ in this basis, with $A_{ij}=\overline{W(u_j u_i)}$ since $G_r$ is Hermitian. Therefore $A\bar A=I$ and

```math
 R=\mathrm{Re}\,\mathrm{Tr}(A\bar A)\le\sum_{ij}|A_{ij}|^2\le d^2.
```

This is the [R411 calculation](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Pair.md) entirely inside the table.

**Stopping.** The ranks at depths $0,\ldots,r$ start at one and never decrease. If $r\ge\lfloor d^2\rfloor$ there must be a step $j\le r$ adding no direction. Every word of length $j$ is then equal in $H$ to a shorter mixture. These equalities survive prefixing while the products stay in $V_r$. Pair the difference with any $[b]$ and use (1) on $`b^*`$, the prefix and the original zero vector. This proves that $V_{r-1}$ spans $H$, including when the stopping condition was supplied directly.

## 3. Why every entry survives extension

For a letter $s$ put $T_s[v]=[sv]$ using representatives in $V_{r-1}$. The same zero rule makes it well defined. Pairing two short representatives shows $`T_{s^*}=T_s^\dagger`$. Multiplying gives a representation $\pi$ of the free star monoid. Let $\xi=[1]$ and $\widetilde W(w)=\langle\xi,\pi(w)\xi\rangle$. For every $v\in V_r$, $\pi(v)\xi=[v]$, by successive application from the right. It follows that the two tables agree through length $2r$.

For any suffix of length $r$ choose its shorter representative. In $W$ the replacement is valid whenever the prefix has length at most $(2k-1)r$, by grouping it into at most $2k-1$ short factors in (1). In $\widetilde W$ the replacement is valid with every prefix since the suffix acts on $\xi$. Induction on length proves agreement through **all** $2kr$ letters.

Finally for every null $x\in V_r$ and $u,v\in V_{r-1}$,

```math
 \langle [u],\pi(x)[v]\rangle=\widetilde W(u^*xv)=W(u^*xv)=0
```

by (1). Thus $\pi(x)$ is the zero operator. Suffix reduction now works inside arbitrary operator products. The entire algebra is spanned by the short operators, so every longer order-$`k`$ comparison expands into the finite positive one. This proves sufficiency. Any other globally ordinary positive extension must respect the same shorter suffix rules with arbitrary prefixes by Cauchy–Schwarz against the null suffix. It gives exactly the same returns at every length.

## 4. A smaller decision procedure for the whole law

A consequence avoids forming the high-order matrix at all. Suppose $d=N$ is an integer and the input stops at $4r$. Under the same sufficient depth or rank stop:

1. Apply just $P_{2,r}$. Failure rules out the full law on the data. On success, construct the letters on $H$ above using the ordinary Gram matrix.
2. Decompose their finite-dimensional star algebra into distinct simple blocks $M_{n_j}$. On each block choose matrix units. Read $`(\rho_j)_{ab}=\widetilde W(E^{(j)}_{ba})`$ by expressing the units in the short basis.
3. Accept precisely when every $\rho_j=m_j I$ with $m_j$ a positive integer. Take $m_j$ copies of each block. For more supplied readings compare them directly with this continuation.

Sufficiency is the trace model. For necessity, a full-law model has an ordinary trace by the original reconstruction. Its single-traveller kernel kills exactly the words acting as the zero matrix, since the ordinary trace of $`x^*x`$ is faithful. It has the same quotient and a whole number of copies of each simple block. Thus the procedure only needs the [two-traveller argument](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/relay-2026-12-30/Draft-R411/Pair.md) and the original reconstruction. It does **not** depend on the higher-order classification. The [rank shortcut](Saturation.md) sometimes removes step 2 as well.

The matrix and arithmetic here are exact. Algebraic input permits exact linear algebra and spectral tests. For noisy input see [Forecast](Forecast.md). A relative allowance on the pair comparison can be handled by rescaling as in [Saturation](Saturation.md). A small additive tolerance on each entry cannot replace positive semidefiniteness.

### A test that avoids finding the blocks

Here is a numerical implementation route for exact data. Choose a $G$-orthonormal basis of the short quotient and form just the $R^2$ by $R^2$ cross matrix $C$ in this tensor basis. The nonzero singular values are reciprocals of the density eigenvalues, with repetitions. In normalized matrix units $F_{ij}=E_{ij}/\sqrt{\lambda_j}$ the row $(F_{ij},F_{\ell q})$ in one block has exactly one entry, in column $(F_{iq},F_{\ell j})$, equal to $1/\lambda_j$. Cross-block rows are zero. Every eigenvalue occurs. Changing the orthonormal basis preserves singular values.

Consequently **two checks on the recovered algebra decide the full law**.

* $W(uv)=W(vu)$ for each pair of basis elements. This forces each density to commute with every matrix by nondegeneracy of the trace pairing.
* Every nonzero singular value of $C$ is the reciprocal of a positive integer. This forces each scalar weight to be integral.

One check alone can fail. On a two-dimensional block weights $1,2$ pass integrality and fail cyclicity. Weights $1.5,1.5$ pass cyclicity and fail integrality. The [script](table.py) reconstructs noncommuting generator matrices from short words, checks multiplication on the basis and every supplied return, and compares the reduced test with the full pair matrix. The tests also include modifications confined to the last available word at order three. Its floating-point cutoffs serve to check the constructed examples. They do not constitute a tolerance for deciding the exact law in an experiment.

## 5. Scope

A device with no global consistency constraint can keep the entire tested prefix and change a later answer. Our uniqueness statement covers a device whose ordinary kernel is globally positive on all words. It gives neither a derivation of that premise from boundedness nor a mechanism choosing the available commands. If extra equations identify different words, check those relations in the recovered representation. For example an inverse relation is additional to a reversal label.

The step beyond [R412](../Draft-R412/Depth.md) is that the test constructs its candidate directly from a finite exchange matrix and also settles **existence** for arbitrary input tables. [Context](Context.md) gives related flat extension results and alternative bounds when a matrix candidate is already available. [Closure.lean](Closure.lean) checks the rank stopping arithmetic, the suffix induction given common reductions, and the final weight argument in [Saturation](Saturation.md). The passage from the exchange matrix to those inputs and the operator construction are written proofs. [Transport.lean](Transport.lean) treats a different question about approximate agreement. This draft awaits independent review.
