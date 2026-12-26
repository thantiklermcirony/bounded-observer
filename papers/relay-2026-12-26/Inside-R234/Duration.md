# What changes when the detector takes time?

**Daniel John Murray · The Bounded Observer · R234 · Analytical extension**

[Guide](README.md) · [Spatial theorem](Resolution.md) · [Two-clock countermodel](Mode.md)

An instantaneous energy measurement is a strong idealization. If a device averages over both space and time, the geometry can hide a second time derivative by shifting one derivative onto the device. This changes the classification. Conservation supplies a separate check.

## A spacetime version of the theorem

Fix a local slicing by a time coordinate $t$ whose gradient is timelike throughout the tube, and use its future unit normal $n_g$ at each point. Use exactly the same natural scalar response, trial domain and regularity hypotheses as in [the spatial theorem](Resolution.md). For this version ask only about spacetime totals

```math
 J_g(w)=\int w(t,x)\sqrt{|\det g|}\, E(g,(t,x),n_g)\,dt\,d^d x .
```

Let windows be nonnegative smooth functions of compact support inside the patch, with height and full first-derivative norm at most one. Demand R for these totals on every local tube and every such slicing. The gain version uses the same substitution. The integrals can be read as time-weighted energy totals. No division by a shrinking duration or volume is allowed. The bound permits small features at low contrast. It applies to the **joint** response, placing no requirement that the spatial and temporal weights factor.

**Result.** In either regularity version the complete class is

$$
 E=aG(u,u)+c R_g+b .
$$

In two spacetime dimensions $G=0$. There the scalar-curvature and constant terms remain.

**Proof.** The polynomial argument in sections 3 and 4 of the spatial theorem runs with all $d+1$ variables integrated. Use any nonzero phase covector. Repeat the prescribed polynomial patch periodically in every coordinate, including time. The leading contribution on its selected cells remains of size $N$ and the window contrast remains $1/N$. The fraction of the tube occupied by selected cells tends to a positive constant. The gain argument of section 7 also runs with the nonzero phase now varying anywhere in the tube. Thus the natural scalar is affine in curvature as before. In an adapted orthonormal frame put $P=\sum_iR_{0i0i}$ and $`S=\sum_{i<j}R_{ijij}`$. Now

$$
 AP+BS+b=-(A+B)G_{00}-(A/2)R_g+b .
$$

The time pulse of section 5 occupies vanishing spacetime volume, and indeed both contractions satisfy the gain bound. In fixed coordinates the normal is algebraic in $g$ for the chosen slicing. Write all curvature contributions as a sum of a smooth function of first derivatives and values, plus terms linear in second derivatives with smooth metric coefficients. Integrate by parts in **any** coordinate once, using the full derivative bound on the window. This proves the converse.

## Can actual histories remove the extra coefficient?

Assume material matching on an open set of normals as in section 2 of the spatial argument, so

$$
 T=aG+(cR_g+b)g .
$$

If the material tensor is covariantly conserved, metric compatibility and the contracted Bianchi identity give

```math
 0=\nabla^a T_{ab}=c\,\partial_b R_g .
```

One admitted event with a nonzero scalar-curvature gradient forces the universal $c$ to vanish. A varying material trace in any history suffices, since the above tensor equation makes the trace affine in $R_g$. If every admitted component has constant scalar curvature, the extra term is indistinguishable from a component-dependent constant there. Even in that case the off-shell response may still contain $c$. With no conservation condition, $E=R_g$ is a direct witness to the additional freedom. It satisfies spacetime stability and fails the spatial pulse test.

This is why agreement on a single constant-curvature model, even at arbitrary precision, cannot fix the coefficient. One must either resolve the cut, or account for how energy flows across regions of varying curvature, or supply another physical input.

## A comparison with the extra mode

The [quadratic model](Mode.md) has in the flat homogeneous setting $H=\dot a_{\rm scale}/a_{\rm scale}$, $r=-R_g/108$, and

$$
 \rho=3(1+r)H^2+3H\dot r-27r^2 .
$$

It uses one more geometric datum at the instant. At $H=1,r=0$ changing $\dot r$ by $1/6$ changes $\rho$ by $1/2$. The two solutions in that paper differ in their later evolution. This is a direct failure of the proposed local two-derivative form on those solutions. It does **not** show that these two histories are close on an entire tube.

There is a direct off-shell test for the same action, beyond the classification. Take the periodic metric of [the ripple calculation](Ripples.md) with spatial curvature factor $q=-a_N''/a_N$, and $s=1-R_g/108=1+q/54$. The $00$ component required by the equation in the clock paper is

$$
 E_N=s q-27(s-1)^2-\Delta_h s=q+q^2/108-\Delta_h s.
$$

Here $\Delta_h$ is the spatial Laplace–Beltrami operator with flat sign $\sum_i\partial_i^2$ and the fields are time independent. For a complete periodic spatial average the Laplacian integrates to zero exactly. A smooth compact time weight of unit integral leaves the same value. For local windows two spatial integrations by parts in the self-adjoint expression give $`\int (s-1)\Delta_h w\,dV_h`$, tending to zero for a fixed smooth window since $s-1$ oscillates with zero limiting mean and $\Delta_h w$ converges uniformly. The linear term has zero limiting mean too. The resulting mean shift for unit time weight and one normalized spatial period tends to

$$
 \lambda^2/216=1/864\quad(\lambda=1/2).
$$

This happens even for smooth fixed windows and finite time weighting. The branch $s>0$ is respected. These trial metrics need not be realizable by the dust and radiation in the clock comparison. The local required stress contains large sign-changing derivative terms. This computation tests the stability premise, independently of the two-solution test.

The unresolved physical question is why all material clocks and admissible gravitational degrees of freedom should admit this compression with **first** derivatives as their error budget. An additional scalar with a measurable rate of change is a precise alternative. In that theory a richer record could be the right one.
