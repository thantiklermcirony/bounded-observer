[All studies](../../ORDER.md) · [Original source](../../collection/Initial-Data/Reach.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can ordinary matter supply the missing variations?

[Chapter guide](README.md) · [Previous gravity comparison](../Inside-Experiment/Sideways.md)

Four interpenetrating streams of freely falling massive matter can agree on **the complete initial stress tensor everywhere on a patch**, agree on every individual stream at a selected event, yet differ freely in how all six spatial stresses start to change there. The source satisfies the strict dominant energy inequality. An observer who reads the total stress at one instant has lost information about its future.

This note proves the matter statement, separates it from a condition on the gravitational evolution, and verifies the condition in analytic Einstein gravity. It also identifies exactly which curvature tensors can occur at a point in that four-stream example. All results are local, before caustics.

## 1. Which stresses can four streams supply?

Use signature $(-,+,+,+)$ and light speed one. A stream with positive proper rest density $\mu_a$ and future unit four-velocity $U_a$ contributes $b_a b_a^T$ to the **contravariant** stress in a coordinate basis, where $b_a=\sqrt{\mu_a}U_a$. The superscript $T$ denotes the matrix transpose. Let $B$ have the four $b_a$ as columns. Independent future timelike columns give
$$
 T=BB^T,\qquad T(\xi,\xi)>0\quad\text{for every nonzero covector }\xi,
 \qquad g_{\alpha\beta}T^{\alpha\beta}<0. \tag{1}
$$
Every nonzero future causal $w$ gives a future **timelike** energy current $-T^{\alpha\beta}w_\beta$ because it is a sum of future timelike vectors with strictly positive coefficients. Each individual stream is pressureless in its own frame. The collection can have anisotropic stress.

Conversely every stress satisfying the two inequalities in (1) has this representation. Factor the positive matrix as $LL^T$. Orthogonally diagonalize $L^TgL$ and in that eigenbasis multiply by a normalized Hadamard matrix

```math
 H=\frac12\begin{pmatrix}
 1&1&1&1\\1&-1&1&-1\\1&1&-1&-1\\1&-1&-1&1
 \end{pmatrix}.
```

Each resulting column of the transformed $L$ has squared Lorentz norm $\mathrm{tr}(L^TgL)/4<0$. Flip column signs as needed to make them future directed. All operations act on the stream labels and preserve $LL^T$. Four streams are necessary for rank four in this representation. To factor an analytic stress field near a point, use a local analytic Cholesky factor and apply the **constant** orthogonal change found at the point. Strict timelikeness and time orientation persist after shrinking the patch. This avoids any regularity requirement on the eigenvectors as fields.

## 2. How to change all six stress rates invisibly on the slice

Use Gaussian normal coordinates $g=-dt^2+h_{ij}dx^i dx^j$, with $h_{ij}=\delta_{ij}$ at the selected event $p$. Write $b_a=\sqrt{w_a}(1,v_a)$, where $w_a=(b_a^0)^2>0$ and $|v_a|<1$ at $p$. For a family of velocities use the moments
$$
 T^{00}=\sum_a w_a,\quad T^{0i}=\sum_a w_av_a^i,\quad
 T^{ij}=\sum_a w_av_a^iv_a^j,\quad
 M^{ijk}=\sum_a w_av_a^iv_a^jv_a^k .
$$

Replace $B$ on the initial slice by $B O(x)$ for a small orthogonal matrix field equal to the identity at $p$. This preserves $T$ exactly on the slice, and all individual stream values at $p$. The replacement changes densities and velocities away from the event. It describes alternative initial preparations, with no physical rotation or interaction between streams at a later time.

For one pair $a,b$ take the infinitesimal changes $b_a'=b_b,\ b_b'=-b_a$ with derivative in a rotation angle $\theta$. Put $d=v_a-v_b$. The derivative of the cubic moment at angle zero is

```math
 \frac{dM}{d\theta}=-\sqrt{w_aw_b}\,d^{\otimes 3}. \tag{2}
```

Indeed the weight derivatives are $\pm2\sqrt{w_aw_b}$ and the velocity derivatives are $`-\sqrt{w_b/w_a}\,d`$ and $`-\sqrt{w_a/w_b}\,d`$. Contract with any covector three times. With $`A,B_*`$ its evaluations on $v_a,v_b$, the scalar identity is

```math
 2(A^3-B_*^3)-3(A-B_*)(A^2+B_*^2)=-(A-B_*)^3 .
```

Polarization gives (2). Since the actual angle is zero at $p$, its **spatial derivative** changes $\partial_k M^{ijk}$ there exactly by the contraction of (2) with $\partial_k\theta$. No approximation in the angle gradient is required.

For each stream impose independent conservation of its massive dust stress. Dropping its label, the equations in these coordinates read
$$
 \partial_t w+\partial_k(wv^k)=A_0,\qquad
 \partial_t(wv^i)+\partial_k(wv^kv^i)=A_i ,
$$
where the $A_\alpha$ are connection terms depending only on the stream values and the metric through first derivatives. For positive dust this conservation is equivalent to geodesic motion and rest mass conservation. Product differentiation gives
$$
 \partial_t(wv^iv^j)+\partial_k(wv^kv^iv^j)
 =v^i A_j+v^j A_i-v^iv^j A_0 .
$$
When the two preparations share $h,\partial_t h$ on the patch, their connection terms agree at $p$. Summing over streams and taking their difference gives

```math
 \Delta\partial_t T^{0\alpha}=0,\qquad
 \Delta\partial_t T^{ij}=\sqrt{w_aw_b}\,(d^k\partial_k\theta)\,d^i d^j . \tag{3}
```

The four velocities are affinely independent because the four columns of $B$ are independent. The six dyads of their edge differences span the six-dimensional symmetric spatial matrices. Apply an invertible linear change to send the three edges out of one vertex to the three basis vectors. Their squares give the diagonal entries, and the other three edge squares supply all the cross terms. This argument works in any observer frame.

Use one angle field per pair. Their product of rotations has derivative equal to the sum at $p$. Each gradient may be chosen independently, for example by angles linear in the local spatial coordinates vanishing at $p$. Formula (3) then realizes every spatial stress-rate difference, with positive streams on a sufficiently small patch. For smooth choices the angles can be cut off away from $p$. For the analytic construction below use a local patch without a cutoff. Six independent arbitrarily small changes already suffice for the rank argument.

## 3. Which property of gravity is needed?

Consider a differentiable point law $T=F(g,R)$, with $R$ the spacetime curvature tensor and no other field in the source map. At a point with normal $\partial_t$, write
$$
 C=(R_{ijkl},R_{0ijk}),\qquad E_{ij}=R_{0i0j},\qquad K_{ij}=\tfrac12\partial_t h_{ij}.
$$
The Gauss and Codazzi identities express $C$ through $h,K$ and their spatial derivatives. With the sign convention of positive spatial sectional curvature on a round sphere,

```math
 E_{ij}=-\partial_t K_{ij}+K_{ik}K^k{}_j .
```

**Substitution condition.** At a realized initial patch, allow the stress-preserving stream changes above to have local developments with the same $h,K,E$ on that patch. Equivalently for the argument, require only six pairs producing the independent rates in (3) with coincident geometry through the derivatives used below. This is a condition on the theory's permissible solutions. Matter conservation alone cannot enforce it. If the algebraic equation $F(g,C,E)=T$ locally determines $E$ uniquely on the chosen branch, it suffices that the substitutions admit developments on that branch sharing $h,K$. Additional hidden compatibility equations tying the stream gradients to geometry could prevent this.

In the comparison, $\partial_t C$ is fixed. This follows by differentiating Gauss and Codazzi. In particular the mixed components use spatial derivatives of $\partial_t K$, so equality of $E$ at one point alone would be too weak. With $h,K$ matched as fields, matching $E$ and its first spatial derivatives at $p$ suffices. Matching the total stress and its first spatial derivatives at $p$ is enough for (3), along with individual stream values there. The construction matches the total stress on an entire open patch to avoid introducing changes in spatial constraints. It requires no agreement outside the patch for this local argument.

Subtract the time derivatives of the point law at $p$ to obtain

```math
 D_E F\,[\Delta\partial_t E]=\Delta\partial_t T .
```

The six-dimensional domain can have image of dimension at most six. By (3) the image contains the entire six-dimensional spatial stress subspace. Consequently
$$
 \boxed{D_E F^{0\alpha}=0,\qquad D_E F^{ij}\text{ is invertible as a map on symmetric spatial matrices}.} \tag{4}
$$
There was no initial assumption that normal stress components ignore the normal accelerations. At this stage all mixed curvature components are still allowed in the readout. To apply (4) at a fixed curvature for many normals one needs the substitution condition on slices of the corresponding orientations. For an arbitrary law, extending a pointwise result to a whole open set also requires access to that set.

## 4. Exactly which curvature tensors are reached in the Einstein example?

Take $F=(G+\Lambda g)/\kappa$ with both indices raised, $\kappa>0$. Here $G$ is the Einstein tensor. **For every algebraic curvature tensor $`R_*`$ at a Lorentzian tangent space such that $`F(g,R_*)`$ satisfies (1), there is a local analytic Einstein solution with four independent positive streams realizing $`R_*`$ at an event.** Substitutions from §2 have local analytic developments on any of the analytic initial slices through the event. The inequalities are also necessary for these four independent streams. The region is open, convex and nonempty at fixed metric. Indeed $F$ is affine in curvature, and arbitrary values of its symmetric output are possible algebraically by choosing the Ricci part of the curvature. For instance choose a pure Ricci curvature with zero Weyl part to prescribe the Ricci tensor, then use the invertibility of trace reversal in four dimensions.

Here is a local construction.

1. Fix the desired normal as time axis and use an orthonormal basis at the origin. First construct an auxiliary analytic metric with curvature $`R_*`$ at the origin using
   $$
   \bar g_{\alpha\beta}=\eta_{\alpha\beta}
    -\tfrac13 (R_*)_{\alpha\mu\beta\nu}x^\mu x^\nu .
   $$
   Direct substitution in the curvature formula with zero first derivatives gives $`R_*`$ by the algebraic Bianchi identity. On a small spacelike patch through the origin take its $h,K$ and its field of normal components $E$. Compute the desired initial $T$ along this patch by $F$ on the auxiliary curvature. It obeys (1) nearby. Factor it into analytic dust streams as in §1. The auxiliary metric supplies initial data only.

2. In Gaussian coordinates solve the spatial Einstein equations for $\partial_t K$. The part of the covariant spatial Einstein tensor depending on $E$ is $`-E_{ij}+h_{ij}\mathrm{tr}_h E`$, an invertible linear map in three spatial dimensions. The normal equations depend on $h,K$ and spatial derivatives alone, so the initial constraints hold on the patch. Since all ten equations matched there and the spatial map is invertible, the evolved initial $E$ agrees with the auxiliary one. The [standard hypersurface equations](https://arxiv.org/abs/gr-qc/0703035) use conventions that may differ by the sign of $K$.

3. Introduce $\partial_k h_{ij}$ as variables with time derivatives $2\partial_k K_{ij}$. Evolve each stream by the two conservative equations in §2, solving for the time derivatives of $w,wv^i$. The resulting system is first order and solved for time derivatives with analytic coefficients for positive $h$ and positive $w$. The defining relation for the spatial derivatives of $h$ is preserved by construction. The [Cauchy–Kovalevskaya theorem](https://encyclopediaofmath.org/wiki/Cauchy-Kovalevskaya_theorem) gives a local analytic solution. Timelikeness and positivity persist by continuity.

4. The residual $Z=G+\Lambda g-\kappa T$ has $Z_{ij}=0$ and zero covariant divergence by the contracted Bianchi identity and stream conservation. Thus the four components $Z_{0\alpha}$ solve a homogeneous first-order linear system solved for their time derivatives, with zero initial data. Analytic uniqueness gives zero residual throughout a smaller neighborhood. Repeating this construction with the rotated streams leaves the initial $h,K,T,E$ unchanged and proves the substitution property in this example.

This establishes local analytic existence, with no claim of smooth stability in Gaussian coordinates, global evolution, or arbitrary macroscopic preparation. Single dust and exactly parallel radiation lie on lower-dimensional boundaries of this construction. A different gravity theory could restrict the reachable curvature set or the allowed matter substitutions. That possibility is what makes the gravitational implication conditional.

