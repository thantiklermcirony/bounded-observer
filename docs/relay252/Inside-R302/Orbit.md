[Reading edition](../README.md) · [R302 overview](../R302.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R302/Orbit.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R302/index.html)

# Do orbital preparations see the variation in silence?

Daniel John Murray · Bounded Observer · R302 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R302/orbit.py) · [Results](../../../papers/relay-2026-12-28/Inside-R302/orbit.txt)

**Yes, if the orbital rotations can use complex phases.** At the R301 optimum a Haar draw of five occupied orbitals in ten forces at least **0.01141501379 percentage points** of standard deviation in the probability of silence. A certified example comes within $2\cdot10^{-25}$ of the variance bound in projection units. Restricting preparations to one occupation basis can hide the entire variation. Even *all* real orbital rotations can miss it to within $1.06\cdot10^{-13}$ in absolute silence probability for another device.

## 1. The preparation assumption

Identify the 252 weight-five input labels with ordered occupation determinants in $\mathcal H=\bigwedge^5\mathbb C^{10}$. Prepare the wedge $\psi$ of the first five columns of a Haar unitary on **ten** orbitals. This assumes coherent control of single-particle rotations in this representation. A list of ten binary places alone does not specify that control.

R301 first minimizes variation over the full complex input sphere with the seven emission outcomes at their individual floors. Keep precisely those optimizing devices here. Their no-light effect and the corresponding conditional probability are

```math
 E_0=bI+\Delta P,\qquad
 \Delta=\frac{63}{253\cdot47},\qquad b=\frac{64}{253}-\Delta,\qquad
 f(\psi)=b+\Delta\,z(\psi),\quad z(\psi)=\langle\psi,P\psi\rangle .
```

Here $P$ is a rank-64 orthogonal projection. Any orientation is possible by changing the vacuum input columns of a realizing unitary by a common right unitary. This preserves all sector means. The mean projection overlap is $p=64/252=16/63$ because orbital phases and permutations make the averaged state $I/252$. Thus the mean of $f$ is $\mu=63/253$.

Let $`V_*`$ be the minimum of $`\mathrm{Var}\,z`$ over the orientations. The paper bound and the integer witness below give

```math
 \boxed{\quad L\le V_*<L+2\cdot10^{-25},\qquad
 L=\frac{p/2}{462}+\frac{p(1/2-p)}{330}=\frac{304}{654885}.\quad}
```

The lower bound on the silence standard deviation is $\Delta\sqrt L$. The tiny interval still leaves exact attainment of $L$ open. Optimizing all eight outcomes afresh under an orbital ensemble would be a different question.

## 2. Why the lower bound survives

Use $\tau=\mathrm{Tr}/252$. Write $P=pI+P_1+\cdots+P_5$ in orthogonal operator layers. Layer $j$ consists of the $j$-body operators orthogonal to lower orders on the five-particle sector. Put $x_j=\tau(P_j^2)$. The orbital frame gives

```math
 \mathrm{Var}\,z=\sum_{j=1}^5 \lambda_j x_j,\qquad
 \lambda_j=\binom{11}{j}^{-1},\qquad
 \sum_{j=1}^5 x_j=p(1-p).
```

The eigenvalues are those of the measurement channel in [Guang Hao Low, Theorem 3, equations 41–42](https://arxiv.org/pdf/2208.08964#page=5). We explain the normalization and layer identification here. The channel is

```math
 \mathcal M(A)=252\,\mathbb E_\psi \big[|\psi\rangle\langle\psi|\,\langle\psi,A\psi\rangle\big].
```

Each occupation ray has the same distribution after rotation, so this is also the average of dephasing in a rotated occupation basis. The variance is $\tau((P-pI)\mathcal M(P-pI))$.

On the diagonals let $D_j$ be spanned by indicators that a specified set of $j$ orbitals is occupied. These spaces are nested by summing over one extra occupied index. The channel preserves diagonals by phase symmetry. On diagonals it commutes with permutations. Such matrices have only six free entries, indexed by intersection size of two five-sets. The six projections onto the successive differences of $D_0,\ldots,D_5$ already give six independent commuting matrices of that type. Each difference contains a nonzero product of $j$ occupation differences $n_{i}-n_{k}$ on disjoint pairs. A swap of an unused pair proves orthogonality to any lower monomial. Hence the channel is scalar on each difference with the value supplied by Low.

Rotating $D_j$ spans all operators of order at most $j$. To see this, lift a matrix unit $|A\rangle\langle B|$ on $j$ particles to creation of $A$ after annihilation of $B$ in the five-particle sector, with increasing wedge order and adjoint annihilation. This lift respects orbital changes of basis. The diagonal units lift to the indicators. Projectors onto complex decomposable $j$-vectors span all Hermitian matrices there. Indeed an expectation vanishing on every such vector vanishes on the wedge of any $j$ complex columns by normalization. The resulting polynomial in the entries of the columns and their conjugates vanishes identically. Treating the two sets of variables as independent by an invertible change from real and imaginary parts and taking coordinate columns on either side shows every matrix entry vanishes. Since the channel commutes with orbital rotations and its eigenvalues are distinct, the rotated diagonal differences span exactly the stated layers.

**The extra constraint comes from complementary occupations.** Let $J$ be the antiunitary Hodge complement, sending each occupation blade to its complementary blade with the orientation sign and conjugating coefficients. It commutes with orbital rotations up to the determinant phase, by the defining wedge pairing. On diagonal products of $j$ occupation differences it acts by $(-1)^j$. Equivalently complement substitutes $1-n_i$ for $n_i$, which acts by $(-1)^j$ modulo $D_{j-1}$ on $D_j$. By orthogonality and rotation this is the action on the entire Hermitian layer.

Set $P'=JPJ^{-1}$ and $s=\tau(PP')\ge0$. Squaring the even part $(P+P')/2$ gives

$$
 x_2+x_4=p/2-p^2+s/2,\qquad x_1+x_3+x_5=p/2-s/2.
$$

In particular some variation is forced into the more visible even layers. The exact excess is

```math
 \mathrm{Var}\,z-L=
 \tfrac12(\lambda_4-\lambda_5)s+
 (\lambda_1-\lambda_5)x_1+(\lambda_2-\lambda_4)x_2+
 (\lambda_3-\lambda_5)x_3 .
```

Every coefficient is positive. Equality requires and suffices that the range of $P$ be orthogonal to its Hodge complement and $P-pI$ be orthogonal to all three-body operators including lower orders.

## 3. Checking near equality with integers

The [calculation](../../../papers/relay-2026-12-28/Inside-R302/orbit.py) searches for columns by projecting errors and repeatedly orthonormalizing. Only the resulting rounded rational columns $X$ enter the certificate. Their common denominator is $63\cdot2^{41}$. All the following norm tests square both sides and use integers. Different floating searches may give different witnesses. A failed certificate would stop the replay.

Use unnormalized Frobenius norms, $\epsilon=10^{-11}$ and $Z=XX^\dagger-pI$. The three tests are

```math
 \|X^\dagger X-I\|_F<\epsilon,\qquad
 \|X^\dagger JX\|_F<\epsilon,\qquad
 \|T_3^\dagger Z\|_F<\epsilon ,
```

where $JX$ acts columnwise and $T_3$ is the lift of three-particle matrix units above. Here is how to reproduce the last test and bound its conditioning. Group matrix entries by the ordered sets removed and added, each of size $h$. For $h\le3$ the remaining common spectator set has size $5-h$ among $10-2h$ sites. The lift in this block is the inclusion matrix from $(3-h)$-sets to $(5-h)$-sets, up to row and column shuffle signs from the wedge. With disjoint changed sets $A,B$ and spectators $C$, the row sign is the sign of sorting the concatenation of the sorted lists $A\cup B,C$. The column signs may be dropped in a squared norm.

On an $n$-site subset lattice, let $U$ sum over additions of one site. Direct counting on level $r$ gives $U^\dagger U-UU^\dagger=(n-2r)I$. Thus the two successive additions in the lift have least singular values at least $2$ and $\sqrt 2$. Dividing by two for the two orders gives least singular value at least $\sqrt2$. Consequently the component of $Z$ in the lifted space has norm below $\epsilon$.

Take $P$ to be the exact orthogonal projection onto the columns of $X$. Full rank follows from the first test and $`\|P-XX^\dagger\|_F=\|X^\dagger X-I\|_F`$ by singular values. Orthonormalization increases the second test norm by at most $(1-\epsilon)^{-1}$. It follows that

$$
 x_1+x_2+x_3<4\epsilon^2/252,\qquad s<4\epsilon^2/252 .
$$

The exact excess in section 2 is therefore below $(4/11+2/330)\epsilon^2/252<2\cdot10^{-25}$. The proof relies on the checked inequalities for a finite candidate and does not require convergence of the search to an exact minimizer.

## 4. Removing the phases

For one fixed occupation basis take the projection onto any 64 columns of the normalized Fourier matrix of order 252. Every diagonal entry is $p$, so every one of those preparations has exactly the same silence probability.

For **all real orbital rotations**, a second rational candidate gives an exact rank-64 projection satisfying

$$
 \sup_{\psi\ {\rm real\ Slater}} |z(\psi)-p| < 2\cdot 10^{-11}.
$$

This is a uniform upper example for a complex device probed by real inputs. Whether the supremum can be exactly zero at this rank is left open. The scalar-polynomial argument in section 2 uses independent complex variables. Real decomposable inputs obey quadratic relations that change what can be observed.

Here is the second certificate. Group the matrix entries of $\psi\psi^T$ by their common occupied set $I$ and their symmetric difference $B$ of size $2h$. Within such a block index entries by $h$-subsets $A$ of $B$. Multiply each by the sign of sorting the lists $A,B\setminus A$. The resulting vector is, up to an overall block sign,

```math
 v_A=\mathrm{sgn}(A,B\setminus A)\,y_A y_{B\setminus A}.
```

Here $y$ is the $h$-blade obtained by contracting the common indices $I$ out of $\psi$ and restricting to $B$. Either operation preserves decomposability or gives zero, as can be seen by choosing a basis adapted to each contraction. Moving the common indices past the other entries contributes a sign independent of $A$ in the product.

For $h>0$ and every $(h-1)$-set $T\subset B$, one has $\sum_{A\supset T}v_A=0$. Indeed contracting $T$ out of $y$ gives a vector in its span, whose wedge with $y$ is zero. Its top coefficient gives this relation after sorting, up to a fixed sign. Denote the inclusion matrix from $(h-1)$-sets to $h$-sets by $D_h$. In these signed coordinates the orthogonal projection onto $\ker D_h^T$ has entries

$$
 M_{A,C}=\frac{(-1)^l}{(h+1)\binom hl},\qquad l=h-|A\cap C| .
$$

For $h=0$ use identity. The code checks symmetry by construction, idempotence, $M D_h=0$ and trace $\binom{2h}{h}/(h+1)$ for every needed size using $60M$ with integer entries. This is the kernel dimension by the one-site addition identity above.

The direct sum of these signed projections therefore fixes every real Slater projector. For the new $X$ the code checks the same Gram bound and that this block projection applied to $\mathrm{Re}(XX^\dagger-pI)$ has Frobenius norm below $\epsilon$. Passing to the exact range projection costs less than another $\epsilon$. Pair with the unit Frobenius norm matrix $\psi\psi^T$ to get the stated uniform bound.

## 5. What a detector must compare

One unlabelled count per fresh random input has only the mean. Instead draw an orbital setting, prepare it twice with independent repetitions of the same device preparation, and keep the two silence bits $Y,Y'$ paired. Conditional independence gives $`\mathbb E[(Y-\mu)(Y'-\mu)]=\mathrm{Var}\,f\ge\Delta^2L`$ for complex Haar settings. This is a small covariance. The calculation supplies no guarantee of an affordable sample size, repeatable resets, or access to the required phases in a physical emitter.
