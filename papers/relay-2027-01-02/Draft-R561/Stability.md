# How well can a nearly perfect channel carry a record?

**R561 · Quantitative theorem · Written proof for review**  
[Definitions and zero set](Records.md) · [Numerical checks](alphabet.py) · [Transcript](alphabet.txt)

Fix $q\ge2$. Let $e$ be the **minimum average error over two orthonormal bases**, used to encode and read $q$ equally likely letters, one use, no ancillary assistance. In the notation of the record theorem, let $C_1=0$ and $`C_m=\max\{q^2m(m-1)^2,1+6C_{m-1}\}`$. For every trace-preserving quantum channel of this size,

```math
 \frac{\Delta}{(6+4q)q}\ \le\ e\ \le\
 \frac{6 C_q}{q}\sqrt{2\|T\|_{\rm op}\Delta}.
```

For **unital** channels, including the doors, the lower bound improves to $\Delta/(6q)$ and $T=I$. In the door model this gives $e\ge S/(D^3q)$. Both powers of $\Delta$ are necessary already in dimension two. The constants in the upper bound are intentionally loose. The proof offers a construction from channel data, not a practical calibration procedure from one scalar measurement.

## 1. A good code bounds the defect

Fix any input and output bases $x_a,y_a$ and use $e_0$ for their error. Put $P_{ijk}=A_i A_j^\dagger A_k$, with tuple inner product given by the sum of Frobenius inner products, linear in the second argument. Its squared norm is $\mathrm{tr}(T^2)$ and $`\Delta=2\|\mathrm{Alt}_{ik}P\|^2`$, where Alt is orthogonal projection onto antisymmetric tuples.

For letter $a$, write $`(\langle y_a,A_i x_a\rangle)_i=t_a u_a`$ with $u_a$ a unit vector and $t_a\ge0$, choosing any unit vector when the length is zero. Then $\delta_a=1-t_a^2$ and $\sum\delta_a=qe_0$. For this letter put $C=\sum_i\overline{u_{ai}} A_i$. It is a contraction by trace preservation and Cauchy–Schwarz. The tuples

$$
 u_{ai}\overline{u_{aj}}u_{ak}|y_a\rangle\langle x_a|
$$

are orthonormal across $a$ and symmetric in the outer indices. Their overlaps with $P$ are $\langle y_a,CC^\dagger Cx_a\rangle$. Put $B=I-C^\dagger C$. Then $\langle x_a,Bx_a\rangle\le\delta_a$ and $CBC^\dagger\le I-CC^\dagger$, whose expectation in $y_a$ is at most $\delta_a$. Thus $|\langle y_a,CBx_a\rangle|\le\delta_a$. Each squared overlap is at least $`(t_a-\delta_a)_+^2\ge 1-3\delta_a`$ by expanding the square when positive. Subtracting from the total norm gives

```math
 \Delta\le 6qe_0+2\|T-I\|_F^2 .
```

With $\sigma_a=\Phi(|x_a\rangle\langle x_a|)$, each $`\|\sigma_a-|y_a\rangle\langle y_a|\|_F^2\le2\delta_a`$ by purity at most one. Cauchy–Schwarz gives $`\|T-I\|_F^2\le2q^2e_0`$. Minimize.

## 2. A small defect supplies a code

Set $H_{ij}=A_i^\dagger A_j$. For any tuple $H$, use $`\kappa^2=\sum_{r,s}\|[H_r,H_s]\|_F^2`$, summing over all pairs of tuple indices. The decomposition

$$
 [H_{ij},H_{kl}]=(A_i^\dagger A_j A_k^\dagger-A_k^\dagger A_j A_i^\dagger)A_l
   + A_k^\dagger(A_j A_i^\dagger A_l-A_l A_i^\dagger A_j)
$$

gives $`\kappa\le2\sqrt{2\|T\|_{\rm op}\Delta}`$ by the triangle inequality, summing over $l$ in the first term and $k$ in the second. Replacing each $H_{ij}$ by its two Hermitian parts preserves both $\kappa$ and the total off-diagonal squared norm in every basis. This is the parallelogram identity in each slot, using closure of the list under adjoint with multiplicities. A real orthogonal change of tuple coordinates leaves both quantities invariant. At most $q^2$ nonzero Hermitian matrices remain after such a change, by their real dimension.

**Diagonalization bound.** For a tuple of at most $q^2$ Hermitian matrices in dimension $m\le q$, some basis gives total squared off-diagonal norm at most $C_m\kappa$. For commuting matrices diagonalize jointly. Otherwise, if no single matrix has a consecutive eigenvalue gap exceeding $\sqrt\kappa$, each has spectral diameter at most $(m-1)\sqrt\kappa$. Subtract its least eigenvalue times the identity. The sum of squared norms is at most $q^2m(m-1)^2\kappa$.

If there is a larger gap, diagonalize that member and split at the gap. The total squared norm of both off-block rectangles across the tuple is at most $\kappa$, by commutation with that member. Within either diagonal block a compressed commutator differs from the commutator of the compressions by two products of rectangles. Each product tuple has norm at most $\kappa$ by $`\|AB\|_F\le\|A\|_F\|B\|_F`$ and summing squares over both indices. Hence each child has commutator norm at most $3\kappa$. Apply induction within each block and add the off-block cost. This proves the recurrence. For related joint diagonalization estimates for two Hermitian matrices see [Glashoff and Bronstein](https://arxiv.org/abs/1305.2135).

Use the resulting input basis and write $E$ for the off-diagonal sum. Expanding matrix entries shows

$$
 E=\sum_{a\ne b}\mathrm{tr}(\sigma_a\sigma_b)
 =\mathrm{tr}(T^2)-\sum_a\mathrm{tr}(\sigma_a^2)\le C_q\kappa .
$$

Choose top eigenpairs $\lambda_a,u_a$ of $\sigma_a$. Then $\sum(1-\lambda_a)\le E$ since purity is bounded by the top eigenvalue and $\mathrm{tr}(T^2)\ge q$. Form $V$ with columns $\sqrt{\lambda_a}u_a$. Its Gram matrix has squared off-diagonal norm at most $E$ by positivity and squared diagonal deviation at most $E$. Complete the polar factor of $V$ to a unitary $W$ with columns $w_a$. By singular values,

```math
 \|V-W\|_F^2\le\|V^\dagger V-I\|_F^2\le 2E .
```

The error using $w_a$ is at most $1-\lambda_a+\lambda_a(1-|\langle w_a,u_a\rangle|^2)$ per letter. The second term is bounded by the squared column difference. Thus $qe\le3E$, proving the claim.

## 3. Why neither power improves

For a qubit measured in the computational basis and then re-prepared with a classical bit flip of probability $`0<p<1/2`$, the best basis error is $p$ and $\Delta=6p(1-p)$ by the four diagonal Choi entries. For the [five-door isotropic family](Records.md) take $b=5p/2$ at small $p$. Its error is also $p$ while $\Delta=18p^2-24p^3$. In each case the best success is one half plus half the largest singular value of the Bloch map, by maximizing the output component along the chosen measurement axis. These examples force the linear lower and square-root upper powers at fixed dimension.

The checks exercise random trace-preserving maps, mixtures of unitaries, exactly aligned codes and both limiting examples. They do not optimize an arbitrary measurement. All inequalities here concern basis codes. The exact zero result allows arbitrary unassisted code states and measurements.
