# When do real combinations suffice?

**Daniel John Murray · Bounded Observer R550 · 1 January 2027 · Written mathematics for review**

[Exact checks](span.py) · [Transcript](span.txt)

R549 asks whether an observer's records admit a shared perfect reference. A stricter question is whether the observer can **build** that reference by combining existing operations with real coefficients. Consider a single stable two-level source whose only generator acts as $\mathrm{diag}(i,-i)$. It admits the extension in R549. Every real polynomial in the generator still has conjugate diagonal entries. None acts as $iI$.

There is a precise test for this obstruction. It uses joined words and pairs of separate loops. It also distinguishes two ways to give a laboratory more control.

## 1. The part shared with the conjugate

Fix a unital star representation $T$ of a monoid with involution on $\mathbb C^d$. Use $\tau=\mathrm{Tr}/d$, $`\|X\|_2^2=\tau(X^*X)`$ and

```math
 A=\mathrm{span}_{\mathbb R}\{T(g)\}.
```

This is already a unital real star algebra because the labels include all products and adjoints. Its coefficients may be arbitrary real numbers. The target is a common scalar $iI$ relative to an idle arm. Simultaneous conjugation changes the convention to $-iI$ and leaves the question unchanged.

Group the irreducibles of $T$ into orbits under entrywise conjugation up to unitary equivalence. For each distinct pair $P_j,\bar P_j$ of dimension $h_j$ let the multiplicities be $a_j,b_j$, allowing zero on one side. Write

$$
 w_j=\frac{h_j(a_j+b_j)}d,\qquad
 z_j=\frac{a_j-b_j}{a_j+b_j},\qquad
 s=d-\sum_j h_j(a_j+b_j).
$$

Here $s$ counts dimensions in all self-conjugate summands, including quaternionic type.

**Theorem.** The exact mean squared error is

```math
 D=\min_{X\in A}\|X-iI\|_2^2
   =1-\sum_j w_j z_j^2
   =\frac{s}{d}+\sum_j\frac{4h_j a_j b_j}{d(a_j+b_j)}.
```

The same value holds with the additional constraint $`\|X\|_{\rm op}\le1`$. In particular $iI\in A$ exactly when **$T$ and $\bar T$ have no common irreducible**. Any positive $D$ is at least $1/d$, attained by one trivial dimension and $d-1$ copies of the character $g\mapsto i$ on $C_4$.

**Proof.** In the complex span of $T(g)\oplus\bar T(g)$ take the involution that conjugates entries and interchanges the two halves. Its fixed elements are precisely $X\oplus\bar X$ with $X\in A$, by averaging coefficients with their conjugates. Orthogonal projection of $iI\oplus(-iI)$ into this span is fixed, since the involution preserves distances and the target. Normalization by $2d$ in the double gives exactly the original squared error on fixed elements.

The complex span is a finite-dimensional unital complex star algebra. Its decomposition into full matrix blocks allows an independent matrix on each inequivalent irreducible, repeated identically on its copies. In the $P_j$ block that matrix $Y$ minimizes

```math
 a_j\|Y-iI\|_{\rm F}^2+b_j\|Y+iI\|_{\rm F}^2,
```

where the Frobenius norm is unnormalized. Completing the square gives $Y=i z_j I$. The conjugate block gives $-i z_j I$. On a self-conjugate block both multiplicities are equal and the minimizer is zero. These matrices give a central skew-adjoint contraction. Summing proves the formula. A pair with both multiplicities positive contributes at least $2h_j/d$.

The closest **unitary** in $A$ has squared error

$$
 D_U=2(1-B),\qquad B=\sum_j w_j|z_j|.
$$

Indeed for a unitary the error is $`2-2\mathrm{Im}\,\tau(U)`$. Conjugate blocks have conjugate traces and self-conjugate blocks have real traces. The largest possible imaginary part is $B$, attained by choosing opposite scalar quarter-turns on each pair in the direction of the larger multiplicity and identity on self-conjugate blocks. These assignments in the double are fixed by conjugate interchange.

## 2. A test in the original scores

In one stable source the normalized score of a bag is $`r(F)=\mathrm{Re}\,\prod_{g\in F}\tau(T(g))`$. On a finite list spanning $A$ form the real matrices

```math
 G_{gh}=r(\{g^*h\}),\qquad
 H_{gh}=r(\{g\})r(\{h\})-r(\{g,h\}).
```

The first uses one joined word. The second uses two different types of run. $G$ is the real Gram matrix for $`\langle X,Y\rangle=\mathrm{Re}\,\tau(X^*Y)`$, while $H=vv^\top$ for $`v_g=\mathrm{Im}\,\tau(T(g))=\langle iI,T(g)\rangle`$. Consequently

$$
 D=1-\mathrm{Tr}(G^+H),
$$

where $G^+$ is the Moore–Penrose inverse. Indeed $G^+v$ gives projection coefficients by the normal equations, and $v$ annihilates every real relation. If $H\ne0$, divide a column with positive diagonal entry by the square root of that entry to recover $v$ up to one sign. When $D=0$ these are synthesis instructions using only real numbers. An incomplete list gives an upper bound on $D$. With a finite generating set including adjoints, words through length $2d^2-1$ suffice. Their spans start with the identity, grow strictly until multiplication by each generator preserves the span, and have real dimension at most $2d^2$.

**If stability is still in question.** Suppose the R548 finite mixture conclusion holds with common real single traces. Then $G$ is common to all components and $H=E[v_t v_t^\top]$. Any list spanning one component spans them all, by equality of the real Gram matrices including any new label. The exact common construction test is

$$
 \lambda=\max_{c^\top Gc=1} c^\top Hc=1.
$$

To see this, work modulo $\ker G$. Each $X_t=\sum_g c_g T_t(g)$ has norm one in the normalized Hilbert–Schmidt metric. Its squared real inner product with $iI$ is at most one. Equality in the weighted mean forces $X_t=\pm iI$ on every positive-weight component. Conversely such a construction attains one. Orienting the components by those signs fixes every imaginary single trace since $`\mathrm{Re}\,\tau(X_t T_t(h))`$ is common. This gives one stable real table, as in R549. Conversely a single table has $\lambda=1-D$ by the rank-one formula, including $H=0$. Thus exact internal synthesis requires both a single table and the disjointness in section 1.

Using $\mathrm{Tr}(G^+H)=1$ alone in a mixture can mislead. On $C_4^2$ take two one-dimensional characters in direct sum, the first sending the first generator to $i$ and the second sending the second generator to either $i$ or $-i$, each trivial on the other generator. Give the two choices equal weight. Each component is disjoint from its conjugate. The two optimal coefficient directions are orthogonal in $G$, so $\lambda=1/2$ while the trace is one. For any common unitary combination $Q_t$ the R549 pair defect satisfies $1+E\mathrm{Re}(\tau(Q_t)^2)\ge 1-\lambda$.

## 3. A sharp threshold for a unitary already in the algebra

Suppose again that the source is stable, $d\ge2$, and $Q\in A$ is unitary. Put $\epsilon=1+\mathrm{Re}(\tau(Q)^2)$ as in R549. If $D>0$, then

$$
 \epsilon\ \ge\ \frac{4d-1}{2d^2}.
$$

Thus an internal unitary strictly below this threshold guarantees that an exact reference can be synthesized. Equality is possible with an obstruction.

**Proof.** If $s\ge2$ or a distinct conjugate pair occurs on both sides, $B\le 1-2/d$. Then $\epsilon\ge1-B^2\ge 4(d-1)/d^2$, a stronger bound. The remaining obstruction is one self-conjugate dimension. Its contribution is a real sign. Negate $Q$ if needed so the sign is positive. Write the remaining trace as $x+iy$, with $x^2+y^2\le(d-1)^2$. Then

$$
 d^2\epsilon\ge d^2+(1+x)^2+x^2-(d-1)^2
 =2d-\tfrac12+2(x+\tfrac12)^2.
$$

For equality use $T(g)=\mathrm{diag}(1,i,\ldots,i)$ on $C_4$. Take $Q=\mathrm{diag}(1,e^{i\theta},\ldots,e^{i\theta})$ with $\cos\theta=-1/[2(d-1)]$. Both sector projections $(I\pm T(g)^2)/2$ lie in $A$, and $T(g)$ supplies the imaginary unit on the second sector. Here $D=1/d$. This bound concerns the internal algebra of a single source. The R549 extension problem allows new operations and arbitrary mixtures.

## 4. What coherent control buys

Here is a circuit model in which the algebraic criterion is operational. There is one unknown data register. Coherent selectors apply any available unitary word to that register with a specified phase relative to idle. Controls have real preparations, real orthogonal gates and real measurements. There are no other gates or state preparations on the data register. For the sufficiency direction assume these unitary words span $A$ over the reals, with coherent inverses available. This is extra equipment beyond a record of scores.

**Postselection cannot remove the obstruction in this model.** Every refined outcome has a matrix on the control registers whose blocks on the data lie in $A$, by closure under real sums and products. A nonzero successful branch implementing the exact controlled gate $V=\mathrm{diag}(I,iI)$ on arbitrary superpositions must be $\alpha V$. Indeed after removing $V$ every ray must be preserved, and linearity on sums makes the proportionality constant common. If success pools outcomes, each refined output on a pure input must be collinear with the desired output because their positive sum has rank one. Thus $\alpha I,i\alpha I\in A$, and their adjoint product gives $i|\alpha|^2 I\in A$. Renormalizing on success cannot create the missing scalar.

**A construction when $D=0$.** Write $iI=\sum_j c_j U_j$ with real $c_j$ and available unitaries $U_j$. Put $L=\sum_j|c_j|\ge1$. Prepare control amplitudes $\sqrt{|c_j|/L}$, select $U_j$ with the real signs of $c_j$, undo preparation and retain the all-zero control outcome. The successful block is $iI/L$. Match the idle arm with a real attenuation $1/L$ into the same outcome. This coherently implements $V/L$ with probability $1/L^2$ on every input. Reversing the convention for $v$ reverses the quarter-turn.

Even the success flag can be removed under these ideal controls. Choose $k\ge0$ with $\theta=\pi/(4k+2)$ and $\sin\theta\le 1/L$. Attenuate both arms with one more real rotation so the full unitary circuit $W$ has zero-ancilla block $`\sin\theta\,V`$. Let $\Pi$ project onto zero ancillas and $R=I-2\Pi$. Then

```math
 (-W R W^* R)^k W
```

returns the ancillas to zero and implements $V$. For each unit input $\psi$ in $\Pi$, write $`W\psi=\sin\theta\,u+\cos\theta\,f`$ with $u=V\psi$ in the good subspace and $f$ in its orthogonal complement. The case $\cos\theta=0$ is immediate. Otherwise $`W\Pi W^*`$ on this plane projects onto $W\psi$, because the good and bad parts of $W$ on orthogonal inputs are separately orthogonal by the block identity. The two reflections first negate the good component and then reflect about $W\psi$. They increase the angle from $f$ by $2\theta$ per step. The final angle is $\pi/2$.

For instance the $C_6$ generator $U=\mathrm{diag}(e^{i\pi/3},e^{2i\pi/3})$ has no power equal to $iI$. Yet $`(U-U^*)/\sqrt3=iI`$. The real combination succeeds with probability $3/4$, or deterministically after attenuation to $1/4$ and one reflection step.

Access to an uncontrolled channel alone never specifies the phase of its controlled implementation. Assigning a different relative phase to one selector changes the available matrices. A control initialized in a complex phase state can likewise supply a missing reference. A gate acting as a scalar on a selected subspace only solves the problem on that subspace.

## 5. Can the selectors themselves avoid a borrowed phase?

There is a version that tolerates unknown scalar phases of elementary unitary gates. Label the gates by generators of a free group $F$ and assume inverse gates are available up to scalar phase too. Call a word balanced here if its signed exponent sum in **each** generator is zero. These words form the subgroup $N=\ker(F\to\mathbb Z^m)$ for $m$ generators. Their values are invariant under rephasing the generators. Apply sections 1 and 2 to the restriction $`T|_N`$.

**A way to select any balanced word.** Write the desired word as a list of calls $w$. Reorder this list into $w_0$ made of adjacent inverse pairs, which acts as identity for the chosen representatives. Use an extra register for each call in $w$, matched to its occurrence in $w_0$. First run the list $w$, routing each call to the data for control one and its spare for control zero. Then run $w_0$, routing to the data for control zero and its matched spare for control one. Each routing uses real controlled swaps before and after a fixed gate port. Each spare receives the same gate exactly once in either arm. The spares carry no record of the arm and can be restored by unconditional inverse calls. Scalar phase errors common to the routes of each physical call multiply the entire circuit by one global phase. This requires stable gate actions up to phase and no record of which route a port served.

Thus real combinations of balanced words can be selected coherently, by testing each desired control value in turn and executing its routed circuit unconditionally. This supplies the selectors of section 4, including for amplitude amplification. A simple special case compares $AB$ with $BA$ and undoes $BA$ in both arms, giving $`(BA)^*AB`$.

There is a matching necessity statement for circuits in which every refined control block is a real sum of words on the data and **all** contributing words have the same exponent vector within that outcome. Strip off any one such word on the left. The remaining blocks lie in $`\mathrm{span}_{\mathbb R} T(N)`$. A successful controlled quarter-turn then has diagonal blocks $`\alpha W^*`$ and $`i\alpha W^*`$ after stripping off $W$. Their adjoint product gives $i|\alpha|^2 I$ in that span. The common exponent condition is a restriction on paths. It need not hold after contracting additional quantum registers.

**Three levels are enough and are minimal in this restricted model.** In dimension two every balanced word has determinant one, hence has real trace because its two eigenvalues are conjugates. Section 2 gives $D=1$, and dimension one is immediate. In dimension three let $X|j\rangle=|j+1\bmod 3\rangle$ and $Z|j\rangle=\omega^j|j\rangle$ with $\omega=e^{2\pi i/3}$. Since $ZX=\omega XZ$, every balanced word is a power of $\omega$ times identity, and $`Q=(XZ)^*ZX=\omega I`$. No balanced word alone equals $iI$, while $`(Q-Q^*)/\sqrt3=iI`$. The real combination has the same $3/4$ success probability as in section 4. The phase comes from the relative order of the existing operations.

## 6. What if a second target can be closed into a loop?

Another resource changes the answer even with entirely real auxiliary preparations. Suppose one can coherently obtain the scalar $\tau(T(g))$ on a bypassed data register. For unitary words this follows from control of a second target with a spectator of equal dimension. Prepare $d^{-1/2}\sum_j |j,j\rangle$, apply $T(g)$ to its first half, and project back onto the prepared vector. The amplitude is exactly the normalized trace. This is a coherent contraction. Merely knowing a numerical score does not implement it.

With **only** these additional scalar blocks the generated algebra contains $iI$ exactly when some single trace has nonzero imaginary part. For such a unitary word, coherently subtract the adjoint branch with weights $1/2,-1/2$ to obtain $`i\,\mathrm{Im}\,\tau(T(g))I`$. Match the idle amplitude to its absolute value. If all single traces are real, this scalar resource adds only real numbers and section 2 gives $D=1$. The claim does not cover arbitrary gates in a chosen basis on the extra target.

For $T(g)=\mathrm{diag}(i,i,i,-i)$ the original algebra has $D=3/4$. The coherent loop has amplitude $i/2$ and so gives a controlled reference with probability $1/4$. This uses a second copy of the same stable action. Stability, coherent selection, and the ability to contract an auxiliary loop are distinct assumptions that an experiment would have to justify separately.

Run **python -B span.py** with Python 3.11 and assertions enabled. The finite calculations use exact rational arithmetic, including a check with noncommuting generators. The proofs above are written arguments. No experimental or formal certification is claimed.
