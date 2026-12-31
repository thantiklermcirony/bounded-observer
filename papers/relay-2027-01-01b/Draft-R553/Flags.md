# What survives when a label is erased?

**Daniel John Murray · The Bounded Observer · R553 · 1 January 2027**

[Formal statement and proof](Archive.lean) · [Assumptions and evidence](README.md) · [Exact examples](flags.py) · [Results](flags.txt)

Place two circles and two diamonds in two columns. Initially each column has one of each. Exchange a circle and a diamond so that the first column has two circles and the second has two diamonds. If an instrument truly forgets which column a token came from, its accepted reading must be unchanged. What happens to the other reading?

For a toy detector assign a score $Q(x,y)=x^2+y^2$ to a column with $x$ circles and $y$ diamonds. The columns first score two apiece, then four apiece. If the first arrangement is accepted in full, and acceptance ignores the columns, four units must be rejected in the second. That rejection **measures a difference using only nonnegative readouts**.

## The operational rule

Fix any finite menu of journeys and its real comparison table $H$. A list $p$ gives a nonnegative weight to each journey. Its score is $Q(p)=\sum_{ij}p_i p_j H_{ij}$. Two lists $p,q$ use different tags. Require the following consistent alternatives.

* Reading the tags gives nonnegative scores $Q(p),Q(q)$.
* Reading a flag instead gives nonnegative scores $A(p+q),R(p,q)$. The total is unchanged. Only the accepted score must ignore the division into tags.
* When the two tagged lists are identical the flag always accepts the recorded signal, $R(p,p)=0$.

These are conditions on a possible table of measurements. They do not assume a physical erasure process is available. All readings must use a common scale. One operational realization is to keep a third outcome as a reference. Divide each event probability by that of the reference in the same trial design. If the reference probability is $b>0$ and the three categories are exhaustive, $b=1/(1+Q(p)+Q(q))$. With the other setting the same $b$ gives probabilities $b,bA,bR$. The reference can vary across configurations. Whether its odds actually preserve the meaning of a score across configurations is a physical assumption. Lost events need their own accounting.

## Exact content

An equal split of the same combined list gives
$$
 A(p+q)=2Q((p+q)/2)=Q(p+q)/2.
$$
Conservation then determines the second reading,
$$
 R(p,q)=Q(p)+Q(q)-A(p+q)=Q(p-q)/2.
$$
Every signed vector can be written as $p-q$ with nonnegative lists. Conversely, if the quadratic form is nonnegative on signed vectors, both formulas work. Thus **consistent flag readouts on all lists are equivalent to positive semidefiniteness of the symmetric comparison form**. This equivalence is a precise accounting of the cost of the assumption. Positivity has an interpretation as a check on ordinary readings. It does not follow from finite memory. In particular, erasure without perfect acceptance of identical inputs would allow the uninformative rule $A=0$.

The [Lean proof](Archive.lean) uses doubled lists to avoid requiring a physical half-token. Its inputs allow all nonnegative real weights. For integer lists the same signed test follows by comparing $(2p,2q)$ with $(p+q,p+q)$. Clearing denominators and continuity of the quadratic form suffice for the extension. The latter observation about integer-only tests is written here.

## From the flag to a common matrix description

The remaining inputs specify which comparisons the observer can make. Words compose associatively with an idle and an involution that reverses order. A journey has a word per slot and a permutation of the endpoints. Comparing two journeys yields a bag $B_{ij}$ of words, one per relative permutation cycle. Multiply the echoed first words and second words in the order given by the [cycle rule](Relative.lean). Write $H_{ij}=S(B_{ij})$. This assumes the labeling, the exchange operation and access to every finite order.

Assume $S(\emptyset)=1$, $S(\bar X)=S(X)$ and a positive idle score $`d=S(\{1\})`$ with $`S(X+\{1\})=dS(X)`$. For each packet $Y$ of one or two words, repetitions included, ask only how it compares to its own duplicate,
$$
 S(Y+Y)+S(Y+\bar Y)=2S(Y)^2.
$$
Both words are reversed together. At most four words occur in these duplicate tests. Word length and the orders of the flag tests remain unrestricted.

**Theorem.** Under positive idle size, these rules and the flag test on every journey menu hold if and only if there is one finite complex matrix representation $T$ with

```math
 S(X)=\mathrm{Re}\,\prod_{x\in X}\mathrm{Tr}\,T(x),\qquad
 T(1)=I,\quad T(xy)=T(x)T(y),\quad T(x^*)=T(x)^\dagger .
```

The dimension is $d$, which is thereby an integer. The equivalence is [Inside553.flag_reconstruction](Archive.lean). The earlier size evaluation is Inside547.read_size in [Relative.lean](Relative.lean). No negative reference or prescribed gain appears in this version. The flag is a stronger operational requirement than nonnegativity of single lists.

### How the duplicate check travels

Normalize $r(X)=S(X)/d^{|X|}$. Give each packet its own disjoint positions, filling unused slots with idle. Distinct packets then compare as $H(X,Y)=r(\bar X+Y)$. In a self-comparison the same slot is occupied twice, so the entry is $`r(\{x^*x:x\in X\})`$ instead. Make $m$ copies of each packet on fresh slots. For any fixed coefficient vector the signed quadratic score has the form $m^2 q+m e$, with $q$ the desired form of $H$ and $e$ a fixed correction for equal copies. Its nonnegativity for every $m$ forces $q\ge0$.

In this form the formal vector $[Y]+[\bar Y]-2r(Y)[\emptyset]$ has zero squared length by the duplicate test. Pairing it with $[X]$ must therefore give zero. Undoing normalization yields the reversal identity against any background $X$. The R547 proof then gives one trace model. This argument, including construction of the disjoint copies and the step from four packets to arbitrary backgrounds, is checked in Lean.

## A finite experimental check

Measure the rejected odds for an equal split and the difference in accepted odds between it and the tagged arrangement. With the same scale and exact total accounting,
$$
 R(p,q)=Q(p-q)/2+R(s,s)+[A(s,s)-A(p,q)],\qquad s=(p+q)/2 .
$$
Here the accepted score is allowed to depend on both arguments. If the equal-input rejection is at most $\delta$ and the change at most $\epsilon$ in absolute value, one obtains $Q(p-q)\ge-2(\delta+\epsilon)$. This finite correction is written mathematics. It requires independently justified simultaneous uncertainty limits. Postselection or a gain change can mimic a violation.

The included [examples](flags.txt) test the identities on 6,480 rational configurations. Changing the off-diagonal comparison to $3/2$ with unit diagonal gives an impossible rejection of $-1/2$ for two singletons. The program detects the conflict. No experimental observation was made.

## What remains

The theorem describes the record table. The identity of histories, the existence of an unbiased flag, the common odds interpretation, quadratic composition and the availability of arbitrarily large finite comparisons remain obligations for a physical theory. A finite apparatus that retains a hidden route label need not admit the required readout. Neither unique dynamics nor probabilities of all possible measurements follow from this equivalence. The next test is whether independent observers can check the same acceptance rule with a retained bypass and a deliberately protected record, including all losses.
