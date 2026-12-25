# The same equilibrium, different motion

**R167 · An interaction menu, its forced charge ratios and two tests without clock readings**

[Overview](README.md) · [One-register figure](index.html) · [Two-register comparison](Twin.md) · [Simulation](rebuild.txt) · [Meter results](compare.txt)

## 1. What the interactions force

Use $n\ge2$ binary sites with occupation projectors $`N_j=|1\rangle\langle1|_j`$. A Hermitian generator $K$ has any diagonal and exactly the following nonzero off-diagonal connections, in every context of the other bits.

* Exchange $10\leftrightarrow01$ on sites 1 and 2.
* Exchange $110\leftrightarrow001$ at every consecutive triple.

Assume the all-zero vector is a simple eigenstate and that the sampled step $U=e^{-i\tau K}$ keeps distinct eigenvalues of $K$ distinct as phases. Thus $U$ and $K$ have the same spectral projectors. Both assumptions are checked analytically below for two examples.

Any conserved additive Hermitian operator $A$ must preserve the simple vacuum line. Acting on the vacuum its off-diagonal one-site entries go to distinct single-excitation vectors. So all vanish. Write the result as a scalar plus $\sum_j a_j N_j$. Commutation with the nonzero connections gives

$$
a_1=a_2,\qquad a_{j+2}=a_j+a_{j+1}.
$$

The converse holds on every matrix entry. Thus up to scalars there is exactly one direction $Q=\sum_j h_j N_j$, with primitive positive weights $1,1,2,3,5,\ldots$. [Rotor.series](Rotor.lean) checks uniqueness given the recurrence. The Fibonacci ratios follow from this particular set of transitions. They are a testable consequence of the menu. Nothing here makes that menu universal.

With one idle branch and one $U$, both of positive weight, [the equilibrium theorem](Equilibrium.md) applies. At a prescribed interior mean the output has occupation odds $e^{-\theta h_j}$ with one multiplier $\theta$. The generator $K$ itself includes interactions. A generator proportional to $Q$ would never change any occupation.

## 2. Why even a partially singular start can work

There is a direct proof for this family that also covers any product starting at positive entropy. If a stationary product is singular its support $L$ is a tensor product of full sites and fixed lines, invariant under $U$ and hence $K$. Since $Q$ commutes with $K$, so does $e^{-sQ}$. Hence $e^{-sQ}L$ is invariant under $K$ for all $s$. As $s$ increases without bound each full site stays full, and each fixed line tends to the coordinate line for zero unless it was already fixed at one. The limit of the subspace projections is therefore a coordinate face of the same dimension and still invariant by continuity.

A coordinate face is invariant only if no allowed connection leaves it. The first two sites must both be free or both fixed equal. If both are free and the next fixed, choose their common bit opposite the fixed one. The triple move leaves the face. Thus freedom propagates. If both are fixed equal, the next must be fixed the same way or a triple can again leave. Thus a proper invariant face has **no** free site. The original singular product therefore has rank one.

Every positive-entropy starting product has mean strictly between the two extremes of $Q$ because the extreme eigenspaces are one-dimensional. There is a full-rank Gibbs state at that mean. Entropy never decreases under the unassisted rebuilding step $X\mapsto\Pi T(X)$. All accumulation points are stationary products by [Section 6](Equilibrium.md). The only candidate at positive entropy is the desired Gibbs state. This also handles pure starts that gain any entropy. The frozen vacuum remains a boundary case. None of these convergence statements pertains to a single isolated unitary orbit.

## 3. Two explicit generators

For four sites let $B_{12}$ denote the Hermitian exchange of the first two patterns, zero on other patterns. Similarly $B_{123},B_{234}$ denote the triple connections. They act identically on all spectators. Use

$$
Q=N_1+N_2+2N_3+3N_4,\qquad g=0.30,
$$

```math
K_0=Q+gB_{12}+0.22 B_{123}+0.32 B_{234},\qquad
K_1=K_0+\sqrt3\,g (N_1-N_2)(I-N_4).
```

Call these aligned and detuned. All added terms preserve $Q$. The vacuum has eigenvalue zero. In charge one the two eigenvalues are $1\pm g$ or $1\pm 2g$. On every higher sector the perturbation norm is bounded by $0.84+\sqrt3 g<1.36$, giving a strictly positive lower bound and an upper bound below $8.36<2\pi/0.7$. Thus the vacuum is simple and sampling at $\tau=0.7$ causes no aliasing.

The [replay](rebuild.py) starts from independent sites with occupations $(0.4,0.3,0.2,0.1)$ and upper off-diagonal entries $(0.15,0.08i,-0.12,0.14i)$. Each determinant is positive. The mean is $7/5$. Both generators give the same equilibrium with $\theta=\log2$,

```math
(p_1,p_2,p_3,p_4)=(1/3,1/3,1/5,1/9),\qquad
\Pr(b)=\frac{128}{405}\,2^{-Q(b)}.
```

These predictions apply to all product inputs at this mean covered by Section 2. With idle probability $1/4$, both unassisted runs reach Frobenius error below $10^{-7}$ after 1,000 steps. The transient histories differ. [Cycle](Cycle.md) gives the same local limit from a different, exactly periodic construction.

## 4. A single-register record

Charge 1 consists of $1000,0100$ and charge 6 of $1011,0111$, in the indicated order. On either pair $K_0=qI+gX$, where $X$ interchanges the basis states. $K_1$ adds $\sqrt3 g Z$ in charge 1 alone, with $Z=\mathrm{diag}(1,-1)$. In charge 6 both transition probabilities equal $x=\sin^2(gt)$. In charge 1 the aligned law gives $x$ while detuning gives $\sin^2(2gt)/4=x(1-x)$, since $(X+\sqrt3 Z)^2=4I$.

Introduce an independent bit starting in $(I+aZ)/2$, $0\le a\le1$. Use the single time-independent generator

$$
C(K\otimes I)C,\qquad C=(I-N_1)\otimes I+N_1\otimes X .
$$

$C$ is its own inverse, so exponentiation places $C$ on each side of the original evolution. Both $C$ and the generator preserve $Q\otimes I$. In a basis path the bit flips precisely when the first occupation changes. For a fixed final logical state the two possible initial states give opposite flip parities. The initial bit is diagonal, so the data coherences give zero interference in the final bit probabilities. Thus the joint reading of sector and bit suffices even with arbitrary initial data independent of the meter, if the relevant sector has positive probability. The coupling to the proposed motion is supplied. No complete controller or memory reset follows from this construction.

Assume both sectors sample the same distribution of times and have the same meter bias. Write $c=\mathbb E x$, $b=(1-a)/2$, and let $R_q$ denote the probability of reading one given charge $q$. Then $R_6=b+ac$ under either law. The difference satisfies

```math
R_6-R_1=
\begin{cases}
0 & \text{aligned},\\
a\mathbb E x^2=a(c^2+\mathrm{Var}\,x)\ge ac^2 & \text{detuned}.
\end{cases}
```

[Internal.hiddenTime](Internal.lean) verifies the finite average inequality. Taking $a=0.8$ and equal weights on $x=0,1/2,1$ gives $R_6=1/2$ and $R_1=1/2$ or $1/6$. [Adjust these values](index.html). Blind cases include $a=0$ or $c=0$. Different timing laws in the two sectors can mimic a difference. [The paired test](Twin.md) puts the two sectors in the same run.

For independently certified $a\ge0.8$ and $c\ge0.5$, the two predictions for the difference are separated by at least 0.2. Choose detuning above a measured difference of 0.1. With $N$ independent readings in each sector, the sum of squared ranges of the signed contributions is $2/N$. Hoeffding's bound gives either error at most $\exp(-0.01N)$, below 1% at $N=461$. These are **accepted readings per sector**. The equilibrium probabilities are $128/405$ and $4/405$. Unconditional sample cost can be much higher. The [replay](compare.py) checks 720 scores and the scalar bound.

## 5. The absolute direction that no internal record selects

Conjugate every density matrix and every operation in a fixed basis, including the meter and controller. A trajectory with ordered Kraus product $A$ has probability $\mathrm{Tr}(A\rho A^\dagger)$, a real number. In the conjugated lab it has the same probability. Summing hidden branches preserves equality. For adaptive experiments the same history selects the corresponding conjugate operation at the next step, proving equality inductively. Yet the generator transforms as $H\mapsto-\overline H$ because the conjugation also sends $i$ to $-i$. [Internal.lean](Internal.lean) checks the product, real trace and generator algebra.

This symmetry is exact for a fully conjugated apparatus with the same recorded labels. A specified external standard or restriction on admissible generators may break it. All comparisons here identify relative motions. Equilibrium alone cannot decide which member of the pair generated it, and even the motion tests cannot supply an absolute sign while the entire conjugate model is allowed.
