[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Sky/Light.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What local timing leaves open about light and matter

**[D] Conditional continuation of the [local calculation](Local.md)**  
[Algebra in Lean](../../collection/Clock-Sky/Shell.lean) · [Independent tests](../../collection/Clock-Sky/shell.py) · [Output](../../collection/Clock-Sky/shell.txt)

## 1. The remaining matter equation

In the preceding argument put the rod momenta to zero at the test point, choose $2\nabla_iP^{ij}=j^j$ and take the small rod-gradient limit. The reference flux tends to zero. Since the gravitational bracket is now $-2\beta\nabla_iP^{ij}$, the additional probe must obey $J=\beta j$.

For a shift-invariant scalar Hamiltonian $U(q,Y)$ this gives

$$U_q U_Y=\beta q.$$

For a source-free vector field with $x=D^2/2,\ y=B^2/2,\ z=D\cdot B$, the result is

$$U_D\times U_B=\beta D\times B,\qquad
\boxed{U_x U_y-U_z^2=\beta}.$$

The scalar identity applies first with nonzero gradient. The vector identity uses the nonparallel region and then continuity. If **all** matter terms including the references satisfy their corresponding flux law then the displayed full bracket equals the momentum constraint with smearing $\beta(N\nabla M-M\nabla N)$, modulo the Gauss constraint. Standard spatial covariance and gauge invariance supply the remaining spatial and gauge brackets. This is a sufficiency statement at the classical constraint level. The earlier necessity proof did not classify every possible reference action.

**Scalar freedom.** For regular velocity $v=U_q$ and a Legendre transform $\mathcal L=qv-U$, one has $v\mathcal L_Y+\beta\mathcal L_v=0$. Locally away from stationary characteristics the solution is an arbitrary function of $v^2/2-\beta Y$. Many nonlinear laws survive. For example at $\beta=1$ the Hamiltonian $\sqrt{(1+q^2)(1+2Y)}-1$ obeys the scalar equation. A choice of potential, shift breaking, spin or particle content requires additional hypotheses.

## 2. [F] Closure by itself forces Maxwell

Normalize $\beta=1$. At unit field scale the Born–Infeld Hamiltonian
$$U=\sqrt{(1+2x)(1+2y)-z^2}-1$$
satisfies the vector identity exactly. The [formal check](../../collection/Clock-Sky/Shell.lean) verifies the derivative product given the positive radicand relation. See [Mezincescu, Russo and Townsend](https://arxiv.org/abs/2311.04278) for Hamiltonian nonlinear electrodynamics. Agreement of the two polarizations can still leave a speed which depends on the background.

## 3. A sufficient extra test on a full open set

Suppose the electric Hessian $A=U_{DD}$ is positive definite. Write the mixed and magnetic blocks as $C=U_{DB}$ and $B_0=U_{BB}$. Freeze a background in an orthonormal frame with unit lapse and zero shift. Test the probe principal symbol on the physical transverse plane perpendicular to a wave direction. Holding the background fixed is an additional test of the local constitutive law. It is not a derivation of all modes of the coupled gravitational system.

Let $J$ denote a quarter-turn in that plane. Project the Hessian blocks onto the plane and write

```math
L=\begin{pmatrix}0&J\\-J&0\end{pmatrix}
\begin{pmatrix}A&C\\C^T&B_0\end{pmatrix}.
```

This follows by linearizing the two curl equations. Require a complete set of modes travelling at the same speed as the weak rods in **both** directions, so $L^2=\beta I$. A frequency repeated algebraically without a complete set of eigenvectors would be insufficient.

**Algebra.** The first block matrix squares to identity. Multiplication gives $A J C^T=C J A$ and $A J B_0-C J C=\beta J$. In the plane diagonalize $A=\mathrm{diag}(a,b)$ with $a,b>0$. The first equation sets the off-diagonal entries of $C$ to zero and fixes $C_{11}/a=C_{22}/b$. Thus $C=\lambda A$. The second gives

$$B_0-\lambda^2A=\frac{\beta}{\det A}A$$

on that plane. Now choose the three coordinate planes of an eigenbasis of the full $A$. The paired relations have the same $\lambda$ on overlapping axes. They force both other blocks diagonal in that basis. For example $`(B_0)_{11}-\lambda^2 a_1`$ must equal both $\beta/a_2$ and $\beta/a_3$. Hence $a_2=a_3$. Cycling the argument gives $A=aI,\ C=cI,\ B_0=bI$ with $ab-c^2=\beta$. The three directions are background-dependent. Three arbitrary directions at one background are not claimed to suffice.

**Integrability.** On a connected open set of the six field components, mixed partial derivatives force $a,b,c$ to be constants. For example for any $j$ choose $i\ne j$. Differentiating $U_{D_iD_i}$ in $D_j$ or $B_j$ differentiates a vanishing off-diagonal entry in $D_i$ by symmetry. Repeat for $b,c$. Rotational invariance excludes fixed linear field terms. Therefore
$$U=\tfrac12 aD^2+cD\cdot B+\tfrac12 bB^2+\text{constant},\qquad ab-c^2=\beta.$$
A constant displacement shift $D\mapsto D+(c/a)B$ and a normalization give Maxwell form on a source-free local patch. Boundaries, charges and global topological terms require separate treatment. The cone test leaves the normalization and a possible constant shift free.

## 4. Numerical attempts to break it

* The [periodic slice](../../collection/Clock-Sky/shell.py) chooses flat spatial metric, variable momenta, a scalar winding gradient, three winding rods and a fourth field whose momentum solves the scalar constraint. The lapse pair is $\sin x$ and $1$. With periodic boundary conditions the mean bracket computed directly from the differentiated variations agrees with the integrated flux form on 64, 128 and 256 points. This is a one-coordinate example on a three-dimensional slice.
* The quadratic gravity and nonlinear scalar cases gave zero to tolerance. Adding $`0.8\,Q^2`$ to the gravitational term, where $`Q=\mathrm{tr}\,P^2-p^2/2`$, gave **0.0005453**. Adding $0.6(q-0.7)^2$ to a canonical scalar gave **−0.09**. Both changes were accompanied by re-solving the initial constraints. These scales are illustrative. The scalar counterexample is one particular attempted extension, not an exclusion of every additional field.
* The code compares a Born–Infeld Hessian to finite differences on 160 backgrounds and checks the linear screens on 480 orientations with three fixed directions for each quadratic example. In a pure displacement field of magnitude $d$ the nonlinear example has speed 1 parallel to the field and $1/\sqrt{1+d^2}$ perpendicular to it in field-scale units. At $d=0.5$ the transverse speed is 0.894427. These are classical model outputs. No optical experiment was run.

**What would change the conclusion?** Reject the screen assumption if a validated probe has a different linear characteristic speed after accounting for its background, dispersion and effective interactions. Exact equality on an open field set is a strong premise. The calculation neither derives the set of particles nor implies that measured quantum electrodynamics behaves as a classical linear vacuum at every field strength.
