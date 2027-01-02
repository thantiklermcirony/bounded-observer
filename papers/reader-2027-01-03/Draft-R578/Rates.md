# A common propagation law from relative clock readings

**R578 · Daniel John Murray · 2 January 2027 · Research draft**

[Exact cost of the test](Few.md) · [Two complementary measurements](Dual.md) · [Numerical controls](rates.py) · [Results](rates.txt)

## Question

If the observer has several kinds of clock, can a comparison of their rates determine a single geometry for their waves? Here is a case in which one dimensionless statistic does it. It leaves the masses free. It also says precisely what information is lost when some of the clocks have zero rest frequency.

We assume finite complex wave amplitudes, a positive inner product, homogeneous independent momentum labels in a finite real vector space $V$ and a first-order Hermitian generator

```math
 H(p)=M+L(p),\qquad B(p)=L(p)-\ell(p) I,\qquad
 \ell(p)=\mathrm{tr}\, L(p)/n .
```

Here $n$ is the number of amplitudes, $M\ne0$ the rest generator and $L$ real linear. Frequencies are measured relative to the common drift $\ell(p)$. We assume that a frequency origin and that drift can be calibrated. Subtracting a drift is a choice of frame. We supply no length, speed, rotations of $V$, boost group, or dispersion law. A vector space of additive momenta, coexistence in one pencil and exact linearity are already strong physical restrictions.

Pick a direction $u$ and write $B=B(u)$. Look along the line $p=s\omega u$ where $\omega$ is the centred frequency. The $n$ rates on it are the real generalized eigenvalues

$$
 \det(\omega Y_s-M)=0,\qquad Y_s=I-sB>0.
$$

Equivalently they are the signed eigenvalues of $C_s=Y_s^{-1/2}M Y_s^{-1/2}$. We count multiplicities. The setting $s u$ labels a momentum-to-frequency ratio. Calling it an actual observer velocity would require a further argument. In a wave simulator the rates could be reconstructed by spectroscopy along lines in a calibrated dispersion diagram. One would need access to every relevant mode, including degeneracies. A list of unresolved transition differences alone is insufficient.

## 1. The result

For invertible $M$, form the square of the ratio of root mean square to geometric mean of absolute rates,

$$
 S(s)=\frac{n^{-1}\sum_j\omega_j^2}
                {(\prod_j|\omega_j|)^{2/n}} .
$$

Allow the overall time scale to change arbitrarily. Test only $S(s)=S(0)$. Its ratio to the rest value is

$$
 R(s)=\det(Y_s)^{2/n}\frac{\mathrm{tr}(Y_s^{-1}M Y_s^{-1}M)}
                                  {\mathrm{tr}(M^2)} .
$$

This follows from the determinant and trace of the reduced pencil. For singular $M$ one may instead test $R(s)=1$ **with an independent measurement of the volume factor**. This stronger access condition must be stated separately.

**Theorem.** If $R(s)=1$ throughout a neighbourhood of zero, then

$$
 B^2=q I,\qquad BM+MB=0,\qquad q=\mathrm{tr}(B^2)/n .
$$

These relations are also sufficient. For a bound $1\le k\le n$ on the number of distinct eigenvalues of $B$, exactly $2k-2$ nonzero settings are sufficient in the worst case for this scalar test with unrestricted $M$. The [sharp proof](Few.md) includes counterexamples for any placement of one fewer test. The following longer finite certificate has a [Lean formalization](Rates.lean) of its polynomial core. For $k=1$ centring already forces $B=0$.

### Proof by root multiplicities

Write $z=1/s$, $F(z)=\det(zI-B)$ and

```math
 P(z)=\mathrm{tr}\big(\mathrm{adj}(zI-B)M
           \mathrm{adj}(zI-B)M\big)/\mathrm{tr}\,M^2 .
```

The polynomials are real because they take real values on the real line. Their degrees are $n$ and at most $2n-2$. In particular $P$ has leading coefficient one. Taking the $`n`$th power of the test gives

$$
 P^n F^2=F^{2n}.
$$

The difference has degree at most $2n^2$. Hence $2n^2+1$ distinct nonzero settings with $Y_s>0$ suffice by interpolation. At each root of $F$, the multiplicities satisfy $n m_P+2m_F=2n m_F$. Thus $n$ divides $2m_F$, and each root accounts for at least half the degree. For nonzero traceless Hermitian $B$ there must be at least two distinct eigenvalues. They therefore have equal multiplicity and opposite sign. The spectral theorem gives $B^2=qI$. If $B=0$ both claims are immediate.

Now $\det(Y_s)^{2/n}=1-s^2q$ and $Y_s^{-1}=(I+sB)/(1-s^2q)$. The polynomial identity implies $R=1$ on the positive interval since $R$ is positive there. More generally, once the square is scalar,

```math
 \frac{R(s)+R(-s)}2-1
 =\frac{s^2\|BM+MB\|_F^2}{2(1-s^2q)\mathrm{tr}(M^2)} .
```

Indeed $`\|BM+MB\|_F^2=2\mathrm{tr}(BMBM)+2q\mathrm{tr}(M^2)`$ by cyclicity and Hermiticity. Hence the anticommutator vanishes. Conversely $BM=-MB$ gives $Y_s^{-1}M Y_s^{-1}=M/(1-s^2q)$, proving the test. The [second Lean file](Mass.lean) verifies the trace identity and implications once the quadratic and trace inputs have been established.

## 2. One metric for all clocks

Test basis directions and their pairwise sums. Polarization gives

```math
 q(u,v)=\mathrm{tr}(B(u)B(v))/n,\qquad
 \{B(u),B(v)\}=2 q(u,v)I,\qquad \{M,B(u)\}=0.
```

The form is real and positive semidefinite. Its kernel consists exactly of the pure drift directions. Quotient them out. Every unit launch $g$ now has $`\|B(u)g\|^2=q(u,u)`$. This supplies the gain assumption used in [R577](../Draft-R577/Sign.md) on all states of the pencil. It also gives

$$
 [H(p)-\ell(p) I]^2=M^2+q(p,p)I .
$$

The eigenspaces of $M^2$ are invariant. With at least one nonzero kinetic direction, the normalized kinetic matrix exchanges the positive and negative rest frequencies of each nonzero mass. On each such paired block the centred energies are $\pm\sqrt{m_j^2+q(p,p)}$ with equal counts. The zero-mass block has the same kinetic square and paired signs for non-null momenta, by subtracting the balanced massive blocks from the centred trace. For any one massive ray the frequency therefore rescales by $1/\sqrt{1-s^2 q(u,u)}$. The whole common rescaling law follows from the one scalar comparison.

For a smooth nonzero-energy branch, differentiation gives centred group velocity $q(p,\cdot)/\omega$. Only now can one identify the ray parameter with a velocity using the derived metric. The characteristic cone is $(E-\ell(p))^2=q(p,p)$. It concerns propagation of the specified first-order system. Transformations of measuring apparatus and the dynamics of interactions still need a physical account. A general discussion of how dispersion constrains spacetime geometry is given by [Rätzel, Rivera and Schuller](https://arxiv.org/abs/1010.1369). No claim of priority for the familiar Clifford or Dirac relations is intended.

## 3. A dimension test and a limitation

Suppose there are at least three independent kinetic controls. Choose three orthonormal directions using $q$ and call the matrices $A,B,C$. Put $\chi=-iABC$. This is a Hermitian involution. With inner products linear in the second argument the signed interference signal

```math
 T(g)=\mathrm{Im}\,\langle Cg,ABg\rangle=\langle g,\chi g\rangle
```

commutes in the sense $T(Xg)=T(g)$ for every unit kinetic pulse $X$ in their span. Every orthogonal fourth kinetic pulse instead satisfies $X\chi X=-\chi$. The [matrix certificate](Mass.lean) checks the product reversal. Thus if some launch has nonzero score and every normalized kinetic direction preserves its sign on that launch, the dimension of the represented kinetic space is exactly three. An orthonormal basis extending the triple suffices if it exhausts the space. An arbitrary spanning list can miss the reversal. A fourth pulse mixed into the first with a sufficiently small amplitude still gives a positive score by continuity.

In three dimensions the two signs of $\chi$ label the two handed sectors. On a fixed sign sector choose a basis in the $+1$ eigenspace of $A$ and its image by $B$ in the $-1$ eigenspace. Then $A,B$ are Pauli matrices on each pair, and $ABC=i\chi$ fixes $C$. On a positive-mass block $M/m$ anticommutes with all three, pairing the two hands. Choosing the opposite basis via $M/m$ gives the two opposite Pauli triples and an off-diagonal scalar mass, the free Dirac form up to basis choices. The very same normalized mass pulse **reverses** the sign. A test that allowed rest dynamics indiscriminately as kinetic preparations could incorrectly count a fourth spatial direction.

## 4. What fails

Let $B=\mathrm{diag}(-1,0,1)\otimes I_2$ and $M=|h\rangle\langle h|\otimes Z$, where $h=(1,1,1)/\sqrt3$ and $Z=\mathrm{diag}(1,-1)$. Every tilt has two nonzero rates of equal magnitude. Their restricted spread is perfectly constant. Yet $B^2$ has two distinct eigenvalues. Even the span of $M,BM,B^2M$ acting on all inputs reaches the six states. At $s=1/2$ the calibrated response is about 1.2331. This is a real obstruction to throwing away zero rates.

There are also infinitely many passing mass spectra. Take copies of a kinetic triple with masses chosen independently. The comparison cannot select the masses, particle content, dimension by itself, interactions or cosmology. Exact homogeneity and first-order dependence are candidate assumptions. A periodic microscopic walk can share the first-order sector and differ at higher order, as in the [sky test](Bursts.md). The [alternative measurement](Dual.md) changes the information cost and gives explicit finite-error estimates.
