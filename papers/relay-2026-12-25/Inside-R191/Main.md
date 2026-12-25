# When can an observer restart a clock?

**Daniel John Murray · The Bounded Observer · R191 · 26 December 2026**

[Guide](README.md) · [Formal result](LoadLaw.lean) · [Examples](origins.py) · [Clock and instrument](Clock.md) · [Reproduce](Checks.md)

A finite observer has a rule for counting returns. Wait a while and begin again. Can the very same counting rule apply, while waiting quietly changes the relative importance of different parts of the observer?

**An isolated coherent advance with admissible restarts arbitrarily close to zero cannot do this continuously.** A change in relative weights must cross a sharp gap set by the original count. The gap is a consequence of integer multiplicities. Continuity rules out crossing it at each small step. This gives a route from a static exchange law to a unitary clock, with a precise extra premise about which operations can serve as new origins. It still permits every finite Hamiltonian.

## 1. The input and what is new

Take a monoid of journeys with reversal $`a\mapsto a^*`$ and a complex return weight $W$. Products act on the rightmost input first. Use the [original exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/cc70d9a08efc732c5c6808c79241de1ceafe6259/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). In that law arbitrary coherent combinations of parallel journeys with permuted ends give nonnegative quadratic counts. It is a strong premise about complex amplitudes, reversal, composition and exchange. Bounded memory alone does not supply it.

The checked equivalence **one_law_iff_quantum** gives a finite representation $Q$ with

```math
 Q(xy)=Q(x)Q(y),\qquad Q(x^*)=Q(x)^\dagger,\qquad
 W(x)=\mathrm{tr}\,Q(x),\qquad n=W(1).
```

Restrict to $n>0$. The vector space metric thus obtained is a Hilbert metric on records. No physical space or spatial metric has been specified. A free starting point on a closed loop gives $W(xy)=W(yx)$. Inserting a journey and its reversal generally changes the loop.

For a candidate advance $a$ put $`r=aa^*`$, $R=Q(r)$ and

```math
 c=W(r)/n>0,\qquad W_a(x)=W(a^*xa)/c,\qquad
 D=\frac{nW(r^2)}{W(r)^2}-1 .
```

The common factor $c$ restores $W_a(1)=n$. Call an origin **admissible** if the same exchange law holds for $W_a$ on the *same* family of tests. We do not assume $W_a=W$. We do not grant this right to every operation, in particular to a selected measurement outcome. The premise has physical content even for one operation.

## 2. The finite theorem

**If the origin is admissible, either $D=0$ or, for $n\ge2$,**

$$
 D \ \ge\ \frac{1}{\lfloor n/2\rfloor\lceil n/2\rceil}.
$$

**At zero, $Q(a)Q(a)^\dagger=cI$ and $W_a(x)=W(x)$ for every subsequent test.** For $n=1$ the zero case is automatic. In finite equal dimensions the normalized matrix is unitary on both sides. The zero case also implies admissibility. The bound has no unknown spectral separation parameter.

### Proof by counting the same level twice

The positive matrix $R$ has levels $\lambda$ of multiplicity $m_\lambda$. For every nonnegative integer $j$,

$$
 W_a(r^j)=\frac{W(r^{j+1})}{c}
     =\sum_\lambda q_\lambda\lambda^j,\qquad
 q_\lambda=m_\lambda\lambda/c .
$$

Use the original theorem again, now for $W_a$. The left side is the trace of the $`j`$th power of a positive matrix on $n$ dimensions. Its eigenvalues could initially be different. To isolate any one level $z$, take the product polynomial with a factor $X-y$ for each distinct level $y\ne z$ of either matrix. Its value at $z$ is nonzero. Applying the polynomial to the moment equality identifies the two multiplicities there. **Each $q_\lambda$ is an integer**, including zero for any erased level. This is an algebraic comparison of measured weights. No ability to manufacture the spectral projectors as journeys was assumed.

List the old levels with repetition as $\lambda_i$, let $d_i=\lambda_i/c-1$ and use

$$
 \sum_i d_i=0,\qquad \sum_i d_i^2=nD.
$$

For the indicator $f$ of one level of size $m$,

$$
 (q-m)^2=\left[\sum_i(f_i-m/n)d_i\right]^2
 \le m(n-m)D .
$$

Any nonzero integer difference costs at least one on the left. The maximum of $m(n-m)$ is the product in the bound. If every difference vanishes then all $\lambda_i=c$, proving the claim by cyclicity. Conversely $D=0$ makes the squared norm of $R-cI$ vanish even without a new law. In particular

```math
 0<D<1/\lfloor n^2/4\rfloor
```

**refutes admissibility** for $n\ge2$. An interval that includes zero does not establish equality by measurement alone.

The Lean theorem **originThreshold** proves the exact small-defect implication from both instances of the original law. It uses $m(n-m)D<1$ for every integer cut, avoiding rounding. **noIntermediate** gives the slightly simpler $n^2 D<4$ exclusion. No free integrality or completeness of the test algebra is supplied to these theorems.

### Sharpness and two ways to be fooled

Use a diagonal monoid that sees two blocks as scalars. Let their sizes be $m=\lfloor n/2\rfloor$ and $l=n-m$. Give the two blocks squared gains $1+1/m$ and $1-1/l$. Then $c=1$, the new multiplicities are $m+1,l-1$ and both laws hold by taking that many copies of each scalar character. The defect is exactly $1/(ml)$. This is invertible for $n\ge3$. For $n=2$ it discards one block entirely. Repeating that projection will pass the origin law forever.

For $n=3$ use $Q(a)=\mathrm{diag}(2,1,1)$ in the two-block algebra. The original multiplicities $(1,2)$ become $(2,1)$ after one step. After two steps they become $(8/3,1/3)$. The first new origin is admissible, the second fails. Enlarging the test algebra can expose a failure earlier. The counts just derived are necessary for any test family and sufficient on this two-block scalar algebra.

An arbitrarily small gain imbalance such as $\mathrm{diag}(1+\epsilon,1)$ also obeys the **original** law by taking the ordinary trace. Typically its rebased weights fail the new law. This is where the new premise enters.

## 3. A stronger restriction with no smallness assumption

Write $A=Q(a)$ and $X=Q(x)$. Both laws give cyclic weights. Applying cyclicity of $W_a$ to $x,y$ gives

$$
 \mathrm{tr}((RX-XR)Q(y))=0
$$

for every journey $y$. The adjoint of the commutator is a difference of two represented journeys. Subtract the two corresponding equations to obtain the squared Hilbert–Schmidt norm of the commutator, hence $RX=XR$. This is **centralOrigin** in Lean.

If the accessible algebra has only scalar central elements, one admissible advance already has $R=cI$, without a gap estimate. More generally, if $R$ has distinct eigenvalues, every available operation preserves its eigenspaces. An admitted change in relative gain can only distinguish sectors that the operations cannot mix. As a finite check, $n^2$ journeys with nonsingular Gram matrix $`[W(x_i^*x_j)]`$ span all matrices and hence certify the scalar-center case. This is sufficient and can be expensive.

### Two restarts for a finite jump

Even disconnected sectors can be handled if an advance is repeatable. For $n\ge2$ require admissibility at step 1 and at step $k$ with $2^k>(n-1)^2$. On each positive eigenspace of $R$, commutation with $A$ makes $A$ a scalar times a unitary. The zero eigenspace is killed since it reduces $A$ and $AA^\dagger=0$ there. Thus $A^k(A^k)^\dagger=R^k$.

Suppose two positive levels have ratio $\lambda_h/\lambda_l>1$. The first restart gives this ratio as $q_{h,1}m_l/(q_{l,1}m_h)=p/d$ in lowest terms, $p\ge2$. At step $k$ we must have

$$
 (p/d)^k=q_{h,k}m_l/(q_{l,k}m_h).
$$

The reduced numerator is at least $2^k$. The numerator at right is at most $(n-1)^2$ since both levels remain positive. Contradiction. Therefore there is only one positive level. With no erasure this proves a common gain. Without that assurance the result is a multiple of a unitary on a reducing support, zero on its complement. Given the first admissibility assumption all further powers then have exactly the same rebased weights. A useful check for erasure in this last case is $D=n/\mathrm{rank}(R)-1$.

## 4. How to witness a failed origin with finite data

If $q$ at a level is fractional, let $P$ be the polynomial in $r$ equal to one there and zero at the other measured levels. In the original representation it is an orthogonal projection. For the rebased functional, $W_a(P^j)=q$ for every positive integer $j$, by linear extension to formal word sums. This convention is valid here since $W_a$ is explicitly a weighted trace of the original matrices.

Antisymmetrize $b$ copies of $P$ in the exchange test. Up to positive normalization the squared count is

```math
 \sum_{\pi\in S_b}\mathrm{sgn}(\pi)q^{\#\mathrm{cycles}(\pi)}
    =\prod_{j=0}^{b-1}(q-j).
```

Adding a traveller either starts a cycle or inserts them at one of the previous positions, flipping the sign in the second case. This proves the product by induction. At $b=\lfloor q\rfloor+2\le n+1$ it is negative. Formal sums stand for expansion over ordinary journeys with the coefficients in the original law. This gives a finite witness against the rebased law when exact levels and word weights are available. Close levels can make the polynomial badly conditioned. A feasible noisy test needs a certified negative interval, and a nonnegative result in one test is inconclusive.

## 5. Interpretation

The same-law premise is a test of whether an advance can itself serve as an origin for an entire finite record. Its failure can mean selection, hidden records, imperfect reversal, a different clock model or a failure of the law. It cannot by itself decide between those explanations. [Clock.md](Clock.md) derives continuous motion, the spectral reading, a bound for near-unitarity and an explicit failure for unrecorded alternatives.
