# Why an extensive set of oscillators admits a common phase estimate

**R65 · Operator proof for [the coupled read](README.md)**  
[Algebraic checks](Coupled.lean) · [Compiler output](Lean-log.txt)

All estimates below are uniform in the number of modes for fixed bands. No estimate involves the division of a packet approximation error for each oscillator by the small parameter separately.

## 1. A common domain and finite-size evolution

Use the tensor product of the homogeneous Schrödinger space and the finitely many oscillator spaces for each fixed $h$. Let $D$ be a radicand from (2), with or without a drive. In its homogeneous kinetic part extend the squared momentum function smoothly, nonnegatively and boundedly beyond a fixed ball. In the homogeneous multiplication terms evaluate positions at a smooth bounded radial saturation equal to identity on a ball about zero, with range inside the positive neighborhood in §6. This applies to the homogeneous coordinates **after** deriving the local material derivatives. Use permutation-invariant extensions. Bounds on derivatives in the homogeneous variables and $V$ through the orders used below are uniform. The comparison paths lie in the unchanged region for small $\epsilon$, by smooth dependence and their zero-strength values. The drive contribution to the oscillator matrices has a bounded second derivative in its amplitude, including the inverse kinetic matrix. Consequently
$$
 D=T(p_q)+U(q)+h\sum_\alpha Z_\alpha^T G_\alpha(q)Z_\alpha/2,\quad
 T\ge0,\ U\ge c,\quad c I\le G_\alpha\le C I,\quad hN\le C ,
$$
for some $c>0$ at fixed bands. Here $N$ counts independent real mode blocks of bounded dimension. Dependence on $V$ is understood. Put
$$
 W=1+h\sum_\alpha Z_\alpha^T Z_\alpha.
$$

We need uniform **operator** bounds on the domain of $W$, in addition to form bounds. Any collective observable $O=h\sum Z_\alpha^T L_\alpha(q) Z_\alpha/2$ with real symmetric matrices of uniformly bounded norm satisfies
$`\|O\psi\|\le C\|W\psi\|`$. For example expand in oscillator creation and annihilation operators, estimating the finitely many types separately. A term changes the total occupation by at most two. At a fixed multi-index the sum of absolute row entries and the analogous column sum are each at most $C h(\text{total occupation}+N)$, by $2\sqrt{uv}\le u+v$. The weights of neighboring indices are comparable. Applying weighted Cauchy–Schwarz to $O W^{-1}$ gives the bound. Coefficients depending only on $q$ can be treated fiber by fiber.

Conversely remove $T$ first. Each positive oscillator form used here has a momentum and a position block, with no mixed terms. At fixed $q$ a bounded change of oscillator positions with its inverse transpose on momenta normalizes the momentum form to identity, then an orthogonal rotation diagonalizes the position form. Bounded rescalings give positive frequencies bounded above and below. For example for momentum block $B$ and position block $A$ the squared frequencies are eigenvalues of $B^{1/2}AB^{1/2}$. All changes and their inverses are uniformly bounded on each block and implemented by unitary changes of variables. The diagonal operator controls the standard occupation weight in these variables. The preceding row estimate for the transformed $W$ proves the reverse graph estimate. These arguments hold first for finite oscillator sums or Schwartz vectors and extend by truncating the diagonal expansions. The fiberwise diagonalizations may be chosen measurably by ordering eigenvalues and orthonormalizing projected coordinate vectors. Thus the direct integral is self-adjoint on the common graph domain. Adding bounded self-adjoint $T$ preserves that domain. In particular

```math
 D\ge c,\qquad \|W D^{-1}\|\le C,\quad
 \|D W^{-1}\|\le C,\quad
 \|(D(V')-D(V)) W^{-1}\|\le C|V'-V|. \tag{4}
```

For clarity we define evolution by freezing the Hamiltonian on successively finer meshes of the volume interval. Each piece is a unitary function of its frozen $D$ and preserves $`\|D\psi\|`$. At a switch (4) costs a factor $1+C|\Delta V|$. Products therefore preserve a bounded $W$ graph norm on the whole interval. For two positive operators in this family let $R_D(u)=(D+u)^{-1}$. The scalar square-root integral and the resolvent identity give

```math
 \sqrt D-\sqrt E=\frac1\pi\int_0^\infty
 \sqrt u\, R_D(u)(D-E)R_E(u)\,du . \tag{5}
```

On the common graph domain the integrand acting on $\psi$ has norm bounded by $`C\sqrt u(c+u)^{-2}\|(D-E)W^{-1}\|\|W\psi\|`$, since $R_E$ is bounded by $C/(c+u)$ also in graph norm. Hence the generator is Lipschitz from the graph domain into Hilbert space. Comparing two meshes by Duhamel gives a Cauchy estimate of order mesh size divided by $h$ at each fixed $h$. Forward and reverse products converge strongly by density and their limits are inverse unitaries. We take the mesh limit **before** the large-size limit. The same construction works for scalar phase additions.

## 2. A resolvent estimate along one vector

Use $D$ for the undriven radicand, $d$ for its classical value and $\psi$ a unit vector in the graph domain. Suppose $B$ has bounded $`\|B W^{-1}\|`$, $b$ is bounded, and

```math
 \|(D-d)\psi\|+\|(B-b)\psi\|\le E_*.
```

Because $R_D-(d+u)^{-1}= -R_D(D-d)/(d+u)$ and $B R_D$ is uniformly bounded, we have

```math
 \|R_D B R_D\psi-b(d+u)^{-2}\psi\|
 \le C E_* (c+u)^{-2}. \tag{6}
```

Indeed replace the right resolvent first, then replace $B\psi$, then the left resolvent. This order avoids estimating $B(D-d)\psi$. Integrating with $\sqrt u/\pi$ replaces the scalar by $b/(2\sqrt d)$. In particular the velocity of an observable under $2\sqrt D/(\sqrt3 V)$ agrees in norm, up to $`C E_*`$, with $b/(V\sqrt{3d})$ when $B=(i/h)[D,A]$.

## 3. Fluctuations of all required observables

Use homogeneous components $q,p_q$ and all collective tests

```math
 A_L=h\sum_\alpha Z_\alpha^T L_\alpha Z_\alpha/2,\qquad
 L_\alpha=L_\alpha^T,\quad \max_\alpha\|L_\alpha\|\le1 ,
```

with matrices independent of $q$. For each test use its value $a_A$ under (3), including $a_{A_L}=h\sum\mathrm{tr}(L_\alpha C_\alpha)/2$. Write $`E_*`$ now for the maximum over homogeneous components and supremum over collective tests of $`\|(A-a_A)\psi\|`$. The supremum is **outside** the vector norm. Initially $`E_*\le C\sqrt h`$. This follows for collective tests by independence, uniform Gaussian fourth moments and the variance bound $C h^2 N$. A supremum of these numerical bounds does not require simultaneous eigenstates.

At the current vector and comparison point the following estimates hold:

```math
 \|(D-d)\psi\|\le C E_*,\qquad
 \|(B-b)\psi\|\le C E_*, \tag{7}
```

where $B=(i/h)[D,A]$ and $b$ is the corresponding classical velocity in $\tau$ time. For the homogeneous observables the commutators are the exact derivatives $T'$ or negative potential gradients, including gradients of the quadratic forms. The momentum functions are controlled by the joint momentum spectral measure and their Lipschitz bounds, and likewise for functions of position. For a collective term with coefficients depending on $q$, first evaluate the matrices at the comparison position to obtain a fixed test with bounded norm. To handle the change of coefficients, factor the difference as a sum of $`(q_i-q_{*,i})`$ times matrices of bounded derivatives along the segment. One cannot simply bound the product of two unbounded observables by their separate deviations. Instead apply the operator bound **fiberwise** to the original matrix difference, whose norm is at most $`C\min(1,|q-q_*|)`$. It gives

```math
 \|O_{\rm diff}\psi\|\le C\|\min(1,|q-q_*|) W\psi\|
 \le C\big(\|(W-w_*)\psi\|+|w_*|\||q-q_*|\psi\|\big),
```

where $`w_*`$ is the bounded comparison value of $W$, itself identity plus twice a test. This proves the necessary product estimate. For the collective tests the quadratic commutator gives matrices $L_\alpha JG_\alpha-G_\alpha J L_\alpha$ in the derivative of the quadratic form. They are bounded, and evaluation agrees exactly with (3) by cyclicity of trace. All these $B$ have bounded graph norm as maps into the Hilbert space. The same proof of (7) applies to the drive derivative $B_j$ and $b_j^{\rm dr}$.

Here are details justifying use of commutators with unbounded tests. At frozen volume conjugate $D$ by $e^{-izA}$ on the left and $e^{izA}$ on the right. For homogeneous tests this translates position or momentum. For a collective test it effects a linear canonical transformation within each oscillator block generated by its quadratic form. This last fact also follows by expanding the exponential on finite Hermite vectors for small $z$ (successive factors grow at most linearly with occupation, so these vectors are analytic), commuting the linear quadratures, and iterating. The conjugations preserve the graph domain and are strongly continuous there, by (4), the row estimate and density. The transformed coefficients are differentiable in the graph-to-Hilbert norm. The derivative is $i[D,A]=h B$. Formula (5) gives the derivative of the transformed square root by the integral in (6) with $hB$. For instance the extra resolvent difference after one substitution is bounded by another factor $O(|z|)$ using the uniformly bounded graph map of a coefficient difference followed by $R_D$.

For the frozen propagator $U$, conjugate $U$ in the same way. Differentiating Duhamel's difference formula on a graph vector gives the integrated commutator with the square root. The derivative bound follows from (5) and graph preservation, so the integral limit is justified. If the initial vector belongs also to the domain of $A$, rearranging this difference quotient gives existence of the strong derivative of $e^{-izA}U\psi$ at zero. Thus $U\psi$ belongs to the domain of $A$ and

```math
 A U(t)\psi=U(t)A\psi+
 \int_0^t U(t-s)\frac{i}{h}[H_{\rm off},A]U(s)\psi\,ds
```

in the integrated sense just established. Here $t$ denotes a volume increment. This argument avoids assuming an additional derivative of $A\psi$.

Use the same frozen volume parameters and clock prefactor in (3) on each piece, evolving the comparison point continuously. Subtract the scalar comparison trajectory under this integral, apply (6)–(7), then take the supremum. On the whole mesh

```math
 E_*(V)\le C\sqrt h+C\int_1^V E_*(v)\,dv\le C'\sqrt h . \tag{8}
```

The constants are uniform for small mesh size. Classical frozen trajectories remain in the required neighborhood by continuous dependence. At fixed finite size there are finitely many test coefficients and the supremum may be taken over a countable dense subset. Passing to the limit uses strong convergence of vectors, classical ODE convergence and lower semicontinuity of the norm for each closed test with bounded graph images. Alternatively all estimates in the next step can be made before passing to the limit.

## 4. Uniform approximation of the drive on the undriven state

Let $D_j=D+a B_j+a^2 M_j$ with $`\|M_j W^{-1}\|\le C`$. In (5) replace $R_{D_j}$ by $R_D$. The difference costs $O(a^2)$ after integration on vectors with bounded $W$ norm. Explicitly the new term has a left resolvent bounded by $1/(c+u)$, a factor $(D_j-D)R_D=O(a)$ and the remaining $`(D_j-D)R_D\psi=O(a)\|W\psi\|/(c+u)`$. The term $a^2 M_j$ has the same bound after including its left resolvent. For the linear term apply (6)–(8) to $B_j$. Restoring the common prefactor gives the claimed $O(a\sqrt h+a^2)$ error. The undriven graph bound is uniform because the initial product has bounded $W$ second moment. Duhamel comparison with the added scalar phase now proves [the readout estimate](README.md) on the limiting evolutions.

The proof exploits both collective concentration and a small drive. It gives no approximation of the joint state by independent outgoing waves. All constants may depend on band cutoffs and the chosen material.
