# What vacuum stress can count

**Daniel John Murray · The Bounded Observer · R210 · Research draft**

[Guide](README.md) · [A separate test using a prepared pair](Pair.md)

R209 *Stress* exhibited two laboratories with identical vacuum stress correlations at every order. One can prepare an individual heavy particle from vacuum. The other must accompany it with radiation. What information about the underlying fields survives that ambiguity?

**In a specified free-field family, a single component of the stress two-point function determines every positive elementary mass and its scalar and Dirac multiplicities.** With only real scalars it also counts the massless fields. Unknown quadratic improvements of the scalar stress tensor, including mixing between different masses, leave this test unchanged.

With massless Dirac and Maxwell radiation admitted, the two-point test counts only a weighted sum at zero mass. Three-point stress data separate the three kinds of radiation. Higher correlations even recover the unknown scalar improvement matrix up to a change of basis. The last result is an exact inverse problem on paper. The data are complete ordered correlations as distributions, and some steps are highly sensitive to errors.

## 1 · The model and the data

Use flat $3+1$ dimensional spacetime with $\eta=\mathrm{diag}(1,-1,-1,-1)$ and $\hbar=c=1$. Take finitely many independent, canonically normalized free fields. Admit real scalars and four-component Dirac fields of nonnegative mass, and free Maxwell fields. Each Dirac field includes particles and antiparticles. All enter the total stress with their standard translation normalization. Use the symmetric Dirac stress and gauge-invariant Maxwell stress. No interacting sector or further species is included.

For the column $\phi$ of $N$ real scalars let $M^2$ be the diagonal mass-squared matrix. Use vacuum normal ordering throughout. The scalar part is the sum of

```math
 T^{(i)}_{\mu\nu}=
 \mathopen{:}\partial_\mu\phi_i\partial_\nu\phi_i
 -\tfrac12\eta_{\mu\nu}\big((\partial\phi_i)^2-m_i^2\phi_i^2\big)\mathclose{:}
```

and the improvement

$$
 L_{\mu\nu}\mathopen{:}\phi^T\Xi\phi\mathclose{:},
 \qquad L_{\mu\nu}=\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu.
$$

Here $\Xi$ is any constant real symmetric matrix. This is the flat-space freedom associated with coupling the curvature scalar to a quadratic form in the fields. The improvement is identically conserved. For the origin of this freedom see [Callan, Coleman and Jackiw](https://www.sciencedirect.com/science/article/pii/0003491670903945). We infer the coefficients of the displayed flat-space operator. Terms whose first metric variation vanishes about flat space, such as a pure curvature-squared term, are outside that inference.

Use exact ordered vacuum correlations of the stress as Wightman distributions, with all components and translation units calibrated. The ordering is the written operator order. Time-ordered Green functions with unspecified contact terms require separate treatment. For the connected two-point function write

```math
 W_{\mu\nu,\rho\sigma}(P)=\int d^4x\,e^{iP\cdot x}
 \langle\Omega,T_{\mu\nu}(x)T_{\rho\sigma}(0)\Omega\rangle_c .
```

Free stress spectral densities have a substantial literature, including [Cappelli, Friedan and Latorre](https://www.sciencedirect.com/science/article/pii/0550321391901024). The normalization and inversion used here follow below.

## 2 · A shear measurement isolates the masses

Take $P=(\sqrt s,0,0,0)$ with $s>0$ and define

```math
 G(s)=\frac{960\pi}{s^2}W_{12,12}(P),\qquad
 \beta_m(s)=\sqrt{(1-4m^2/s)_+}.
```

Use the densities on open timelike intervals, with thresholds read from their limits. Since the improvement contributes the factor $P_1P_2-\eta_{12}s=0$, even a coupling between different scalar masses drops out. Let $n_m,d_m$ be the real scalar and Dirac multiplicities and $v$ the number of Maxwell fields. Then

$$
 \boxed{\displaystyle
 G(s)=12v+\sum_m\left[n_m\beta_m^5+
 d_m(10\beta_m^3-4\beta_m^5)\right].}
$$

**Scalar calculation.** In the pair rest frame the two three-momenta are $\pm q$ with $`|q|=\sqrt s\,\beta_m/2`$. The vacuum-to-pair matrix element of $T_{12}$ is $2q_1q_2$. With measure $d^3k/((2\pi)^3 2k^0)$ per particle and $(2\pi)^4\delta^4(P-k-l)$ the integrated two-body phase volume is $\beta_m/(8\pi)$ above threshold. The radial integral uses $\delta(\sqrt s-2\sqrt{m^2+|q|^2})$. Divide by two for identical particles. The angular average of $q_1^2q_2^2$ is $|q|^4/15$, giving $s^2\beta_m^5/(960\pi)$.

**Dirac calculation.** The pair vertex of the symmetric stress is, up to a common sign, $(q_1J_2+q_2J_1)/2$, where $J_i=\bar v(l)\gamma_i u(k)$. The spin sum from the gamma trace is $4(s\delta_{ij}/2-2q_iq_j)$ for $J_i\overline{J_j}$. Thus the squared vertex averages to $s|q|^2/3-8|q|^4/15$. Multiply by $\beta_m/(8\pi)$ because the two particles are distinct. This gives the stated contribution.

**Massless normalization.** In four dimensions the separated conformal stress two-point coefficients of a real scalar, a Dirac field and a Maxwell field are in ratio $1:6:12$, by [Osborn and Petkou, Eqs. (5.5), (5.6), (5.16)](https://arxiv.org/pdf/hep-th/9307010#page=19). The same tensor shape fixes the timelike spectral ratio. The conformal choice for the scalar gives the same shear as any $\Xi$. The spin-two part of a stress correlator occurs even for elementary spin-zero fields.

**Inverse.** Subtract the constant $G(0+)=n_0+6d_0+12v$. The first onset of a positive residual occurs at $4m^2$ for the least remaining positive mass. Every species contributes strictly positively above its edge. On the first open interval after this onset, divide the residual by $\beta_m^3$. The affine function of $\beta_m^2$ has intercept $10d_m$ and slope $n_m-4d_m$. Equivalently take the two right limits at the onset for the value and first derivative in $\beta_m^2$. Subtract this entire mass contribution and repeat. Finite field count ensures termination. In particular a massive particle can be identifiable here even when its mass shell carries no one-particle spectral weight in the accessible vacuum sector.

## 3 · A scalar count with explicit resolution

For a purely scalar list put $t_i=4m_i^2$ and use the transform

```math
 B(s)=\frac{16}{5\pi}\int_0^s
 \frac{u^{5/2}G(u)}{\sqrt{s-u}}\,du
 =\sum_i(s-t_i)_+^3 .
```

The identity follows by substituting $u=t_i+(s-t_i)y$ on each nonempty interval and using $\int_0^1 y^{5/2}(1-y)^{-1/2}dy=5\pi/16$. The third derivative divided by six counts the thresholds below $s$ away from edges, including those at zero. One may also first subtract the known nonscalar contributions.

Let $\Delta_h B(s)=B(s+h)-B(s)$ with $h>0$. The number $\Delta_h^3B(s)/(6h^3)$ is the average count at $s+u_1+u_2+u_3$ for three independent uniform $u_i\in[0,h]$. If $|\widehat G-G|\le\epsilon$ throughout the integration range then $|\widehat B(u)-B(u)|\le\epsilon u^3$. Thus the error on this averaged count is at most

$$
 \frac43\epsilon\left(\frac{s+3h}{h}\right)^3 .
$$

On a known threshold-free interval the count can be rounded if this bound is below $1/2$. This assumes error control on the **normalized** shear over a continuum. In particular it is demanding near $s=0$. A finite range of energies cannot rule out heavier fields.

## 4 · How a third insertion separates radiation

Twelve massless conformally improved real scalars, two massless Dirac fields and one Maxwell field give three alternative theories with identical vacuum stress two-point functions. The three-point tensors distinguish them. Here is how to use that fact even when the scalar improvements are unknown.

Write $`\Theta=T^\alpha{}_\alpha`$ and take the following local derivative of each insertion,

$$
 J_{\mu\nu}=\Box T_{\mu\nu}-\tfrac13 L_{\mu\nu}\Theta .
$$

Since $`L^\alpha{}_\alpha=3\Box`$, all improvements cancel identically. Compute the connected triple of $J$ and subtract the contributions of the massive free fields already counted, evaluating those at any convenient scalar improvement. Connected moments of the remaining independent fields add. Use conformal improvements for the massless scalars. All remaining traces then vanish by the free equations, so this remainder is the massless conformal stress triple with a $\Box$ at each point.

**Why the derivatives can be removed.** A connected Wick graph of normal ordered bilinears is a cycle with two edges at each vertex, including a double edge for two vertices. Before pushing forward to external momenta, each edge carries an independent positive-energy shell measure with polynomial weights from derivatives, spin sums or field strengths. Orient edges by the Wightman order. The total energy crossing a cut between successive vertices is fixed by a partial sum of external energies. Every edge crosses some such cut. Therefore compact external momentum sets bound every edge energy and the pushforwards are locally finite measures, including in the massless case.

At any vertex its external momentum $P_i$ is a signed sum or difference of two independently integrated shell momenta. The condition $P_i^2=0$ has measure zero. At nonzero radial momenta it fixes at most one relative angular cosine. Zero radial momenta also have zero shell measure. Hence none of these measures charges the union of the exceptional sets. Division by the product of $-P_i^2$ away from that union uniquely recovers the original measure, setting its mass on the union to zero. This is a uniqueness argument within the stated free model. It supplies no uniform noise bound near the zeros.

For an explicit test, use the separated collinear Euclidean components of this recovered tensor. The free Wightman functions give them by continuation, or at equal real time by rotating each covariant time index with $x^0=-i x^4$. Choose three distinct directions $a,b,c$ transverse to the line in four Euclidean dimensions. Multiply each of the three entries with index pairs

$$
 (aa,bb,cc),\qquad (aa,bc,bc),\qquad (ab,bc,ca)
$$

by $`(2\pi^2)^3\prod_{i<j}|x_i-x_j|^4`$. With no summation over $a,b,c$, the resulting column is

```math
 \begin{pmatrix}
 20/27&-2&-48\\
 -2/9& 2& 32\\
 8/27& 0&-16
 \end{pmatrix}
 \begin{pmatrix}n_0\\d_0\\v\end{pmatrix}.
```

These are the three amplitudes of [Osborn and Petkou, Eqs. (4.20)–(4.21)](https://arxiv.org/pdf/hep-th/9307010#page=17) evaluated with [Eqs. (5.12), (5.13), (5.17)](https://arxiv.org/pdf/hep-th/9307010#page=20). The determinant is $-64/9$. This completes the species count without fitting any scalar curvature coefficient.

## 5 · How much of the improvement is visible at order two?

Subtract the known nonscalar connected correlations. The scalar trace by the free equations is

$$
 \Theta_\phi=\mathopen{:}\phi^T M^2\phi\mathclose{:}
 -\tfrac12\Box\mathopen{:}\phi^T D\phi\mathclose{:},
 \qquad D=I-6\Xi .
$$

For each distinct scalar mass $a$ let $P_a$ project onto its species block. Write $D_{ab}=P_a D P_b$. The pair vertex is $2M^2+sD$. The same phase-space calculation as in §2 gives the trace density

```math
 16\pi W_{\Theta_\phi,\Theta_\phi}(s)
 =\sum_{a,b}\mathbf1_{s>(a+b)^2}
 \frac{\sqrt{(s-(a+b)^2)(s-(a-b)^2)}}{s}
 \|2a^2\delta_{ab}P_a+sD_{ab}\|_F^2 ,
```

where the squared Frobenius norm sums the squared entries. The sum uses ordered mass pairs. The single global identical-particle factor is compensated for distinct species by the two orders.

This determines $`\mathrm{tr}\,D_{aa}`$ for every positive $a$ and $`\|D_{ab}\|_F^2`$ for every pair. To check possible coincident thresholds, process the distinct values $t=(a+b)^2$ in increasing order, subtracting earlier contributions. Divide by $\sqrt{s-t}/s$ just above $t$. Each unordered pair contributes a polynomial times $\sqrt{s-u}$ with $u=(a-b)^2$. At fixed $t$ the different unordered pairs have distinct $u$. In a putative zero combination, analytic uniqueness on the real interval above the largest $u$ permits approach to that endpoint from above. A nonzero polynomial times its square root has half-integer leading power, whereas all other terms are analytic there. Its polynomial must vanish. Repeat. Thus each polynomial is fixed. For a diagonal block it equals

```math
 4a^4 n_a+4a^2s\,\mathrm{tr}\,D_{aa}
 +s^2\mathrm{tr}(D_{aa}^2).
```

The linear term disappears at zero mass. A single massless scalar with $D=+1$ or $D=-1$ already gives identical stress two-point data. Indeed in the timelike rest frame conservation removes the time components, and rotations leave only the trace and traceless spatial tensor channels. These have the same weights in both examples, with no extra null-shell measure by §4. For three positive equal masses even the two different lists of eigenvalues $(-1,0,1)$ and $(-1,-1,2)/\sqrt3$ have the same first and second sums.

With three distinct scalar masses and one field at each, the two-point test gives the absolute values of the off-diagonal entries of $D$. Flipping just one nonzero entry and its transpose can change the sign of $D_{12}D_{23}D_{31}$. No choice of field signs changes this product. It first appears as a three-vertex cycle below.

## 6 · Recovering arbitrary mixing at higher orders

**Finite-order claim.** For $N\ge1$ real scalar fields, stress correlations through order $\max(3,2N^2+1)$ determine $(M^2,\Xi)$ up to simultaneous real orthogonal conjugation. The bound is sufficient. We do not claim it is minimal. If $\Xi$ was specified from the start, §§2–4 already finish the mass and field count.

### 6.1 · Recover the cycles of a matrix

For each list of masses, including repetitions, define

$$
 c(a_1,\ldots,a_n)=\mathrm{tr}
 (P_{a_1}D P_{a_2}D\cdots P_{a_n}D).
$$

The number is invariant under cyclic shifts and reversal by the real symmetry of $D$. Section 5 gives the case $n=2$ and the length-one traces except at zero mass.

Proceed by induction for $n\ge3$. Take the connected $n$-point function of $\Theta_\phi$. The Wick rule gives a sum over undirected simple cycles through all $n$ labelled vertices. Each edge has a scalar mass and carries its two-point function, with the earlier position in the written word first. At each vertex choose $M^2$ or $D$, applying $-\Box/2$ in that variable for the second choice. Summing species indices around the cycle gives the matrix trace with the edge projections and chosen vertex matrices. There are $2^n$ Wick choices per undirected cycle, since two different incident edges can be assigned to the two fields at each vertex in two ways.

Every term containing $M^2$ is already determined. Indeed $P_a M^2 P_b=\delta_{ab}a^2P_a$ merges adjacent labels and reduces the trace to a shorter one. A trace with only one $D$ left must have all masses equal and its coefficient vanishes for zero mass. A term with none uses only known masses and counts.

After subtracting these terms, divide by $2^n$ and remove the product of $-\Box_i/2$ as justified in §4. At mutually distinct equal-time positions $x_i$ in three-space the resulting known function is

```math
 \sum_{C}\ \sum_{\{a_e:e\in C\}}
 c(a_{e_1},\ldots,a_{e_n})\prod_{e=ij\in C}\Delta_{a_e}(|x_i-x_j|).
```

The edges $e_1,\ldots,e_n$ are read in cycle order. The restriction is smooth at these separated points. We next show that this sum fixes each trace, including words in which zero mass occurs repeatedly.

### 6.2 · Separate the positive masses by distance

At spacelike distance $r>0$, representing the inverse square root in the equal-time Fourier integral by a Gaussian integral gives

```math
 \Delta_m(r)=\frac1{16\pi^2}\int_0^\infty
 u^{-2}e^{-m^2u-r^2/(4u)}\,du .
```

Thus $\Delta_0(r)=1/(4\pi^2 r^2)$. For $m>0$, substituting $u=rv/(2m)$ and expanding at the nondegenerate minimum $v=1$ of $(v+1/v)/2$ gives $\Delta_m(r)\sim c_m r^{-3/2}e^{-mr}$ with $c_m>0$.

Write $x_i=L z_i$ and group terms by the positive mass assigned to each labelled edge. An edge with zero assigned weight may be absent or massless. Each group has its own rate

```math
 \sigma(z)=\sum_{i<j} m_{ij}|z_i-z_j|.
```

For generic distinct points all these finitely many rates are different. A linear combination of the distances vanishing on an open set would vanish throughout the connected configuration space by real analyticity. Let $z_i$ pass through $z_j$ along a line away from all other points. Only that pair has a cusp, forcing its coefficient to vanish. This works for every pair.

Within a group, every positive-mass propagator is identical across all terms and the number of massless factors is fixed. The group is therefore a known nonvanishing function of $L$ times a single unknown coefficient at that shape. In a zero combination, division by the slowest decaying group factor and passage to $L\to\infty$ forces its coefficient to vanish. Remove the group and continue. This determines each coefficient function for generic shapes. It is essential that the whole positive-mass factor is known, including its subleading dependence on $L$.

### 6.3 · Separate the massless edges

For the wholly massless group the same $c(0,\ldots,0)$ multiplies all the cycles, with a strictly positive sum of kernels. Otherwise fix the positive edges. Up to known constants the remaining coefficient functions are sums of terms

$$
 c_C\prod_{ij\in Z_C} d_{ij}^{-1},\qquad
 d_{ij}=\sum_{\ell=1}^3 (z_{i\ell}-z_{j\ell})^2 ,
$$

where $Z_C$ is the massless edge set completing the cycle. Different completions have distinct sets of the same size. Each is a forest of paths since at least one cycle edge was removed.

Suppose the rational sum vanishes for generic real shapes. Clearing denominators gives a polynomial identity, valid also for complex coordinates with the displayed bilinear squares. Select one completion $Z$. Along each of its paths give successive edges increments $(\cos\theta,\sin\theta,i)$ with distinct angles modulo $2\pi$. Each increment has square zero. The sum of two or more consecutive increments has strictly negative square, since every pairwise dot product is $\cos(\theta-\theta')-1<0$. Separate different paths and isolated vertices by sufficiently large real translations in the first coordinate. Exactly the pairs in $Z$ now have zero square. Multiply the rational identity by $\prod_{ij\in Z}d_{ij}$, cancel common factors in each term and evaluate there. Only the selected coefficient survives. Hence every completion is determined. Complex coordinates here are a polynomial test, with no physical continuation assumption.

This proves the induction. In particular, for commuting improvements the trace cycles at a single positive mass reduce to the power sums of its $D$ eigenvalues, which give the improvement eigenvalues by the inverse affine transformation, so the number of insertions needed in that block can be much smaller.

### 6.4 · Resolve the last trace and the basis freedom

The massless block $D_{00}$ has $n_0$ real eigenvalues $\lambda_j$ counting multiplicity. Its power sums of orders $2,\ldots,2n_0+1$ give the first $2n_0$ moments starting at degree zero of $\sum_j\lambda_j^2\delta_{\lambda_j}$. Two candidate measures have a difference on at most $2n_0$ points. The Vandermonde determinant forces that difference to vanish. Divide nonzero weights by the squared positions to recover multiplicities, then use $n_0$ for the zeros. Thus the missing first trace is fixed. If there is no massless block this step is unnecessary.

All matrix-word traces in $M^2,D$ through length $2N^2$ now follow by expanding in the mass projections. For clarity, consider two candidates with these traces equal. Complex spans of matrix words up to length $N^2-1$, including identity, already give their generated matrix algebras. The dimension starts at one, is at most $N^2$ and cannot grow again after a plateau. Traces give the Hilbert–Schmidt Gram matrices of words through length $N^2$, because taking adjoints reverses a word. Matching the words therefore gives a well-defined isometry, including the relations expressing one further generator multiplication. This intertwines multiplication by both generators and preserves adjoints, identity and trace.

A trace-preserving isomorphism of these finite matrix star algebras is implemented by a unitary. Indeed in the direct sum decomposition into matrix blocks, the trace of a minimal projection is the block multiplicity. Matching matrix units then identifies orthonormal bases, including the multiplicities. Write the unitary as $A+iB$ with real $A,B$. Both are intertwiners of the real generators, and $\det(A+tB)$ is nonzero for some real $t$ since it is nonzero at $i$. The orthogonal factor of that invertible real intertwiner also intertwines, since its positive squared length commutes with the two symmetric generators. This proves the claim. Conversely an orthogonal relabelling of the underlying real fields preserves all their stress data.

## 7 · What remains inaccessible

In the scalar theory simultaneous sign reversal $\phi\mapsto-\phi$ preserves **every** stress insertion above, including off-diagonal improvements. Restrict the field algebra to its invariant operators on the even vacuum subspace. Vacuum stress words remain identical, but an isolated one-scalar state is odd. With both a massive and a massless field, a heavy-light pair can approach the heavy mass as closely as desired without supplying an atom there. This is the R209 *Stress* distinction. The shear measurement finds the heavy constituent through the two-particle matrix element even when no available operation can create it alone.

Thus the recovered list describes the assumed free constituents. It does not decide which field algebra the laboratory controls, whether two real fields should be called a charged complex field, or which charged representations are accessible. The [pair experiment](Pair.md) gives a different way of testing the mass in a restricted laboratory. Even within the free family the cost of inferring exact distributions remains an experimental issue. The derivation uses neither gravity as a detector nor a dynamical metric. No conclusion about a general interacting spectrum or selection of the matter content of nature follows from this calculation.
