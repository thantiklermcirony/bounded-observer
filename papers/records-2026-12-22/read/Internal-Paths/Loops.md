[All studies](../../ORDER.md) · [Original source](../../collection/Internal-Paths/Loops.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a reader tell two colours from three?

**Bounded Observer · 22 December 2026 · Conditional discrimination theorem**

[Combined theorem](../../collection/Internal-Paths/Select.lean#L33) · [Sign proof](../../collection/Internal-Paths/Holonomy.lean#L132) · [Physical comparison](../../collection/Internal-Paths/Holonomy.lean#L186) · [Computation](../../collection/Internal-Paths/loops.py) · [Values](../../collection/Internal-Paths/loops.txt) · [Candidate spectra](../Collective/Rival.md)

The programme found two different matter assignments that let an observer make the same successful prediction about a third signal from the first two. That made learning the third signal insufficient to select between them. Here is a stronger question an observer could ask about a **single loop**.

> Send one copy around twice. Send two copies around once each. Compare the two returns with a separate signal carrying the determinant of the weak block.

Eight real comparisons suffice under the access assumptions below. They give a signed number. Positive identifies the three-colour assignment, negative the two-colour rival. The only zero for either assignment has a scalar colour block whose phase is a fifth root of unity. This is a result about two specified representation families. It does not imply there are only two possible families in nature.

## 1. Fix the hypotheses before looking at the result

Use the same [two tables](../Collective/Rival.md) as the earlier clock and collider study. A loop gives unitary blocks $U,V$ of sizes $n,2$ with $\det U\det V=1$. Define $D=d=\det V$ as a one-dimensional channel, $B=\overline V$ and $C=\overline A\otimes\overline B$. A bar means the conjugate representation. A reversal of a loop uses the adjoint.

| Assignment | $A$ | $C$ | Determinant condition |
|---|---|---|---|
| Three colours | $\overline U$ | $U\otimes V$ | $\det A=d$ |
| Two colours | $U$ | $\overline U\otimes V$ | $\det A=\overline d$ |

Both support the same rule for $C$. In particular the normalized trace of $C$ is the conjugate of the product of those of $A$ and $B$. The new test assumes these representation conventions, access to the same loop on each required factor, a phase-preserving reference, reversal and two independently addressable copies of a channel. The observer reads normalized real pairs. It has no external choice of complex orientation and need not count the colours first. A detector that already reads the dimension directly could use that simpler measurement.

A single isolated quantum channel can hide exactly the relative phase used here. [Gauge](Gauge.md) gives a counterexample. A dynamic field that changes between the two windings also violates the model. In particular the current construction does not demonstrate that isolated colour transport controlled in this way is physically available in a confining gauge theory.

## 2. A tempting test and the case that broke it

At the centre each channel is a phase times identity. In the three-colour table the phases $(A,B,C,D)$ are $(z^2,z^{-3},z,z^6)$. In the rival table they are $(w,sw,sw^{-2},w^{-2})$ with $s=\pm1$ and $|z|=|w|=1$. Put $G(X,Y)=\mathrm{Re}[\tau(X)\overline{\tau(Y)}]$ for normalized traces. A simple difference gives

```math
G(A,C^2)-G(A^2,B^2)=
\begin{cases}
1-\mathrm{Re}\,z^{10} & n=3,\\
\mathrm{Re}\,w^5-1 & n=2.
\end{cases}
```

At zero the tables coincide, taking $w=z^2,s=z^5$ in one direction and $z=sw^3$ in the other. There are ten common central tables. [Lean sign](../../collection/Internal-Paths/Central.lean#L45) · [forward overlap](../../collection/Internal-Paths/Central.lean#L61) · [reverse overlap](../../collection/Internal-Paths/Central.lean#L81) · [matched thermal readings](../../collection/Internal-Paths/Central.lean#L108).

**Failure retained.** Let $U=\mathrm{diag}(-1,-1,1)$, $V=I$. This is a valid three-colour loop. $A^2,B^2,C^2$ are identities, while $\tau(A)=-1/3$. The central test gives $-4/3$, the wrong sign. Restricting the experiments to the centre would have hidden this problem.

## 3. A test that survives arbitrary loop matrices in both families

Let $a=\tau(A),\ b=\tau(A^2)$ with trace divided by the dimension of the corresponding register. Construct the two residuals and their difference of squares

$$
E_2=b-2a^2+\bar d,\qquad
E_3=b-3a^2+2d\bar a,\qquad
S=|E_2|^2-|E_3|^2.
$$

For two unit eigenvalues $x,y$, the elementary identity $2a^2-b=xy$ gives $E_2=0$. For three unit eigenvalues $x,y,z$ their pair products sum to $xyz(\bar x+\bar y+\bar z)$. Expanding the square of their sum gives $3a^2-b=2d\bar a$. Hence $E_3=0$. These identities explain the opposite signs. The precise zero set takes more work.

**Three-colour equality.** Suppose also $E_2=0$. For each phase $x_i$ define $r_i=2a-x_i-\overline{x_i d}$. The sum of their squared moduli is

```math
\sum_i |r_i|^2=6\{1-\mathrm{Re}[d(2a^2-b)]\}=0.
```

Indeed the mean squared modulus of $2a-x_i$ is one, by reflection about its mean. Every $x_i$ must then solve $X^2-2aX+\bar d=0$. If two distinct roots occur their mean is $a$. Three entries cannot have that same mean with unequal multiplicities of the two roots. Thus $x=y=z$. Substitution gives $x^2=\bar x^3$, equivalently $x^5=1$.

**Two-colour equality.** Suppose also $E_3=0$. Write $p=xy$ so $p\bar a=a$. The residual gives $a^2+p=2\bar p\bar a$. Multiply by $p^2$ and separately conjugate and multiply by $p^2$ to obtain $(a^2+p)p^2=2a$ and $a^2+p=2p^3 a$. Consequently $(a^2-p)^2=0$ and $(x-y)^2=0$. Substitution again gives $x^5=1$. Conversely either scalar fifth root satisfies both equations in its respective table. [Three-colour proof](../../collection/Internal-Paths/Holonomy.lean#L132) · [two-colour proof](../../collection/Internal-Paths/Holonomy.lean#L152).

This overlap has a physical meaning in the specified data. Take $A=xI$ and the same weak block $V$ in both models. The prescriptions for $d$ agree since $x^3=x^{-2}$. The normalized return of every winding of $A,B,C,D$ agrees. So do normalized products on independent factors. Absolute dimensions and other loops can still differ. A zero for one loop never establishes global equivalence.

## 4. Reading the sign from inside

The reader needs four programs, each padded to the same length. They use two data copies with idle spectators as necessary.

| Label | Program on one arm | Normalized return |
|---|---|---|
| $u$ | Wind one copy twice | $b$ |
| $v$ | Wind each of two copies once | $a^2$ |
| $r$ | Reverse the determinant route | $\bar d$ |
| $t$ | Follow the determinant and the reversed colour route | $d\bar a$ |

Compare these programs in pairs. For the [thermal apparatus](Equilibrium.md), let $R_{ij}$ be the raw signed terminal mean with program $i$ on the first arm and $j$ on the second. Each uses the same positive response $c$. Expanding the two squares gives

$$
\boxed{cS=-5R_{vv}+R_{rr}-4R_{tt}
 +2R_{uv}+2R_{ur}-4R_{vr}-4R_{ut}+12R_{vt}.}
$$

The raw sign survives an unknown common gain and complex conjugation. The use of two copies **inside each arm** means that the whole two-arm implementation can require four data factors. No copy of an unknown state is made. [Lean expansion](../../collection/Internal-Paths/Holonomy.lean#L172) and [physical score](../../collection/Internal-Paths/Holonomy.lean#L186) establish the formula from the four normalized returns and the reader's matrix conditions.

[The integrated result](../../collection/Internal-Paths/Select.lean#L33) begins with two exchange laws, generating branch access, two readers and the four stated trace assignments. It imports the [finite reconstruction and capacity proof](../../collection/Internal-Paths/Capacity.lean#L172). Global agreement in that test implies equality of normalized trace comparisons up to the permitted common orientation. In particular both signed scores must agree. Their opposite sign constraints force both blocks into their respective exceptional sets. Conversely the reconstruction conclusions still imply the finite test. The scalar conditions alone do not suffice for that converse. The proof distinguishes the colour sizes from the dimensions of the entire candidate representations.

## 5. Noise, changing loops and an empirical test to design

If each raw mean differs from its target by at most $\eta$, the signed error is at most $34\eta$. Claim a sign only outside that band. With $m$ independent samples per comparison and outcomes in $[-1,1]$, the probability any of the eight errors exceeds $\eta$ is at most $16e^{-m\eta^2/2}$ by the bounded-variable tail inequality. Near a shared loop there is no uniform finite sample guarantee. A positive gain can still be far too small to use.

For a mixture of loops in one model the same sign rule holds **after averaging the eight linear readings**, provided all programs sample the same distribution with common positive gain at each loop and the loop is shared within a shot. Zero then requires probability one on the overlap set. Multiplying independently averaged first moments would lose this property.

For a simpler, explicitly central example assume a fresh uniform central phase each trial, a fair random choice between the two programs of section 2, and sign reversal for the second program. Use $\beta=12$, two steps and six workspace modes per data dimension. Under three colours the probabilities of plus, minus and blank are approximately $0.179346,0.082743,0.737911$. Under the rival the first two interchange. By [the signed majority calculation](Power.md), 73 trials give equal-prior error 0.05045 and 74 give 0.04928. This 74-trial result applies only to those two uniformly sampled central alternatives. The general eight-comparison measurement has its own margins.

[The numerical replay](../../collection/Internal-Paths/loops.txt) checks integer phase tables, 6,302 ordered eigenvalue lists on two grids, and full thermal blocks sector by sector. For the failing example in section 2, the general score is $256/81=3.16049$ and the raw signed combination is $0.61063$. With $A=\mathrm{diag}(1,-1)$ in the rival, the score is $-1$. A shared scalar fifth root gives zero. The temperature and loops are chosen inputs. A quantum simulator with known unitary blocks could check the transfer calculation. Identifying these operations on actual matter is a separate and unsolved physical step. The [older collider calculation](../Collective/Rival.md) uses different data and assumptions.
