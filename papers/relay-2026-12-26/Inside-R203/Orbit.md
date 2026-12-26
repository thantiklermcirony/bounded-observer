# A single change of motion can rule out a whole family of distortions

**Daniel John Murray · The Bounded Observer · R203 · 26 December 2026**

[Guide](README.md) · [How a threshold can be identified](Local.md) · [False thresholds](Labels.md) · [Formal limit arguments](Repeat.lean) · [Calculations](orbit.py)

Consider a reaction threshold built from several particles with different preferred directions. Could a distortion of one particle law cancel that of the others? In the family below, invariance of the **whole threshold** under even one nonzero reciprocal dilation excludes every directional exponent. We need no prior alignment between that dilation and the candidate velocity coordinates. A transverse shift of the momentum origin is a real exception.

## 1 · Specify the candidate

Use the R200 family as a hypothesis. Its earlier motivation was comparison of velocity records preserving elastic collision data. The candidate supplies a common velocity ball and coordinates with pairing $[U,p]=U^0 E-\mathbf U\cdot k$ for $p=(E,k)$. This is additional structure. [Cone](Cone.md) asks a separate question about the geometry of translations.

Let the constituent energies be real analytic on all momentum space with positive definite Hessians and gradient images the full open unit ball. Suppose their separated minimum at fixed total momentum is the threshold graph $`\Gamma=\{(B(k),k)\}`$. For a finite nonempty list take the following support on $U=\gamma(1,v)$ with $\gamma=(1-|v|^2)^{-1/2}$,

$$
 H(U)=\inf_k [U,(B(k),k)]
     =[U,A]+\sum_i c_i h_{b_i}([U,N_i]),\qquad
 N_i=(1,n_i),\quad |n_i|=1,\quad c_i>0 ,
$$

```math
 h_b(q)=\begin{cases}q^b/(1-b),&-1<b<1,\\ q(1-\log q),&b=1.\end{cases}
```

Each constituent has its own offset $A_i$, $A=\sum_i A_i$, and its own displayed nonlinear term. For the interior alternatives see also [Gibbons, Gomis and Pope](https://arxiv.org/pdf/0707.2174#page=3). Infima add because momenta can be chosen independently in the support problem. The minimum defining $B$ exists by coercivity, using the finitely many supporting planes at signed half-speed coordinate velocities for each constituent. All gradients coincide at the minimum. The derivative of the sum of momenta with respect to that common velocity is the sum of inverse Hessians, positive definite. Thus $B$ is real analytic, strictly convex with positive Hessian and has the same full velocity ball. Binding or constrained momenta would change the problem.

## 2 · Obtain the symmetry in either of two ways

Use one linear transformation $L$ on four-momenta conjugate to $\mathrm{diag}(e^\tau,e^{-\tau},1,1)$ for $\tau>0$. Such transformations act on spectral labels by the translation identity in [Cone §2](Cone.md).

* **Intrinsic support.** Suppose a translation-invariant sector has a spectral support whose lower component is the graph in question and is identified invariantly, for instance the support is exactly the whole closed epigraph. If its projection and its modular translate differ in norm by less than one for this single step, [Labels §4](Labels.md) gives invariance of the support and hence of the graph. A graph alone as support also suffices. An unspecified interior feature of a larger support does not.
* **Embedded opening.** Alternatively use the response hypotheses in [Local §5](Local.md) on a nonempty open part of $\Gamma$ with $p_i,p_j>0$. They rule out transversality of the infinitesimal boost field there. Evaluating the derivative of $E-B(k)$ along that linear field on the graph gives a real analytic function of $k$. It vanishes on an open set and hence everywhere. The entire flow preserves the graph by tangency. Indeed membership times for any initial graph point are open by local uniqueness for the tangent flow and closed by continuity and closedness of the graph. This supplies every step. This route needs the global analytic candidate even though the opening is tested locally.

From either route assume $L\Gamma=\Gamma$. The two connected components of the complement are distinguished by convexity. The strict epigraph is convex, and the strict hypograph is nonconvex by strict convexity of $B$. Thus $L$ preserves the closed epigraph. Its recession cone consists of the increments $(d,k')$ with $d\ge|k'|$. Necessity follows by differentiating the recession inequality at each point and taking the supremum over velocities. Sufficiency follows by integrating the gradient. Hence $L$ preserves this cone in the candidate coordinates.

This forces $L$ to be Lorentz. Indeed $[Lp,Lp]$ vanishes for $p=(1,n)$ and every unit $n$. Testing both signs removes all time-space cross terms. Testing coordinate axes and their pairwise normalized sums makes the spatial form a scalar multiple of the identity. The time coefficient is positive and $\det L=1$ fixes it to one. Identify vectors and duals using the pairing. The expanding and contracting eigenvectors are null, can be chosen future directed, and span a Lorentz plane. The fixed plane is its orthogonal complement. Pick a future unit $e_0$ and unit spacelike $e_1$ in the first plane so $L$ advances

$$
 U(r)=e_0\cosh r+e_1\sinh r
$$

by $\tau$. There is no assumption that $e_0$ is the original laboratory rest frame. Preservation of the epigraph and the pairing gives $H(LU)=H(U)$.

## 3 · Positive terms cannot cancel on this orbit

Evaluate at $r=n\tau$ for nonnegative integers $n$. We know $H(U(r))=H(U(-r))=H(e_0)$. For each constituent

$$
 q_i(r)=a_i e^r+d_i e^{-r},\qquad
 a_i=[e_0+e_1,N_i]/2,\quad d_i=[e_0-e_1,N_i]/2 .
$$

The coefficients are nonnegative with positive sum. Consider the symmetric sum $H(U(r))+H(U(-r))$.

1. Divide by $r e^r$ and let $n\to\infty$. The affine term disappears. For $|b|<1$ even a decaying null pairing raised to a negative power grows at most as a constant times $e^{|b|r}$. Each logarithmic endpoint contributes $-c_i(a_i+d_i)$. For a vanishing exponential coefficient the corresponding decaying term contributes zero. The finite sum has limit zero only if there are no endpoints.
2. Divide the original symmetric sum by $e^r$. Only $[e_0,A]$ survives. It must vanish, eliminating the entire affine term in the symmetric sum.
3. Subtract the constant contributions with $b_i=0$. Every remaining term is strictly positive. If $b_i>0$, at least one end grows without bound. If $b_i<0$ and $a_i d_i=0$, one end also grows without bound. Neither behavior fits a constant sum of positive terms. All remaining negative exponents have $a_i d_i>0$, so their terms tend to zero at both ends. A constant positive sum cannot vanish in the limit. No terms remain.

Thus $b_i=0$ for **each** particle, even when the directions differ. The unsymmetrized reading at $r=\tau$ forces $[e_1,A]=0$. A single discrete step suffices because exact global invariance gives all integer iterates. A finite experimental range does not guarantee these identities. [Repeat.endpoint and Repeat.residue](Repeat.lean) prove the finite-sum limit inferences given the displayed component limits and growth alternatives.

## 4 · Exactly what survives

Recovering the support planes at each velocity now gives

$$
 E_i(p)=A_i^0+\sqrt{c_i^2+|p-\mathbf A_i|^2}.
$$

For example maximize $v\cdot(p-\mathbf A_i)+c_i\sqrt{1-|v|^2}$ on the velocity ball. The aggregate offset lies in the fixed plane. If the whole graph also lies in the candidate future cone, large momenta along each ray give $A^0\ge|\mathbf A|$, incompatible with a nonzero vector in that spacelike plane. This forces the **sum** to vanish. Individual future-cone positivity would similarly make each offset future directed and then force them all to vanish. The individual masses are undetermined.

The family restriction is substantial. Outside it consider $m,c>0$ and

$$
 E(p)=\sqrt{p_\parallel^2+\left(\sqrt{m^2+|p_\perp|^2}+c\right)^2}.
$$

It has every axial boost symmetry and satisfies future-cone positivity, yet its squared mass varies transversely. Put $D=\sqrt{m^2+|p_\perp|^2}+c$. Its second variation is $`(D\,\delta p_\parallel-p_\parallel\,\delta D)^2/E^3+(D/E)\delta^2D`$, strictly positive for a nonzero variation. Given any subluminal velocity, solve $p_\parallel/E=v_\parallel$ and $p_\perp/\sqrt{m^2+|p_\perp|^2}=v_\perp/\sqrt{1-v_\parallel^2}$. Thus even the full velocity ball and strict curvature cannot replace the family hypothesis. This is a kinematic example with no asserted local field realization.
