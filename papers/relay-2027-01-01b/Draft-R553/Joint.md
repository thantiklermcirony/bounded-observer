# Can observers earn the right to reuse a reference?

**Daniel John Murray · Bounded Observer · Working note after R552 · 1 January 2027**

[Starting rules](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2027-01-01b/Draft-R552/Unsigned.md) · [Previous reduction](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2027-01-01b/Draft-R552/Reference.md) · [Lean algebra](Mix.lean) · [Lean log](Mix-log.txt) · [Exact checks](mix.py) · [Results](mix.txt) · [Physical assumptions](Bench.md)

Two weak lists of alternatives, combined in the same apparatus, could in principle produce a huge reading. Suppose there is some finite ceiling on the ratio of that reading to the sum of the separate readings, across all finite sizes. We do not specify the ceiling. Under the rules below the **best possible ceiling is then exactly two**, and one common finite complex trace description follows. Conversely, even allowing a separate finite ceiling at every size leaves room for incompatible records.

This is a written reconstruction and a counterexample. Six algebraic steps have been checked in Lean. The passage from lists to those steps and the whole implication are not yet formalized. No experimental claim is made.

## What goes in

Use the word, echo, permutation and cycle rules of R552. Labels form a monoid with involution. Write $B_{ij}$ for the bag of words read from the cycles of the relative endpoint permutation of journeys $i,j$ of the same order $k$. Echo reverses composition and $B_{ji}=\bar B_{ij}$. In particular two identity-permutation journeys with disjoint active slots give the words of the first echoed, those of the second unchanged, and idles elsewhere. Disjoint appended blocks add their bags.

Assume real $S$, $S(\emptyset)=1$, whole reversal $S(\bar X)=S(X)$ and idle scaling $`S(X+\{1\})=dS(X)`$ with $d>0$. Define
$$
 r(X)=d^{-|X|}S(X),\quad
 V(Y)=\tfrac12[r(Y+Y)+r(Y+\bar Y)]-r(Y)^2 .
$$

1. Require $V(Y)=0$ for packets of one and two words. Repetitions count. Require one finite packet $P$ with $r(P)=-a<0$ and $V(P)=0$. If it has one or two words the duplicate test is already included.
2. Ordinary lists have $Q_k(U)=\sum_{i,j\in U} S(B_{ij})\ge0$ with repeated entries allowed.
3. For ordinary lists $U,V$ of the same order require, for **some** finite $C$ independent of order and lengths,

```math
 Q_k(U+V)\le C\,[Q_k(U)+Q_k(V)] .\tag{1}
```

Here $+$ concatenates lists, keeping the cross comparisons. This is not a rule about mixing classical outcome frequencies. There is no assumed physical space or clock. The shared meaning of labels and of joining lists is still input.

Because all the expressions are homogeneous quadratics, clearing common denominators and taking limits at each fixed order extends the tests to nonnegative real weights. Write $q_k=d^{-k}Q_k$ and $b_k$ for its bilinear cross term, so $q_k(U+V)=q_k(U)+q_k(V)+2b_k(U,V)$. Testing two copies of the all-idle journey gives $C\ge2$.

## 1. Calibrate the reference from (1)

Write $s=|P|$ and $`E(X)=\{x^*x:x\in X\}`$ retaining multiplicity. Use $m$ placements of $P$ and $m$ of $\bar P$, all on different sets of $s$ fresh slots, with fixed endpoints. A journey carries just one placement and is otherwise idle. Let $L_m$ be their average with weights $1/(2m)$. Let $I$ be all idle and $Z_m=aI+L_m$. All weights are nonnegative.

Each pair of different placements reads the two corresponding packets, with the first echoed. If we pretend this holds also on the diagonal, the average for $L_m$ is $[r(P+P)+r(P+\bar P)]/2=a^2$. On the actual diagonal one replaces $r(P+\bar P)$ by $r(E(P))$ or $r(E(\bar P))$. Also $b_k(I,L_m)=-a$. Thus
$$
 q_k(Z_m)=A/m,\quad A=\tfrac14[r(E(P))+r(E(\bar P))-2r(P+\bar P)]\ge0 .
$$
Both orientations matter. In one complex dimension the phase $\exp(2\pi i/3)$ has real part $-1/2$. Averaging only that phase in fresh positions leaves a squared residual of $3/4$ after centering.

Take any background $X$ on other slots, with fixed endpoints. Its journey $J_X$ has normalized score $B=r(E(X))$. Padding with idles preserves this. By whole reversal,
$$
 b_k(J_X,Z_m)=D(X)=\tfrac12[r(X+P)+r(X+\bar P)]+a r(X).
$$
This number is independent of $m$. Take $m=n^2$ for integer $n\ge1$. Concatenating $n Z_m$ and $J_X$ gives
$$
 0\le A+B+2nD(X)\le C(A+B).
$$
Only $D(X)=0$ works for every $n$. This proves the reference identity against every background, without assuming it even for one of them beyond the stated tests. The proof uses (1) only on these particular pairs. No isometry condition on the reference is needed.

**Finite version.** If the duplicate error is $V(P)$, the actual centered score is $R_m=V(P)+A/m\ge0$. Applying both inequalities to the two lists at arbitrary nonnegative relative weights gives
$$
 -\sqrt{B R_m}\le D(X)\le(C_k-1)\sqrt{B R_m} .\tag{2}
$$
For positive scores, balance the two scaled scores and divide. Zero scores follow by taking the other weight arbitrarily large relative to the nonzero side. This bound assumes a valid order-specific ceiling $C_k$ for the tested pairs and all relative multiplicities. With exact duplication even $\liminf_{k\to\infty} C_k/\sqrt k=0$ suffices by choosing $m=\lfloor(k-|X|)/(2s)\rfloor$ and padding. This is a sufficient rate. No sharp threshold is claimed.

## 2. Recover subtraction from ordinary lists

Fix an old order $k$, any finite set of journeys and signed coefficients $c_i$. For $c_i\ge0$ append the fresh all-idle block with weight $a c_i$. For $c_i<0$ instead append $L_m$ with weight $|c_i|$. All new weights are nonnegative. To compute a comparison with old bag $X=B_{ij}$, divide the new unnormalized score only by $d^{2ms}$ for the extra slots. This retains exactly $S(X)$ for an idle appendage, even if $`|X|<k`$.

After removing the $|c_i c_j|$ weights the cases are as follows.

* Two positive signs give $a^2 S(X)$.
* Opposite signs give $-a^2 S(X)$ by $D(X)=0$.
* Two negative signs give $a^2 S(X)$ plus
$$
 \frac{d^{|X|}}{4m}
 \left[r(X+E(P))+r(X+E(\bar P))-2r(X+P+\bar P)\right].
$$
Indeed, for distinct placements, averaging independently over the two orientations applies calibration twice, first against $X+P$ or $X+\bar P$, then against $X$. Only the $2m$ coincident placements need correction.

Consequently $0\le a^2 Q_k(c)+F/m$ for a fixed real $F$ independent of $m$. Sending $m$ to infinity gives full signed positivity since $a>0$.

## 3. Why two follows

For completeness, apply signed positivity to disjoint replicas of each packet $X$ in any finite family. Divide the coefficient of each packet equally over its $m$ replicas. The resulting normalized matrix is $H(X,Y)=r(\bar X+Y)$ plus a diagonal correction $(r(E(X))-r(\bar X+X))/m$. The limit is positive semidefinite. In this form $([Y]+[\bar Y])/2-r(Y)[\emptyset]$ has squared length $V(Y)$. For short $Y$ this vanishes, so pairing it with $[\bar X]$ gives short reversal on every background. Undo normalization. The [R547 reconstruction](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2027-01-01b/Draft-R552/Relative.lean) gives one finite complex star representation with $`S(X)=\mathrm{Re}\,\prod_{x\in X}\mathrm{Tr}\,T(x)`$, with dimension $d$ necessarily integral.

For signed positive forms $2Q(U)+2Q(V)-Q(U+V)=Q(U-V)\ge0$. Hence $C=2$ works and identical idle lists attain equality. Conversely a finite complex trace representation with positive dimension and the specified negative packet automatically satisfies every premise, including (1) with $C=2$. Assuming two directly would have assumed signed positivity in another form. The argument allows any common finite ceiling.

## 4. A failure invisible at any chosen initial range

Choose any odd $N\ge5$. Use two labels $1,g$ with $g^2=1$ and $`g^*=g`$. Let $j$ count occurrences of the reduced word $g$ in a bag. Set $d=3$ and

```math
 r(X)=
 \begin{cases}
 1 & j\ge N\ \text{and }j\text{ odd},\\
 (-1/3)^j & \text{otherwise}.
 \end{cases}
```

The original values $(-1/3)^j$ are genuine, with $T(g)=\mathrm{diag}(1,-1,-1)$. The change only increases individual comparisons. Therefore every ordinary list at **every** order stays nonnegative. Whole echo, idle scaling, the short duplicate tests and the negative singleton all survive. All comparisons of order below $N$ are unchanged. Even $|r|\le1$ survives.

Every order separately admits $C_k=2\cdot 3^k$. In the genuine representation all journey operators, including all endpoint permutations, fix the all-first-basis tensor. The unnormalized ordinary score is the squared Hilbert–Schmidt norm of their sum and is at least the square of the list length. Increasing entries preserves this lower bound. The absolute entry bound $3^k$ gives the claimed upper bound on joining.

At order $N$ take the idle journey, a flip of one position, and a flip of all positions. With fixed endpoints their normalized comparison matrix is

```math
 \begin{pmatrix}1&-1/3&1\\-1/3&1&t\\1&t&1\end{pmatrix},
 \qquad t=3^{1-N}.
```

Weights $(3,1,-3)$ give $-1-6t$. Thus no common trace representation exists. This differs from [the earlier delay construction](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2027-01-01b/Draft-R552/Depth.md), where short reversal holds and an ordinary list eventually fails. Here **no ordinary nonnegativity test ever fails**. It is stability of comparison that breaks.

There is a direct unsigned witness of unbounded amplification. On $m$ blocks of $N$ slots choose either idles or all flips on each block. Collect the even and odd parity choices in separate equally weighted lists, each normalized to total weight one. Across the two lists every entry is one. Within either list the mean is
$$
 W_m=\left(\frac{1+3^{-N}}2\right)^m+
     \left(\frac{1-3^{-N}}2\right)^m
$$
by the even binomial sum. Their joining ratio is $1+1/W_m$, which diverges. With $N=5$ the ratio at 40 slots is approximately 128.94. This is a constructed table, not a detector observation.

## 5. What the outside reader's test changes

We have exchanged a rule about a particular reference in every possible context for a restriction on how fast two ordinary lists can amplify one another. This gives a quantitative test and isolates a physical question. Why should ratios on unnormalized record lists be bounded when the observer, apparatus and costs are included? A detector with a finite maximum by itself gives no such guarantee when the denominator can approach zero. Normalizing each list independently can destroy the comparison. The operations must be comparable on the same scale, including padding and repetitions.

The next test is to derive a ceiling for the specific scaled pairs in section 1 from an independently justified resource or conservation law, or to exhibit a resource-respecting device that evades it. A useful experiment would measure the separate and joined readings, with independent calibration and uncertainty bounds, and try to rule out the ratio two. It would test the entire measurement model along with the reconstruction. No finite success establishes the all-order hypothesis.

Run `python mix.py` for the exact rational examples. The Lean file imports the same InsideKernel.Law installation as the [R552 verification guide](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2027-01-01b/Draft-R552/README.md). Its scope is arithmetic after the identities have been supplied. It does not formalize the full list construction or the counterexample family.
