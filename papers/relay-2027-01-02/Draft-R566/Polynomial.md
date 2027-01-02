# A growing measurement range with a polynomial penalty

**R566 · Extension of [Window](Window.md) · Written proof for review**  
[Normal-coordinate checks](normal.py) · [Transcript](normal.txt)

The earlier elementary volume bound spent $O(q^2\log q)$ in the log partition comparison. Here a common orientation factor cancels and the loss falls to $O(q^2\log B)$. This allows $B$ itself to be of order $\log q$. The proof uses regular nearest commuting configurations, keeping control as the regular locus approaches collisions.

## 1. Statement

Keep all [Window](Window.md) inputs and notation, including the corresponding periodic Fourier estimates. Instead of requiring $B/\log q\to\infty$, assume

```math
1/8<\alpha<1/4,\qquad \beta\ge q^P,\qquad
P>\max\{72,\ 5/(1/4-\alpha),\ 24/(8\alpha-1)\}.
```

In particular $\alpha=3/16,\ \beta=q^{96}$ works. With equilibrium probability at least $1-\exp(-c q^2\log B)$ for sufficiently large $q$, there is an approximating commuting list as in Window with the same error $\epsilon=Cq^3 B^{1/4}\beta^{-1/4}$ and

$$
D(\mu)\le T_\ell+C\log(B)/B .
$$

Thus in its section 6 one may take

```math
m=\left\lfloor\min\left\{\ell/h,\ \frac{\log(B/\log B)}{128}\right\}\right\rfloor .
```

For the displayed polynomial example the certified word radius grows at order $\log\log q$ and the intermediate return law holds for $t\to\infty$, $t=o((\log\log q)^2)$. This is an existence and concentration estimate at very large sizes. It gives no useful minimum experimental size.

## 2. Nearest commuting configurations

Use the cutoff and clustering argument of Window §3, which requires only $\epsilon=o(1)$. Equip $U(q)^4$ with product Frobenius metric, writing tangent vectors as $iY_i V_i$ with $Y_i$ Hermitian. For each tuple $V$ under the cutoff take a nearest commuting tuple $D$ by minimizing

$$
 f(D,V)=\frac12\sum_i\sum_{\theta\in\mathrm{angles}(V_i D_i^\dagger)}\theta^2,\qquad -\pi\le\theta\le\pi
$$

with multiplicities. This function is continuous on the compact domain. Chord-angle comparison with the commuting approximation already constructed gives $`\|Y\|_F\le\epsilon`$ after a constant enlargement, with $V_i=e^{iY_i}D_i$. All relative logarithms in the following local calculation are near identity and smooth. The derivative along $\dot D_i=iK_i D_i$ is $-\sum_i\mathrm{tr}(Y_iK_i)$ by cyclicity in the power series of $-\mathrm{tr}(\log(V_i D_i^\dagger)^2)/2$.

**Degenerate feet have zero ambient volume.** If the simultaneous eigenvalue blocks have sizes $n_a$, put $M_2=\sum_a n_a^2$ and let $k$ be the number of blocks. The parameters of $D$ have real dimension $q^2-M_2+4k$. Inside a repeated block one can independently vary any one door along any Hermitian direction, since the other doors in the block are scalar. Thus every within-block part of $Y$ vanishes. On the off-block parts stationarity under simultaneous conjugation gives another $q^2-M_2$ independent constraints, since different blocks have different phase lists. At most $3(q^2-M_2)$ normal parameters remain. The total dimension $4(q^2-M_2)+4k$ is strictly smaller than $4q^2$ if any $n_a>1$. Each fixed multiplicity stratum is covered by countably many smooth charts with smooth frames for these constraints. Their images have zero ambient volume. This also handles tuples with more than one nearest point if one is degenerate.

Now use a joint eigenframe on the regular locus. With $D_i=\mathrm{diag}(e^{ix_{ai}})$ define

```math
v_{ab,i}=1-e^{i(x_{ai}-x_{bi})},\qquad r_{ab}=\|v_{ab}\|_2 .
```

Here $r$ is chord length, comparable to the wrapped angle length and satisfying the triangle inequality. This replaces the unwrapped radius of Window. The coordinates of $D$ are its $4q$ phases and an orientation in $U(q)/U(1)^q$. At a point, use orthonormal coordinates on this quotient given by unit Frobenius off-diagonal generators. If $T$ maps coordinate velocities to the tuple $K$, then $`T^*T`$ has entries 1 in the phase directions and $r_{ab}^2$ in each of the two real directions for each unordered pair. In fact conjugation by $e^{iA}$ differentiates to $K_i=A-D_i A D_i^\dagger$. The condition $`T^*Y=0`$ makes each diagonal zero and each complex four-vector $`y_{ab}=((Y_i)_{ab})_{i=1}^4`$ perpendicular to $v_{ab}$. There are three complex directions per unordered pair.

## 3. Jacobian near a nearly singular orbit

In local base coordinates $z$ and orthonormal normal coordinates $u$, write $Y=F(z)u$ with $F$ an orthonormal frame of $`\ker T^*`$. The map to tuples is $V_i=\exp(iY_i)D_i$. At a nearest point its absolute Jacobian with respect to product phase, quotient and normal volumes is at most

```math
 \frac{\det \nabla^2_z f(D,V)}{\sqrt{\det(T^*T)}}
 \ \le\ C^{q^2}\prod_{a<b}(r_{ab}+\epsilon)^2.
```

To prove the first inequality write $Y=L(z,V)$ for the tuple of relative logarithms divided by $i$. Differentiating $F(z)u=L(z,V)$ gives $`L_V\,dV=[\partial_z(Fu)-L_z,\ F]\,(dz,du)`$. The inverse of $L_V$ has volume Jacobian at most one by the exponential differential in Window §4. Project the first columns onto the tangent directions by $`(T^*T)^{-1/2}T^*`$ and use $`T^*F=0`$. The other columns already form an orthonormal basis of the orthogonal complement. The projected first block is $`(T^*T)^{-1/2}\nabla_z^2 f`$ because the gradient at fixed $V$ is $`-T^*L`$ and $`\partial_z(T^*F)=0`$.

At a minimum the Hessian is positive semidefinite. Each of its diagonal entries is bounded by $`C(\|\dot D\|_F^2+\epsilon\|\ddot D\|_F)`$, using the logarithm power series near identity. The bound is uniform in dimension. The terms containing two first derivatives are controlled by Frobenius Cauchy–Schwarz and operator norms of the remaining powers. A term with one second derivative is multiplied by a first derivative of the scalar function $-(\log z)^2/2$ that vanishes at 1 and hence has matrix Frobenius norm $O(\epsilon)$. A phase coordinate therefore costs $O(1)$. An orientation direction $A$ of unit Frobenius norm has speed $r_{ab}$ and acceleration at most $2r_{ab}$ by the double commutator. Thus its Hessian entry costs $O(r_{ab}^2+\epsilon r_{ab})$. Hadamard's determinant bound, followed by division by $`\prod_{a<b} r_{ab}^2`$, proves the second inequality.

The volume estimate integrates this Jacobian on the part of the normal bundle where the foot minimizes $f$. The smooth change-of-variables inequality counts each covered image point at least once. Equivalently cover the nonsingular part by local inverse charts, partition domains into disjoint measurable pieces and add. The singular image has measure zero by the critical value theorem. Coincident minimizers or different labelings only increase this upper bound. The quotient and normal volume elements are intrinsic, so no multiplication by a number of local charts is needed.

## 4. The far entries share one commutator budget

Set $`\delta=C q \sqrt B\,\beta^{-1/2}`$ and $\tau=q^{-10}$. On the cutoff the six pair commutators together have Frobenius norm at most $\delta$. Their linearization at $D$, right multiplied by $(D_iD_j)^\dagger$, has entries $i(v_{ab,j}y_{ab,i}-v_{ab,i}y_{ab,j})$. The sum of their squared moduli per pair is $`r_{ab}^2\|y_{ab}\|^2`$ by perpendicularity. Expanding the exponential, the combined nonlinear remainder is $O(\epsilon^2)$, so

```math
 \left(\sum_{a<b} r_{ab}^2\|y_{ab}\|^2\right)^{1/2}\le C\epsilon^2 .
```

For $r_{ab}>\tau$ improve this bound to $C\delta$ on that part of the sum. In every quadratic product with intermediate index $c$, either $r_{ac}>\tau/2$ or $r_{cb}>\tau/2$. The corresponding restricted $Y$ has Frobenius norm $O(\epsilon^2/\tau)$ by the coarse estimate. Entrywise absolute values and Frobenius submultiplicativity therefore bound the far part of every quadratic product by $C\epsilon^3/\tau$. The diagonal unitary factors change no absolute values. Cubic and higher terms contribute $O(\epsilon^3)$. Finally

$$
 \epsilon^3/(\tau\delta)=O(q^{18} B^{1/4}\beta^{-1/4})=o(1)
$$

by $P>72$. This proves the improved far bound.

For $f$ far unordered pairs the normal volume is thus bounded by a ball of radius $C\delta$ in $6f$ real dimensions times $\prod_{\rm far}r_{ab}^{-6}$. The ball volume is bounded by

$$
 (C\delta/\sqrt f)^{6f}\le e^{Cq^2}B^{3f}\beta^{-3f}
$$

since $f\log(q^2/f)=O(q^2)$, with the empty product interpreted as one. The Jacobian and the two ordered-sector estimates from Window supply on each such pair the factor $(r_{ab}+\epsilon)^2(r_{ab}+b^L)^8$ in addition to polynomial factors in L and the periodic exponential. Both $\epsilon$ and $b^L$ are $o(\tau)$ by the three bounds on $P$. Thus even after division by $r_{ab}^6$ the residual factor is uniformly bounded.

For a near pair the individual normal radius is at most $C\epsilon^2/(r_{ab}+\epsilon)$ by the coarse estimate and $`\|Y\|\le\epsilon`$. Combining six real normal coordinates, the Jacobian and the two ordered sectors yields the bound

$$
 C\epsilon^{12}\frac{(r_{ab}+b^L)^8}{(r_{ab}+\epsilon)^4}
 \le C(\epsilon^{12}\tau^4+\epsilon^8 b^{8L})
 \le C\beta^{-3} B^3 .
$$

Indeed $q^{36}\tau^4=q^{-4}$ and $q^{24}\beta^{1-8\alpha}\le1$. The full determinant perturbation remains $o(1)$ in logarithm because $q^2 Lb^{-L}\epsilon=O(q^5 B^{5/4}\beta^{\alpha-1/4})=o(1)$. All growing-size estimates hold uniformly for larger $\beta$ by exponential decay in $B$ against fixed powers of $B$.

## 5. Matching normalization in the lower bound

Let $Q=\mathrm{vol}(U(q)/U(1)^q)/\mathrm{vol}(U(q))^4$ in the same Frobenius metric. With $`Z_*`$ as in Window §5 the preceding upper bound on the cutoff event with $D(\mu)\ge d$ is

```math
 Q Z_*\exp[-Lq^2 d+Cq^2\log B].
```

The phase integrals cost at most $(2\pi)^{4q}$ and the orientation integral gives precisely the numerator in $Q$. The estimates only use pairs labelled far or near after fixing the phases.

For the comparison list in Window §5 diagonalize the first door in the very same quotient metric. Its orientation Jacobian is $`\prod_{a<b}|e^{ix_{a1}}-e^{ix_{b1}}|^2`$, by the same tangent computation for a single door. Use labeled, disjoint phase boxes of width $c/(qL)$, so there is no permutation ambiguity on these boxes. The product is at least $c_1^{q^2} q^q$ because the exact grid has squared Vandermonde $q^q$ by orthogonality of the Fourier matrix, and perturbing the angles changes each chord by at most a small fixed fraction. There is no additional loss of order $q^2\log q$.

For each remaining door in this common frame use $V_i=\exp(iK_i)\mathrm{diag}(\exp(ix_{ai}))$ with $K_i$ zero-diagonal Hermitian. Let all real and imaginary upper entries range over intervals of length $c/\sqrt\beta$ centered at zero. Their combined Frobenius norm is $O(q/\sqrt\beta)$. These coordinates are injective in the indicated small box and the volume Jacobian is at least $c_2^{q^2}$. Indeed after right multiplication by the inverse target diagonal, the map is $(K,\xi)\mapsto e^{iK}e^{i\mathrm{diag}\xi}$ where $\xi$ varies in the centered angle box. Its derivative at zero is the isometry $i(K+\mathrm{diag}\xi)$ in Frobenius coordinates. Uniformly on the convex box the derivative differs from this by $o(1)$ in operator norm by the exponential series. Integrating along chords proves injectivity and the singular-value lower bound. Passing from real and imaginary entries to Frobenius coordinates only contributes constant factors per entry.

This tube has $\beta S=O(q^2)$, and $Q$ is exactly the orientation and Haar normalization occurring in the upper bound. For the lower determinant bound replace the coarse inverse estimate $Cq$ of Window by $C/d_{ab}$ on each sector. The resulting lower factor per ordered pair is at least $(c_3 |e^{ix_{a1}}-e^{ix_{b1}}|)^C$. Its product costs at most $\exp[Cq^2]$ in the reciprocal by the same Vandermonde estimate. The angle boxes cost $\exp[-O(q\log(qL))]$ in volume, absorbed in $\exp[-O(q^2\log B)]$. Thus

```math
 Z\ge Q Z_* \exp[-L q^2 T_\ell-Cq^2\log B].
```

The elementary volume bounds of Window give $|\log Q|\le C q^2\log q$, since the torus fibers have volume $(2\pi)^q$. Thus a sufficiently large cutoff constant makes the discarded relative tail at most $\exp[-q^2 B]$. Dividing the cutoff integrals cancels $Q$ exactly. Take $d=T_\ell+C'\log(B)/B$ and apply the Fourier and readout arguments of Window §6. This proves the claim.

The sufficient power 96 is large and has no claim to optimality. At the boundary $\alpha=1/8$ the elementary estimate in Window remains available. No polynomial-penalty statement at that endpoint is inferred here.
