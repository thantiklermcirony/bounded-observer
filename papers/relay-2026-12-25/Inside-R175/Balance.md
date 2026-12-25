# When a clock misses a current, can a box catch it?

**R175 · Joining the mechanical and gravitational comparisons** · [Guide](README.md) · [Exact checks](feedback.py) · [Output](feedback.txt)

A clock can fail to distinguish a circulating current from zero. A mechanical experiment can also miss some currents. Under the following conditions, the two tests together remove both ambiguities. In particular the spatial response calibrated by the box must agree, up to its conversion of time and energy units, with the metric in the gravitational constraint.

## 1. The extra physical identification

Use the smooth local rule of [One §§1–4](One.md). It has already forced the form
$$
 f=-\gamma Q(u)-\tfrac12 b(\phi)\mathrm{tr}u + m(\phi,q,k;h),\quad
 Q(u)=\mathrm{tr}(u^2)-\tfrac12(\mathrm{tr}u)^2.
$$
The sign of $\gamma$ and the rule $N$ are unknown. In an orthonormal frame put
$$
 P_i=q\cdot k_i,\qquad R_i=m_q\cdot m_{k_i},\qquad
 J_i=R_i-\gamma P_i+db\cdot k_i .
$$
Here $R_i$ denotes a material flux factor and $P_i$ the negative of the usual local translation momentum density for our positive-gradient convention. The two matching minus signs will cancel.

Assume a local translation experiment in a homogeneous frozen metric reads the **same** canonical field and momentum convention, with physical Hamiltonian density $H_{\rm exp}=\alpha m+V(\phi)$ for a constant nonzero conversion $\alpha$. This may be a controlled limiting comparison. It is a substantial hypothesis. It excludes arbitrary improvement terms in the device's energy density that change its spatial moment. Nothing about the local initial-value lemma alone identifies the experimental Hamiltonian or realizes this limit.

For compact preparations in that experiment require
$$
 \int \left(\alpha^2 R-K P\right)=0,                             \tag{1}
$$
with one measured positive definite symmetric map $K$ from covectors to vectors. Allow arbitrary compact variations of $q$ and $\phi$ at the reached values. Variations supported in interior plateaus suffice if collars are needed. All other supports, controllers, recoil, boundary flux and gradients must be accounted for. This is an integrated measurement, including in the case of a Hamiltonian asymmetric in $q$.

One route to (1) is the R174 reassembly test. Identical stores which can be reversibly merged with exchange and point-reflection symmetry meet at the midpoint. Redistributing pairs through their common midpoint brings any finite set to its arithmetic mean. Equivalent configurations have equal means if a restored marker cannot move at zero momentum. A reversed companion and local conversion into equal energy stores can calibrate that mean, provided complete endpoint resets and conversion are available. A direct paired route can do the same. On disjoint holds use one reference $F$ with derivative $K$ at momentum $a$. Compare
$$
 G(t)+F(a)+H(t)=0,\qquad G(s)+F(a+(t-s)p)+H(t)=0.
$$
Here $G,H$ are packet responses, with $H$ a compensator. Their difference forces $G'(s)=Kp$. Given $G(0)=0$, replacement of $G(1)$ by the test packet gives its response $Kp$. The physical energy dipole rate is the integral of $-\alpha^2 R$ by Hamilton's equations. Thus (1) is a testable consequence of that protocol. A material law permitting no such route would still need another justification for (1).

## 2. What the mechanical reading leaves undetermined

Vary $q$ in (1) to make the integrand independent of $q$ pointwise. In these coordinates $L=K/\alpha^2$ is necessarily a scalar $\delta I$. To see this, $\partial R/\partial q_A=L k^A$. Rotating the background gradients rotates the left side since the material law is spatially covariant. On an open set this forces $L$ to commute with all small rotations, hence all rotations. The commutant on real three-vectors is scalar. Thus $\delta>0$. This step uses no isotropic spectrum on a fixed gradient background.

For each spatial component of $R-\delta P$, variation of $\phi$ forces the Euler derivative to vanish. Its coefficients of the scalar Hessians say that second gradient derivatives are antisymmetric in their spatial derivative slots. Commuting higher partial derivatives gives alternation in every pair of those slots, so fourth derivatives vanish in three dimensions. Each component is therefore at most cubic in gradients on an open chart. Under proper rotations the constant and cubic terms would require a fixed spatial vector, since three alternating slots contract with the volume symbol. The linear map is scalar for each field, and two alternating slots allow a cross product. It follows that

```math
 R_i=\delta P_i+d_A(\phi)\,k_i^A+C_i,\quad
 C=\tfrac12\sum_{A,B}\Omega_{AB}(\phi)\,k^A\times k^B ,
```

with a summed label $A$ in the linear term. Here $d_A$ denotes a coefficient, not a differential operator. The ambiguity is real. For example constant coefficients multiplying a gradient or a cross product of two gradients integrate to zero on compact data.

**The Hamiltonian excludes the quadratic ambiguity.** Use [Curl §2](Curl.md) with $\gamma$ there replaced by $\delta$, and $\beta$ there by $-d$. Only independence of $q,k$ of those coefficients is used in those derivative identities. At fixed $\phi$ define $X_i=m_{k_i}\cdot\partial_q+m_q\cdot\partial_{k_i}$. Symmetry of the Hessian of $m$ and rotation invariance give $X_i C_j=X_j C_i$. But for distinct cyclic $i,j,l$ their difference is $-2\Omega(m_q,k_l)$ with the displayed cross convention. Thus $\Omega(m_q,k_l)=0$ throughout the patch. Differentiate by $X_i$ with $i\ne l$. Since $X_i m_q=\delta k_i$ and $X_i k_l=0$, we obtain $\delta\Omega(k_i,k_l)=0$. Positivity gives $C=0$. No invertible kinetic matrix or time reversal was required.

## 3. What the gravitational reading adds

Now $J=\sum_A z_A k^A$ with $z_A=(\delta-\gamma)q_A+d_A+b_{,A}$. For a nonzero smooth local lapse the coefficient of a scalar Hessian $n\otimes n$ in $\mathrm{div}(N^2J)$ must vanish. For a nonzero $n$ perpendicular to $J$ the derivative of the weight drops out. What remains is
$$
 0=N^2 z_A |n|^2 .
$$
Hence all $z_A=0$. Independent momentum variation (even two distinct values for one label at fixed field values) gives
$$
 \boxed{\gamma=\delta>0,\quad d_A=-b_{,A},\quad J=0,\quad
        K=\alpha^2\gamma h^{-1}.}
$$

We obtain both the sign and the relative calibration. This does not determine the dimensional coupling separately from $\alpha$. The result needs neither a known lapse law within the stated local class nor an assumption that the unmeasured response at zero momentum vanishes. If $k=0$ is accessible, there is a shortcut after obtaining the split. Set $k=0$ at the mark so $J=0$. The Hessian test still forces $z_A=0$ there for **any** smooth nonzero lapse, and $z_A$ is independent of $k$. See [Match.lean](Match.lean) for the derivative and two-value algebra.

## 4. A calculated failure on an actual compact profile

Use the oriented model of [Freedom §8](Freedom.md) with $\lambda=\gamma=1$, on the frozen flat comparison patch. Let $q=0$ identically. In a box choose $\phi^0=z+z^2/2$ and $\phi^2=y$, extending both by smooth compact cutoffs outside. In the interior let $\phi^1$ be a nonnegative compact bump of integral one with $|z|<1/4$. Take the cutoffs constant wherever this bump or its derivatives are nonzero. Put $w=1/(1+(1+z)^2)$. Then

```math
 J=w\,\nabla\phi^1\times e_y,\quad
 \int J_x=-\int w\,\partial_z\phi^1=\int w'\phi^1<0,\quad
 \int N^2 J=0 \quad (N^2=1/w\text{ on the support}).
```

At zero momentum and $\alpha=1$ the **physical energy dipole rate** has the opposite sign to $\int J_x$. Its magnitude is bounded below by $640/1681$ and above by $384/625$ from the values of $-w'$ at $z=1/4,-1/4$. The three-field model has degenerate momentum dependence. No positive universal energy store or physical realization is assumed. This is a test of (1) if the candidate were proposed for such a device. The [replay](feedback.py) checks the two integrals independently with a normalized piecewise polynomial bump and exact endpoint bounds.

Nothing here asserts that a frozen metric and a fully active local gravitational constraint can be imposed simultaneously on arbitrary data. The connection depends precisely on using the same law in a controlled experiment where backreaction and boundaries have been characterized. Establishing that limit for a dynamical apparatus remains open.
