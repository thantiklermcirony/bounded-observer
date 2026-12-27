# How far can the observer go and still come back?

**Daniel John Murray · The Bounded Observer · R243 · Main result on bounded records**

[Guide](README.md) · [The first comparison](Observer.md) · [Entropy proof](Cost.md) · [Lean](Record.lean) · [Numerical checks](journeys.py)

Imagine a dial with a finite number of positions. Move its pointer one step. Apply a pulse. Move back. The order matters because a pulse at a different position gives a different phase. How many such operations can a finite record reproduce?

**In this model the controlling quantity is the range of intermediate positions.** A check that spans one step can be repeated arbitrarily many times. A single journey that travels farther before returning can demand a bigger record. The same mathematics sets the least entropy deficit needed to see the effect.

## 1 · Specify the experiment

Use the finite representation of the [exchange law](Observer.md). The drives $U(t)=e^{-itG}$ form a continuous one-parameter group, the unitary $V$ is a step and $V^{-1}$ the step back. The two operations can be supplied by the linear probe model of [Pulse](Pulse.md) after scaling source strength by its measured response. This more demanding experiment also needs access to reversals and to repeated applications of the same operations in a common representation. One chronological pair alone does not provide them.

Let $\rho$ be a fixed preparation. Write $r=|{\rm Tr}(\rho V)|$ and choose the phase convention of $V$ so the expectation is real nonnegative. Take integers $a,b\ge0$, $w=a+b\ge1$. Test the following return for every integer $j$ between $-a$ and $b$ and all $t$ in an open interval,

```math
 \boxed{{\rm Tr}\left(\rho\,U(t)^* V^{-j} U(t) V^j\right)=e^{-ijt}.}
```

Only the indicated **prepared** return is required. The unweighted exchange trace cannot satisfy this scan. At $j=-1$ it is the loop of [Observer §2](Observer.md). At either adjacent step the visible rotation follows, by conjugation and if necessary complex conjugation.

For dimension $d$, define $m=d-w$. The following statements hold.

| Question | Exact answer under these premises |
|---|---|
| Can the return tests pass at all? | $m\ge1$ and $r\le\cos(\pi/(m+1))$ |
| Minimum dimension for $0\le r<1$ | $w+\lceil\pi/\arccos r\rceil-1$ |
| Minimum entropy deficit at feasible $d$ | $\log(d/m)+J_m^{\rm path}(r)$ nats |
| Do the tests suffice for longer words? | Every finite word whose intermediate net step stays in $[-a,b]$ has the Weyl ordering phase on the prepared subspace. |

The path function is defined in [Cost §3](Cost.md). The last statement concerns order changes for the specified operators. It does not specify the expectation of the remaining ordered product or entitle the observer to concatenate independent trials after arbitrary measurements or resets.

## 2 · From simple returns to all permitted words

Write $x$ for any vector in the support of $\rho$. Each unitary return has expectation of modulus one. The same squared-distance argument as in [Cost §4](Cost.md) gives

$$
 U(t)V^j x=e^{-ijt}V^j U(t)x.
$$

The equality extends to every $t$ since the matrix entries are finite exponential sums. In the finite model this is exact continuation. In a noisy experiment extrapolation from a short interval is unjustified. [Finite settings](Finite.md) gives an alternative using powers of a single drive with no generator bandwidth assumption.

Process operations in their order of application. A partial result has the form $e^{-ip}V^j U(t)x$, starting at $(j,t,p)=(0,0,0)$. A step of $k$ adds $k$ to $j$. A drive of $s$ adds $s$ to $t$ and $js$ to $p$. To see why the rule can be used again after arbitrary previous drives, write

$$
 U(s)V^j U(t)x=e^{ijt}U(s+t)V^j x=e^{-ijs}V^j U(s+t)x .
$$

Induction proves the statement for every finite word. Conversely the short return tests are among these words. This is an equivalence between the tests and the order identities on the given preparation. In particular a closed word with final $j=t=0$ returns the prepared vector with phase $e^{-i\sum j_{\rm before}\Delta t}$. Only the levels visited when a drive is applied enter that sum. [Lean](Record.lean) proves the induction for abstract operations with the displayed algebra as **all_trips**.

## 3 · Why every extra step costs a dimension

Diagonalize $G$. Let $F$ be its set of distinct eigenvalues and $P_\lambda$ the projections. If $x_\lambda=P_\lambda x\ne0$, the order identity implies

$$
 V^j x_\lambda \ \text{has generator value}\ \lambda+j
 \quad\text{for every }-a\le j\le b .
$$

Indeed expand each side in exponentials of $t$ and match the coefficients. Distinct real frequencies are linearly independent, for instance by differentiating through the finite Vandermonde system. Since $V$ is unitary this shifted vector cannot vanish. Thus every occupied grade $\lambda$ has the whole interval of integer neighbors inside $F$. The grades need not all be integers.

Let $S$ be the set of grades allowed by this condition. If $S$ is nonempty, the $a$ levels below its minimum and the $b$ above its maximum are all present and outside $S$. At least $w$ dimensions have zero population. [Lean](Record.lean) checks the extreme-level count as **excursion_count**. Degeneracy cannot help because each excluded grade costs at least one dimension.

Choose an $m$-dimensional projection commuting with $G$ that contains the occupied grades, filling unused directions arbitrarily from an eigenbasis. Compression of the upward first harmonic to that space has the block structure in [Cost §3](Cost.md). The expectation is still $r$ and the entropy of the state is unchanged. The path bound gives precisely the necessary visibility and entropy inequalities in §1.

## 4 · One construction reaches both bounds

Use the $d$-site clock $G|k\rangle=k|k\rangle$ and cyclic shift $V$. Prepare only sites $a$ through $d-1-b$. All shifts in the tests stay within the ordinary linear numbering for every initial occupied site. Consequently every allowed loop phase is exact. Use the $m$-site path Gibbs state on those sites, or its top sine eigenvector at maximum visibility. This attains the stated entropy cost, including the empty directions. When $m=1$ only $r=0$ is possible. A source of nonzero visibility cannot realize $r=1$ with these tests in finite dimension.

For any nonzero eigenpopulation at either edge of the occupied block, moving one step beyond that edge condition changes the corresponding term of the return by a factor $e^{\pm idt}$. At $t=\pi/d$ the loss in the phase-aligned real part is twice the edge population. It is zero on the calibration grid $t=2\pi k/d$. For the optimal endpoint sine state the loss at the first forbidden step is $4\sin^2(\pi/(m+1))/(m+1)$. In that family the size of the visible failure can fall as the inverse **cube** of the occupied width. A finite error bar matters.

At visibility 0.9 the occupied width must be at least six. Seven dimensions suffice for shifts from $-1$ to 0. Eight are needed for shifts from $-1$ to $+1$. Ten are needed from $-2$ to $+2$. Repeating the first test a million times without leaving its interval does not enlarge the exact matrix requirement. It can enlarge every practical requirement on timing, energy, drift and accumulated errors.

## 5 · Which conclusions survive noise?

Assume integer generator gaps bounded in magnitude by $K$. A uniform phase grid with $N>K+\max(a,b)$ resolves every requested loop harmonic. For each nonzero $j$ let the real part of its measured harmonic be at least $1-\epsilon_j$ after allowances for error, $0\le\epsilon_j\le1$. The harmonic operator before multiplication by $V^j$ is the block of $V^{-j}$ mapping from $\lambda+j$ to $\lambda$. Its range lies in the subspace of grades that have the neighbor $\lambda+j$. Thus the missing population for this particular neighbor is bounded by $2\epsilon_j-\epsilon_j^2$ by the state Cauchy–Schwarz argument in [Cost §4](Cost.md). All grade projections commute, so a union bound controls the total ineligible population,

$$
 e=\sum_{j\ne0}(2\epsilon_j-\epsilon_j^2).
$$

For $e<1$ there must be an eligible grade, hence $d>w$. For $e\le1/2$ discard $w$ ineligible eigenvectors, keeping an $m$-dimensional projection $P$. Write $r$ now for a nonnegative lower bound on the ordinary first harmonic score. Unlike a single lower cutoff, removed grades can now couple both ways. For actual missing mass $z\le e$, the omitted diagonal contributes at most $z$ and the two cross terms at most $2\sqrt{z(1-z)}$. Thus a conservative score for the compressed state is $`r_*=\max(0,r-e-2\sqrt e)`$, using a zero cost when the expression before clipping is negative.

It follows that $`r_*\le\cos(\pi/(m+1))`$ and

```math
 {\cal N}\ \ge\ \log d-H_2(e)-\log m+(1-e)J_m^{\rm path}(r_*)-e\max(0,\log(w/m)).
```

Indeed dephasing across the two subspaces gives entropy at most $`H_2(z)+(1-z)[\log m-J_m^{\rm path}(r_*)]+z\log w`$. The last penalty vanishes for $w\le m$.

### Long words from imperfect returns

For a fixed initial preparation use the Hilbert–Schmidt norm of the ordering error applied to $\sqrt\rho$. Its square is measured by the short tests,

```math
 D_j(t)^2=\left\|\big(U(t)V^j-e^{-ijt}V^j U(t)\big)\sqrt\rho\right\|_2^2
 =2[1-\mathrm{Re}(e^{ijt}\mathrm{Tr}(\rho U(t)^*V^{-j}U(t)V^j))].
```

For a drive $s$ at net step $j$ and cumulative previous strength $t$, the error in the induction step of §2 is at most $D_j(t)+D_j(s+t)$. Insert the intermediate vector $e^{ijt}U(s+t)V^j\sqrt\rho$ and use the triangle inequality and invariance under left unitary multiplication. Earlier errors keep their norm. Thus the sum of these two terms over all drives bounds the error of the final word. This needs only the particular cumulative strengths visited, with no frequency cutoff if each is measured. Consecutive drives may be combined first. The bound can become trivial when it reaches two. A claim about long noisy records therefore costs considerably more than a claim about the exact representation.

These are tests of a finite representation, specified controls and a common generator. They do not guarantee uniform accuracy for arbitrarily long approximate sequences. Spectral gaps, aliasing, readout noise, control resources and replacement of the state between words must be checked before drawing physical conclusions.

[Reproducible checks](journeys.txt) · [What remains open](README.md)
