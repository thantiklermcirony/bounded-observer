# Can ordinary probabilities force positivity for signed lists?

**Daniel John Murray · Bounded Observer R552 · Written mathematics for review**

[Exact checks](masks.py) · [Transcript](masks.txt)

Open any chosen set of routes and ask whether a particular detector fires. Only the routes are selected. No negative number of routes is required. Can nonnegative firing probabilities force a quadratic score to be nonnegative even on lists with arbitrary signed counts?

**Yes, with a repeatable two-route reference showing any destructive interference.** The proof below needs one copy of the unknown system. It assumes multiplication of firing probabilities for separate selections, including selections on earlier composite systems. It leaves the interference between different joint routes unspecified. An alternative uses many copies of the unknown system and at most one use of an exactly dark reference.

## 1. The experimental assumptions

On a finite set $X$ of routes let $\mu(E)$ be the probability of a specified click with mask $E\subseteq X$ open. No open route gives probability zero. Each mask is a different setting. An ordinary probability at each setting does not make these numbers an additive probability measure on $X$.

Assume there is **no third-order interference** for all disjoint *sets* of routes $A,B,C$,

$$
 \mu(A\cup B\cup C)-\mu(A\cup B)-\mu(A\cup C)-\mu(B\cup C)
 +\mu(A)+\mu(B)+\mu(C)=0.
$$

This is the grade-two sum rule. The interference of two disjoint sets, given by their union score minus their separate scores, is additive in each argument over disjoint pieces by the displayed identity. Splitting into single routes thus gives the unique real symmetric matrix

```math
 \mu(E)=\mathbf1_E^\mathsf T H\mathbf1_E,\qquad H_{ii}=\mu(\{i\}),\qquad
 2H_{ij}=\mu(\{i,j\})-H_{ii}-H_{jj}\quad(i\ne j).
```

The same argument appears in [Sorkin's sum rules, equations 2–5](https://arxiv.org/pdf/gr-qc/9401003#page=6). Testing only triples of individual routes would miss a term supported on four or more routes.

For each $k$ suppose we can append $k$ independent uses of the same two-route reference. There is a nonnegative grade-two table $\mu_k$ on **all masks** in $`X\times\{+,-\}^k`$, with $\mu_0=\mu$. At each step require the rectangle rule

```math
 \mu_{j+1}(E\times T)=\mu_j(E)\nu(T)
 \quad\text{for every old mask }E\text{ and new mask }T\subseteq\{+,-\}.
 \tag{1}
```

Here $\nu$ is the click probability on the reference alone, with $\nu(\varnothing)=0$. In particular $E$ may select a correlated pattern of routes across **all earlier copies**. Separate masks on each individual system alone give a weaker premise. It suffices to have a finite chain obeying these rules through each desired depth, with the same base and reference. Intermediate tables in different chains can differ.

Write $2a=\nu(+)+\nu(-)>0$ for the sum of the single-route probabilities, and

```math
 \eta=1-\frac{\nu(\{+,-\})}{2a}.
```

The required destructive contrast is $0<\eta\le1$. Equal single-route probabilities are unnecessary. For a concrete reference prepare an equal two-path superposition and monitor its difference port. In that ideal model either path alone gives probability $1/4$ per launch, and the pair gives zero. Blocked launches count in the denominator. Renormalizing on transmission would change the table.

## 2. What is fixed by rectangles?

Let $H_j$ be the matrix of the old mask table. The next matrix, in blocks for the new sign, is

```math
 H_{j+1}=\begin{pmatrix} U&B\\B^\mathsf T&V\end{pmatrix}.
```

By uniqueness of the real symmetric matrix on indicator inputs, (1) fixes

$$
 U=\nu(+)H_j,\qquad V=\nu(-)H_j,\qquad B+B^\mathsf T=-2a\eta H_j.
$$

No equation here fixes the skew-symmetric part of $B$. Average the table with a second table obtained by interchanging the two signs on the new coordinate. This averaging just relabels the masks being scored. The new matrix becomes $H_j\otimes R$ in route-first order, with

```math
 R=a\begin{pmatrix}1&-\eta\\-\eta&1\end{pmatrix}.
```

Repeat backwards through the remaining coordinates. The average over independent label swaps has matrix $H\otimes R^{\otimes k}$ and still gives nonnegative scores on indicator inputs. **The tensor formula holds for this average.** For example take $H=I_2/4$, $\nu(+)=\nu(-)=1/4$ and $\eta=1/2$. Adding $`\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)/64`$ to $B=-H/8$ preserves every rectangle. All mask scores still lie in $[0,1]$, but the mask selecting $(1,+),(2,-)$ changes from $1/8$ to $5/32$. The calculation checks all 16 masks.

## 3. An ordinary mask for a signed direction

**Theorem.** Under the assumptions in section 1, $H$ is positive semidefinite. At finite depth $k\ge1$ every real $x$ with $|x_i|\le1$ satisfies

$$
 0\le x^\mathsf T Hx+
 \left(\frac{1-\eta}{1+\eta}\right)^k |x|^\mathsf T H|x|
 +\frac{2}{(1+\eta)^k}\sum_i H_{ii}|x_i|(1-|x_i|).
 \tag{2}
$$

Here $|x|$ denotes the vector of absolute values. For a binary string $t$ let $\chi(t)$ be the product of its signs. Independently open each route $(i,t)$ with probability

$$
 \pi_{it}=\frac{|x_i|+x_i\chi(t)}2.
$$

These numbers are either zero or $|x_i|$. For the averaged matrix $G=H\otimes R^{\otimes k}$ the expected click probability is

$$
 \pi^\mathsf T G\pi+\sum_{i,t}G_{it,it}\pi_{it}(1-\pi_{it}).
$$

Indeed independent choices multiply off the diagonal, and an indicator equals its own square. The constant vector and parity vector are orthogonal with squared length $2^k$ and eigenvalues $[a(1-\eta)]^k$ and $[a(1+\eta)]^k$ for the reference product. Each row has $2^{k-1}$ strings of the chosen parity. Substitution gives exactly (2) multiplied by

$$
 c_k=\tfrac14[2a(1+\eta)]^k>0 .
$$

Both correction terms in (2) vanish in the limit. Scaling covers arbitrary vectors. Equivalently every negative direction would force some ordinary mask at finite depth to have a negative score. The proof needs no probability distribution over unknown devices. Randomness here chooses masks. For this randomized test, the effect of all the label swaps reduces to a single fair choice of the overall sign of $\chi$, since each swap reverses parity.

**At perfect contrast** $\eta=1$ there is an exact shortcut. For integer counts $n_i$ choose $2^{k-1}\ge\max_i|n_i|$ and open exactly $|n_i|$ strings of the prescribed parity on row $i$. Since $R^{\otimes k}=a^k\chi\chi^\mathsf T$, the swap-averaged score is $a^k n^\mathsf T Hn$. No limit is needed for that list.

**Finite sensitivity.** The expected signal has the prefactor $c_k$. For nonzero base probabilities and arbitrarily deep chains with scores at most one, necessarily $2a(1+\eta)\le1$. Use $x$ supported on a base route with positive diagonal in (2) and its preceding equality. If every diagonal vanishes the theorem gives $H=0$. When the inequality is strict, absolute error in the averaged click probability is amplified exponentially upon division by $c_k$. For a balanced ideal dark port with $a=1/4$ and $\eta=1$, $c_k=1/4$ at every depth.

**Converse for bounded probabilities.** For a nonzero base table with all its scores in $[0,1]$, the exact requirements for such chains are $H\succeq0$, $2a(1+\eta)\le1$ and

```math
 R_0=\begin{pmatrix}\nu(+)&-a\eta\\-a\eta&\nu(-)\end{pmatrix}\succeq0.
```

For the last necessity fix any base mask $E$ with $\mu(E)>0$. Restrict all later masks to $E\times F$ and divide their scores by $\mu(E)$. This gives nonnegative chains starting at $\nu$ and using the same reference. Apply the theorem to that new base. For sufficiency use the actual tensor products $H\otimes R_0^{\otimes k}$. Positive semidefiniteness gives nonnegativity. For each pair of reference strings, the base masks $F,G$ over those strings contribute a factor $|\mathbf1_F^\mathsf T H\mathbf1_G|\le\sqrt{\mu(F)\mu(G)}\le1$. The sum of the absolute entries of the other factor is $[2a(1+\eta)]^k\le1$. This constructs compatible probability tables. A laboratory implementation would need its own argument.

## 4. Many target copies and only one fresh reference

Now allow copies of the **target** instead, with the same mask and rectangle premises. Restrict the fresh copy to any two distinct routes. If $H_{ij}<0$ for some pair, the two-route reference of section 1 is already present, provided $H_{ii}+H_{jj}>0$. This last condition follows from $`\mu(\{i,j\})\ge0`$. No external reference is needed in this case.

If all entries are nonnegative, self-composition alone can fail. For example

```math
 H=\tfrac16\begin{pmatrix}1&2\\2&1\end{pmatrix}
```

has total sum one. Every tensor power is entrywise nonnegative with total sum one. Every mask therefore gives a number in $[0,1]$, although $(1,-1)^\mathsf T$ has score $-1/3$. A diagonal matrix already passes. Otherwise choose $i,j$ with $H_{ij}>0$.

Suppose we can append **one** final two-route reference with both individual probabilities $s>0$ and joint probability zero, again under (1). Put $a=(H_{ii}+H_{jj})/2$ and $b=H_{ij}>0$. Averaging swaps on $k$ restricted target copies and the final reference gives

```math
 H\otimes\begin{pmatrix}a&b\\b&a\end{pmatrix}^{\otimes k}
 \otimes s\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
```

Open only the final sign matching $x_i$ on each base row $i$, independently retaining each of its $2^k$ strings with probability $|x_i|$. Divide the expected score by $s[2(a+b)]^k$. This gives

$$
 0\le x^\mathsf T Hx+
 \left(\frac a{a+b}\right)^k\sum_i H_{ii}|x_i|(1-|x_i|).
$$

Here the constant vector on the repeated copies has eigenvalue $(a+b)^k$ and their diagonal is $a^k$. This proves positivity even when $a=0$. Only one use of the dark port is needed per composite test, while the number of target copies is unbounded.

## 5. What goes into a finite check?

If the quadratic mask descriptions are exact and the rectangle identities at step $j$ are each accurate within $\varepsilon_j$ in absolute probability, let $\delta_0=0$ and set

$$
 \delta_{j+1}=2a(1+2\eta)\delta_j+8\varepsilon_j .
$$

At depth $k$ the actual swap-averaged table differs from the ideal product on every mask by at most $\delta_k$. Thus the right side of (2) is at least $-\delta_k/c_k$. To verify this, write $L(E,F)=\mathbf1_E^\mathsf T L\mathbf1_F$ and $L(E)=L(E,E)$. For symmetric $L$,

$$
 2L(E,F)=L(E\cup F)+L(E\cap F)-L(E\setminus F)-L(F\setminus E).
$$

Consequently a uniform diagonal mask error $e$ bounds the cross error by $2e$. The two new diagonal blocks after swapping each cost at most $\varepsilon_j$ on a mask. The sum of the original cross blocks has diagonal mask error at most $3\varepsilon_j$ by subtraction of the two single-route scores from the double-route score. Its cross error is at most $6\varepsilon_j$. Together these cost $8\varepsilon_j$. Propagating the old error through the ideal two-by-two matrix costs at most $2a\delta_j+4a\eta\delta_j$, as claimed.

This calculation assumes uniform control over the stated masks. It does not convert finitely many observed triples into a proof of grade two. If each measured table is within a known uniform tolerance of a quadratic table, include that tolerance when bounding rectangle errors and allow the quadratic surrogate to be negative by its tolerance at the final step.

## 6. What this would buy the observer

* **R551.** For each of the accepted and rejected tables $K,J$ in *Lists*, require a fixed positive scale taking its indicator scores to the corresponding click probabilities, together with the composition assumptions above. Then all signed-list tests follow. The three-label counterexample in section 4 of *Lists* has both tables entrywise nonnegative. After a common scaling to make the sum of all their entries one, the block diagonal matrix $K\oplus J$ passes every indicator test at every tensor power. Its negative signed direction survives scaling. This explains why some additional resource or constraint matters.
* **R547.** For each finite family of journeys of one order, the required identification is that the symmetric part of the matrix of based cycle-bag scores, up to one positive factor for the family, is the matrix obtained by polarizing the click probabilities. Then even unrestricted signed counts pass. Recovering one complex trace table still uses the separate reversal rule, consistent labels and exchanges at every finite order. The mask theorem alone supplies no such identification or reversal rule. The issue differs from R506's tensor powers of positive maps on matrices. Here positivity is initially tested only on indicators of subsets.
* **Physical access.** A recorded classical history can be selected after the run, but such selection alone has additive probabilities and cannot supply the destructive reference. An interference experiment needs stable masks across which the same quadratic description holds. Reading a route, allowing hidden changes when a mask changes, or retaining a protected tag may change the experiment. The note *When can an observer combine routes while leaving an old record alone?* gives a three-route example where every pair permits an exact conditional superposition and all three together do not. The task here asks only for click probabilities on masks. The ability to prepare that specified output state is a different requirement.

**Finite example.** In that R551 three-label example the scaled rejection matrix is

```math
 H=\frac1{39}\begin{pmatrix}1&2&2\\2&4&3\\2&3&4\end{pmatrix}.
```

At $x=(-1,1/4,1/4)$ and $\eta=1/2$, the right side of (2) multiplied by $312$ is $-1+31/3^k+24(2/3)^k$. It is negative at $k=8$. The calculation also selects a particular mask by retaining, at each decision, the choice with smaller conditional mean. For an ideal dark port the integer shortcut exposes $(-4,1,1)$ at $k=3$. These are contradictions in candidate tables, never predictions of physically negative probabilities.

## 7. Relation to prior work

[Boës and Navascués, Lemmas 2 and 3](https://arxiv.org/pdf/1609.09723#page=4) give examples with arbitrarily late failures under self-composition and detect a negative direction by composing with a tailored quantum decoherence functional. [Dowker and Wilkes, equation 3.3](https://arxiv.org/pdf/2011.06120#page=7) multiply the full decoherence functionals. Their [Lemma 12 and Theorem 4](https://arxiv.org/pdf/2011.06120#page=16) establish the dichotomy between strong positivity and nonnegative entries under repeated composition. The positive-entry exception and the general idea of testing positivity through composition therefore have direct precedents.

Here the system is finite. We assume grade two on every joint mask space and multiplication only for diagonal rectangle scores at each extension. We use one repeated binary reference with any fixed destructive contrast, or self copies and one exact dark port. The swap argument handles terms left open by the rectangle data. The conclusion concerns the **real symmetric** matrix inferred from masks. It does not identify unmeasured imaginary entries of a complex decoherence functional. Weak positivity of all events in a histories formalism also does not by itself make every event an accessible detector setting. No priority claim is made.

Run **python -B masks.py** with Python 3.11 and assertions enabled. The calculation checks finite examples using rational arithmetic. The general proofs are written mathematics and the tests use no physical data.
