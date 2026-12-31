# When a finer tick requires a counter

**Daniel John Murray · Bounded Observer R523 · 31 December 2026 · Local research draft**  
[Main guide](README.md) · [External programme states](Seed.md) · [Shared records](Shared.md) · [Formal boundary](Kernels.md)

## Why the controller belongs in the problem

R522 added a button to a calibrated quantum device and asked what its availability implies. Can an observer assemble that button from existing controls? We give a resource bound, an exact construction and a measurable consequence of the bound.

### Assumptions

* Work in a fixed complex quantum sector with known coarse step $A=P_++\omega P_-$, $\omega=e^{2\pi i/3}$, each eigenspace of dimension $m$. This is the order-three control used in R522, including the partner. The other tetrahedral buttons are unnecessary for this theorem.
* The observer's matrices have entries in a common subfield $K\subset\mathbb C$ containing $\omega$ and closed under complex conjugation. Include the entries of the coarse projectors, the preparation and readout resources used, and the available controls. An operation may be specified up to a common phase. In fact a nonzero scalar times the matrix over $K$ suffices. A finite list of complex numbers generates such a field after adjoining their conjugates and $\omega$. Arbitrary elapsed times or fresh exact real parameters are additional resources.
* A single repeatable unitary $G$ must satisfy $G^n=A$ projectively, on **every** input, with $n=3^j$. Its powers supply the nested prefix. The test concerns an implemented channel on the entire stated sector. A clock tested only along one history can behave differently elsewhere.

Write $r$ for the largest integer in $1,\ldots,j+1$ with $\zeta_{3^r}=e^{2\pi i/3^r}\in K$. Put

$$
b=3^r,\qquad q=3^{j+1-r},\qquad bq=3n .
$$

The number $q$ counts the conjugate fine phases still compatible with the coefficient field. In particular $q=1$ if the required primitive phase is already present. A field describes what arithmetic permits. An actual finite list of gates can realize a smaller set.

## Theorem

1. Every such exact clock over $K$ requires $q\mid m$. Conversely for every such multiple there is a unitary matrix over $K$ satisfying the equation, in the canonical block model where both blocks have standard coordinates.
2. If $q>1$, **one and the same coarse eigenspace** has a spectrum consisting of complete regular $q$-gons, with multiplicities. On this block $B$, $\mathrm{tr}(B^p)=0$ for every positive $p$ not divisible by $q$. In particular there exist $q$ mutually orthogonal consecutive states within that block.
3. The calibrated mean pure-state return of every such $G$ with $q>1$ obeys the sharp bound

```math
s(G)=\frac{2m+|\mathrm{tr}\,G|^2}{2m(2m+1)}
\ \le\ \frac{m+2}{2(2m+1)}
\ <\ 1-\frac{2(2m-1)}{2m(2m+1)} .
```

The rightmost expression is the continuity cutoff of R522. The same upper bound applies to every power $p$ not divisible by $q$. Thus additional partner memory can implement an exact subdivision, but cannot make it look like a small step on the whole device while even one required phase is missing.

For $m=2$, $q>1$ precludes any exact subdivision at that depth. For $m=3$, $b=3$, $n=3$, an exact step is possible and the best return is $5/14$. For $n=9$ in that same field the minimum partner dimension becomes nine.

## Proof

Choose a representative over $K$, allowing $G^n=\lambda A$ with $\lambda\ne0$. In this proof the representative can differ from a unitary by a scalar. Since $G$ commutes with its power, it preserves both coarse eigenspaces. Bases over $K$ exist there by ordinary elimination. Orthogonality of these bases is unnecessary for determinants or trace. Write the blocks as $U,V$ so that

$$
U^n=\lambda I,\qquad V^n=\lambda\omega I .
$$

The first block shows $\lambda\in K$. Assume $q>1$ and set $s=r-1$, so $n=q3^s$. The two scalars cannot both have a $3^{s+1}$-st root in $K$. Their ratio would give a root of $\omega$ of that order of extraction, necessarily a primitive $3^{r+1}$-st root of unity. This would contradict maximality of $r$. Fix a bad scalar $a$ and its block $B$.

**Polynomial step.** If $a$ has no $3^{s+1}$-st root in $K$, every divisor of $X^{q3^s}-a$ in $K[X]$ is a polynomial in $X^q$. If $a$ is not a cube the binomial is irreducible. Indeed $X^3-a$ has no linear factor. The norm of a root in its cubic extension is $a$, so that root cannot be a cube in the extension. Repeat to obtain the full degree. Otherwise $s>0$ and $a=z^3$. Factor into the three binomials with exponent $q3^{s-1}$ and constants $z,\omega z,\omega^2 z$. None of these constants has a $3^s$-th root. Induct and use unique factorization to split any divisor among the factors. The same divisor property holds for any positive power of the starting polynomial.

**Matrix step.** In the polynomial matrix algebra $XI$ commutes with $B$, so $XI-B$ divides $(X^n-a)I$ by the geometric sum identity. Take determinants. The characteristic polynomial of $B$ divides $(X^n-a)^m$. It is therefore $f(X^q)$, proving $q\mid m$. Its roots split into complete regular polygons because zero is absent. Undoing a scalar normalization preserves these polygons. The geometric sum gives the vanishing power traces. Taking an equal superposition of one orthonormal eigenvector at each vertex of any one polygon gives $q$ orthogonal successive states and a projective return after $q$ steps. The states exist even if the observer cannot prepare the requisite eigenbasis. A maximally entangled reference for that block also gives the zero overlaps, since the overlap at lag $p$ equals $\mathrm{tr}(B^p)/m$ for the unitary representative.

**Return.** The remaining block contributes magnitude at most $m$. Substituting in the return formula proves the bound. This formula uses the second pure-state moment $(I+\mathrm{Swap})/[d(d+1)]$ in dimension $d=2m$. The [four-slot test](Readout.md) uses a related statistic without averaging over continuously chosen inputs.

**Attainment.** Take $U=I$. On each $q$-dimensional summand in $V$, cyclically shift the basis by one, multiplying by $\xi=\zeta_b$ at the wrap. Its $q$-th power is $\xi I$ and $\xi^{n/q}=\omega$. This construction works for $q=1$ too. For $q>1$ it attains the stated upper bound at every lag not divisible by $q$. In a general physical basis the wiring and the relevant block coordinates must also be available. Attainment here is an existence statement over the field.

**Failed shortcut retained.** The ratio of determinants $D$ satisfies $D^n=\omega^m$. At $m=3,n=9$ this admits $D=1$ even over $\mathbb Q(\omega)$. Yet $9\nmid3$. The determinant alone loses the distinction that the characteristic polynomial preserves. [Exact checks](orbit.py) · [Transcript](orbit.txt)

## How far can a fixed observer go?

A fixed finitely generated field over $\mathbb Q$ contains only bounded orders of these phases. To see this, choose a finite transcendence basis $T$. The degree $d=[K:\mathbb Q(T)]$ is finite. For any cyclotomic subfield $E\subset K$, a rational basis of $E$ stays independent over $\mathbb Q(T)$ by clearing denominators and comparing polynomial coefficients. The variables stay algebraically independent under the algebraic extension. Hence $[E:\mathbb Q]\le d$. A primitive $3^r$-th root has degree $2\cdot3^{r-1}$ by Eisenstein after shifting its cyclotomic polynomial by one. This argument even allows a finite list of transcendental entries.

Consequently no fixed finite alphabet on a fixed finite sector can supply exact ternary subdivisions at all depths. Arbitrarily large ordinary workspace initialized and processed over the same field cannot supply an exact unitary on that fixed sector either. A successful finite measurement branch has Kraus matrices over $K$ before normalization, when preparations, controls and measurements admit that representation. An exact unitary output on every input forces each nonzero Kraus matrix to be proportional to the same unitary by rank one of its Choi matrix. Equivalently, the matrix must take every vector into the prescribed output line, and applying it to sums fixes one common multiplier. One such matrix suffices. This covers adaptive finite histories and almost surely terminating discrete procedures with a positive-probability finite success history. Infinite limiting procedures, fresh programmes outside the field and underlying autonomous flows are different physical models.

The proof constrains **one way of building a clock**. It neither excludes a continuous law of nature nor infers one from a successful experiment. [Optimal.md](Optimal.md) gives explicit counterexamples to extending the arithmetic obstruction to nonzero errors. [Seed.md](Seed.md) accounts for a different resource, an independently supplied state.
