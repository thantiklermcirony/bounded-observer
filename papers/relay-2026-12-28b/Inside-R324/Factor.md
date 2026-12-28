# What could force one count per flux?

**Daniel John Murray · The Bounded Observer · R324 · Mathematical study for review**

[Overview](README.md) · [Calculation](square.py) · [Results](square.txt) · [Lean](Cut.lean) · [Clock comparison](Clock.md)

Suppose an independent finite system sits at a cut. Could it mimic a constant term in a geometrical action? Two different opening angles put a strong constraint on the answer.

## 1. Specify the comparison before taking a ratio

Take a positive normalized reduced state $\rho$ at fixed flux. For $s>0$ write $Z_s=\mathrm{tr}(\rho^s)$. The angle convention in this study associates three, four and five equal blocks around a square with $s=3/4,1,5/4$. A background coefficient $\log w$ with curvature contribution $(1-s)\log w$ multiplies $Z_s$ by $w^{1-s}$. These are **hypotheses about how the geometry and moments correspond**. No analytic continuation for an arbitrary discrete geometry is implied.

Divide out a specified base signal. Assume the remaining multiplier is supplied by tensoring with a single normalized finite state $\sigma$ independent of the base. This factorization holds, for example, for a pure fixed-flux baseline and a new pair of entangled endpoint labels whose reduced spectrum is independent of flux. Let $p_i>0$ be the nonzero eigenvalues of $\sigma$ with multiplicity. The two remaining multipliers are

$$
 A=\sum p_i^{3/4},\qquad B=\sum p_i^{5/4}.
$$

If $A=w^{1/4}$ and $B=w^{-1/4}$ for the **same** positive $w$, then all nonzero probabilities are equal and $w$ is their number. Conversely a flat spectrum of rank $D$ supplies $D^{1-s}$ at every order. In particular an added factor of this kind cannot have negative log weight.

**Proof.** Put $u_i=p_i^{1/4}$. The normalized fourth-power sum equals one. Expansion gives

$$
 \sum_i u_i^3 (u_i-B)^2 = B(AB-1).
$$

Thus $AB\ge1$, and equality forces each $u_i=B$. For $D$ occupied labels this implies $DB^4=1$, $A^4=D$ and $\mathrm{tr}(\sigma^2)=1/D$. This elementary equality case is also the equality case of Cauchy–Schwarz. The [Lean proof](Cut.lean) starts with positive fourth roots and checks the sum, rigidity, integer count and purity.

**What the theorem counts.** It counts the rank of an independent extra state at one cut. A nonuniform base, a continuous flux integral or a general term added to an action is not such a state. The argument does not say that the total entropy of an interacting field must equal the logarithm of an integer. Nor does it require a local logarithmic weight to be an integer multiple of an arbitrarily selected unit of entropy.

## 2. A finite-error test

There is always a nonnegative integer $N$ such that

$$
 \boxed{(1-N B^4)^2\le 36(AB-1).}
$$

For a measured pair, if every point of its joint error region either has $AB<1$ or violates this inequality for every integer, the independent finite-factor account fails. A pass is necessary only. The bound constrains an effective count. Extra labels of tiny probability can make the actual rank much larger.

To prove it put $z_i=u_i/B$ and count $N$ entries with $z_i\ge5/6$. Set $e_i=1-z_i^{-4}$ for those entries and $e_i=1$ for the rest. Then $\sum p_i e_i=1-NB^4$. For every $z>0$ the corresponding error obeys $e^2\le36(z-1)^2/z$. Below the threshold use $1-z>1/6$. Above it factor $1-z^{-4}$ and use

$$
 z^{-1}(1+z^{-1}+z^{-2}+z^{-3})^2\le
 (6/5)(1+6/5+(6/5)^2+(6/5)^3)^2 <36 .
$$

The weighted mean square dominates the squared mean. Finally $\sum p_i(z_i-1)^2/z_i=AB-1$. The full finite-sum implication is [machine checked](Cut.lean) in the statement called **near_integer**. The [replay](square.txt) also tests 4,096 spectra.

## 3. Why exact subdivision alone permits every integer

For a fixed Abelian flux label $q$ give each end of an oriented link an additional index $a,b=1,\ldots,D$. Split by the isometry

$$
 V|q,a,b\rangle=D^{-1/2}\sum_c|q,a,c\rangle|q,c,b\rangle .
$$

Distinct input basis elements have orthogonal normalized images. Either order of splitting again gives

$$
 D^{-1}\sum_{c,d}|q,a,c\rangle|q,c,d\rangle|q,d,b\rangle .
$$

Both sides agree about $q$. Joining by $V^\dagger$ reverses the split on its image. A fixed input basis state has a maximally entangled pair at the new cut, contributing $\log D$. This is the familiar matrix-index structure of extended gauge links. Here we attach a neutral copy to an otherwise Abelian label to exhibit the freedom. It changes the physical memory available. Measurements of the flux alone cannot determine that extra memory. The example preserves the flux distribution, isometry and coassociativity at every finite depth. It does not preserve a stipulated minimum local dimension.

If instead the physical link has only one vector per flux, and a fixed flux must split into that same flux on both sides, the image is unique up to phase. Its extra count is one. That minimal representation is an additional physical input.

## 4. A fractional impostor

The independent-factor condition is essential. Even on the **same two-dimensional space**, changes to a pre-existing spectrum can fool both angles.

For $p=(x,1-x)$ let $A(x),B(x)$ be the above moments. The product $A(x)B(x)$ at $x=1/4$ lies strictly between its values at 0.001 and 0.01. [Rational brackets](square.py) for fourth roots certify both signs. Continuity gives a solution $x$ in this interval with the same product as at $1/4$. Then

$$
 \frac{A(1/4)}{A(x)}=w^{1/4},\qquad
 \frac{B(1/4)}{B(x)}=w^{-1/4}.
$$

On $(0,1/2)$ the first moment increases strictly from 1 toward $2^{1/4}$, so $`1<w<2`$. Numerically $x\approx0.00955201$ and $w\approx1.647798$. The purity ratio instead suggests about 1.569726. A third moment rejects the interpretation. Two fitted angles alone cannot establish that the underlying system gained any labels.

With **all** positive orders in an interval the ratio rule is more rigid. Write the old nonzero spectrum as $p_i$, the new one as $q_j$. The identity $\sum_j q_j^s=w\sum_i(p_i/w)^s$ extends to every real $s$ by analyticity of finite exponential sums. At $s=0$ this gives the ratio of ranks. Comparing the largest bases as $s$ tends to infinity, then removing those terms and repeating, gives the old eigenvalues divided by $w$ with their multiplicities multiplied by $w$. The required multiplicities must be integers. Equal finite ranks force $w=1$. Ranks can change by rational factors, for example a uniform rank-two state replaced by a uniform rank-three state. This illustrates again why an independent added factor is a meaningful restriction.

## 5. A direct operational distinction

With two independently prepared copies at fixed flux and access to the extra factor, test the antisymmetric projector $(I-S)/2$ on the two same-side reduced states, where $S$ exchanges them. In a product basis the swap expectation is $\mathrm{tr}(\sigma^2)$. For a uniform extra label,

$$
 P_-=(1-1/D)/2 .
$$

For $D=1$ this probability is zero. For any integer $D\ge2$ it is at least $1/4$. Seventeen independent ideal trials miss all such events with probability at most $(3/4)^{17}<0.01$. This is a one-sided test of two stipulated alternatives. It presumes independent copies, the correct subsystem, identical preparation, a permitted swap and perfect readout. It gives no such bound for arbitrary tiny departures from purity. The [group example](Groups.md) shows why the swap itself may be inaccessible.

## Sources and status

The dependence of gauge entropy on the observable algebra and the treatment of boundary representation indices are established subjects. See [Donnelly on lattice gauge entropy](https://arxiv.org/abs/1109.0036) and [Donnelly and Wong on cutting and gluing](https://arxiv.org/abs/1811.10785). The [controlled-swap estimator](https://arxiv.org/abs/quant-ph/0203016) has longstanding precedent. The relation between a geometric deficit and the effective action is discussed for a specified class of states by [Cooperman and Luty](https://arxiv.org/abs/1302.1878). Those results do not supply our finite-factor assumption. This study tests the consistency of such an interpretation and claims no priority for the underlying inequalities or constructions.
