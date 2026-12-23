# A shear instability outside the matched histories

**R51 · Frozen material and field equations before any return from the lines**  
[Action](../Action.md) · [Three fields](../Beams.md) · [Numerical parameters](../capture.py) · [Check](check.py) · [Results](results.txt)

The explicit records can solve the field equations even if nearby histories behave badly. The short-wave problem here is a **growing shear mode**. In a frozen system without shear stiffness its growth rate is proportional to $|k|^{2/3}$. This gives no superluminal wave speed. It obstructs a uniform stability estimate for that system.

Positive shear stiffness removes the unbounded growth in the sector tested below. One must distinguish that result from decay. At the launch parameters a modulus of one eighth of the fluid enthalpy still leaves a bounded positive frozen rate. The calculation below identifies the relevant threshold and the limits of this diagnosis.

## 1. Which calculation is being made?

Use the conformal variables of [the action](../Action.md). Work in material coordinates $(s,Y)$, with spatial placement $\mathbf X(s,Y)$. Write $x=Y^1$ and a dot for $\partial_s$ at fixed label. Test perturbations
$$
 \mathbf X=(x,Y^2+u(s,x),Y^3+w_\perp(s,x)),\qquad
 \mathbf U=(u,w_\perp)^\top .
$$
Here $\mathbf U$ denotes transverse displacement, distinct from the four-velocity. The spatial determinant is exactly one. The fields depend only on $s,x$. Use the fixed expanding metric, the synchronized clock and no incoming internal waves. Derive the equations first and then freeze the coefficients at one point. In particular keep the effects of $\dot Q$ and the time derivatives of the background line momenta.

The test omits dynamical metric perturbations, transverse spatial dependence, reflected line data and arbitrary clock perturbations. At first order the proper rate of the clock is unchanged by a small velocity at rest. A perturbation of clock momentum on its linear branch has no transverse pressure gradient. The transverse displacement has zero divergence and the density has no first-order variation from this displacement. A normal mode of this frozen system need not be a mode of the varying cosmological solution.

Write $K=\sum_j K_j(\sigma)>0$ for the **total instantaneous line coefficient**, so $\dot Q=-K$. Sum the line boundary momenta within each field. In the rest configuration the outgoing solution gives $\dot P_I=K E_I$. At first order in displacement the proper-time dilation has no linear part, so the same law holds with the pulled-back electric component in place of $E_I$. This uses the traveling line coefficients $K_j(\sigma-y)$ and the absence of an incoming line perturbation. In particular the factor $w/b$ in the boundary velocity in proper clock units cancels on changing back to $s$.

### Inertia and pressure

Write $W$ for the positive kinetic coefficient per $`ds\,d^3Y/(2\pi)^3`$ and $\mu$ for the shear stiffness in the same normalization. The unmodified material has $\mu=0$. In the matched background

```math
 W=W_f+W_{\rm lines},\qquad W_f=12N\frac bw(1+b^{-3}),\qquad
 W_{\rm lines}=\frac bw\sum_{aj}{\cal H}_{aj}.
```

Here $w=\omega_i/H_0$ and $\mathcal H_{aj}$ is the proper line energy used in the action note. The fluid expression follows by multiplying the enthalpy density $\rho+p$ by $(2\pi)^3(b/\omega_i)^4$. For the lines, the two terms in the material Lagrangian include the factors $\gamma$ and $-\gamma^{-1}$ multiplying positive squared time and internal derivatives, respectively, with $\gamma=(1-|\dot{\mathbf U}|^2)^{-1/2}$. Both give positive contributions to the velocity square. The quadratic mechanical terms are
$$
 \tfrac12 W|\dot{\mathbf U}|^2-\tfrac12\mu|\mathbf U_x|^2 .
$$
An ordinary pressure depending only on density does not give a shear modulus.

## 2. Sign of the force and the two traveling fields

In material coordinates the boundary term for one line, in the conformal normalization, is

```math
 P_I\left[(E_i+\dot X^j F_{ji})\,\partial_I X^i-\dot q_I(0)\right].
```

Here $F_{ji}$ denotes the spatial two-form with the same rescaling as $E_i$ and $B_i$. The Jacobian cancels the material density. Adding a multiple of the flow to the inverse label gradient leaves this expression invariant. All fields on the right are evaluated at the placement.

Consider an event with the two traveling electric fields parallel to the $y$ axis, allowing either sign. Such events occur on $x=s$ early in the first plateau, with $s+x=2s$ and $s-x=0$. Write their signed values as $E_\pm$, $E_\pm^2=V^2$, naming the fields so that $F_{yx,\pm}=\pm E_\pm$. The remaining background field is handled in section 3.

For each traveling field let $p_\pm$ be its perturbed total $x$-line momentum. Its background $x$ momentum vanishes. The perturbed pulled-back $x$ component is
$$
 \delta E_{x,\pm}+E_\pm u_x+F_{yx,\pm}\dot u .
$$
The longitudinal Gauss constraint at nonzero spatial frequency reads $`Q\,\delta E_{x,\pm}+p_\pm=0`$. In this shear the background transverse polarization has no divergence, and the placement has unchanged longitudinal coordinate. There is no linear transverse Maxwell drive from this displacement in these two fields. In the boundary equations the momentum perturbation thus obeys
$$
 \dot p_\pm+(K/Q)p_\pm=K(E_\pm u_x+F_{yx,\pm}\dot u). \tag{1}
$$

**The sign matters.** The contribution to the action containing the shear is $p_\pm(E_\pm u_x+F_{yx,\pm}\dot u)$. Integrate its variation by parts in both variables. The terms multiplying $p_\pm$ alone cancel by $\partial_x E_\pm+\dot F_{yx,\pm}=0$. The resulting force on the right of $\partial_s(W\dot u)-\mu u_{xx}$ is
$$
 -E_\pm\partial_x p_\pm-F_{yx,\pm}\dot p_\pm. \tag{2}
$$
The first minus sign produces positive feedback after another spatial derivative. The magnetic part supplies a negative term in the resulting growth equation.

At the frozen event use $e^{r s+ikx}$, $k>0$, and initially consider real $r>0$. The two contributions to the $u$ force sum to

```math
 -\frac{KV^2}{r+K/Q}\left[(ik+r)^2+(ik-r)^2\right]u
 =\underbrace{\frac{2KV^2(k^2-r^2)}{r+K/Q}}_{A(r,k)}u .
```

For just this pair and a shear in $u$, the equation is
$$
 (Wr^2+\dot W r+\mu k^2)(r+K/Q)=2KV^2(k^2-r^2). \tag{3}
$$
These signs can also be checked in the electrostatic limit with one $E_y$ and zero magnetic field. A positive displacement gradient increases the line momentum. Its negative spatial derivative then pushes outward at a positive displacement maximum.

## 3. Keep the third field

The uniform field $E_x=B_x=V$ has nonzero background $x$ momentum $P$ with $\dot P=KV$. Its magnetic field couples the two shear directions. Put

```math
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
```

let $\mathbf a$ be the transverse electromagnetic potential perturbation and let $\mathbf p$ be the total transverse line momentum perturbation of this field. The measured transverse electric perturbation before the placement correction is $\dot{\mathbf a}$. Perturbations of the potential here are in the fixed magnetic flux sector. A global periodic potential for the uniform background is unnecessary.

The displacement-dependent terms in the quadratic boundary action, together with the coupling of $\mathbf p$ to the Maxwell velocity, are
$$
 \mathbf p\cdot(\dot{\mathbf a}+VJ\dot{\mathbf U})
 +P\big(\dot{\mathbf a}\cdot\mathbf U_x-\mathbf a_x\cdot\dot{\mathbf U}
          +V(J\dot{\mathbf U})\cdot\mathbf U_x\big). \tag{4}
$$
The last term comes from the spatial two-form contracted with both the perturbed velocity and the perturbed placement gradient. It would be lost by linearizing the pulled-back electric field before varying the action. The background $P$ is spatially uniform. Integrating by parts reduces the first two terms in its parentheses to a contribution $`-\dot P\,\mathbf a\cdot\mathbf U_x`$ in the action. Variation of its last term gives $`V\dot P\,J\mathbf U_x`$ in the force.

Before freezing, the transverse equations in this sector give

```math
\begin{aligned}
 \dot{\mathbf p}&=K(\dot{\mathbf a}+VJ\dot{\mathbf U}),\\
 (Q\dot{\mathbf a})^{\cdot}-Q\mathbf a_{xx}
    &=-\dot{\mathbf p}-\dot P\,\mathbf U_x,\\
 \mathbf F_3&=\dot P\,\mathbf a_x+VJ\dot{\mathbf p}+V\dot P\,J\mathbf U_x .
\end{aligned}
```

The $K\dot{\mathbf a}$ term cancels the $\dot Q\dot{\mathbf a}$ term. With $D=r^2+k^2$ the frozen equations reduce to

```math
 QD\mathbf a=-KV(ik\,1+rJ)\mathbf U,\qquad
 \mathbf F_3=\left[KV^2(K/Q-r)\,1+ik KV^2
       \left(1-\frac{2Kr}{QD}\right)J\right]\mathbf U .
```

In these matrix formulas $1$ denotes the identity. In particular the third field gives an off-diagonal force even for a displacement initially polarized along $y$.

Define
$$
 H=Wr^2+\dot W r+\mu k^2+KV^2(r-K/Q),\qquad
 C=kKV^2\left(1-\frac{2Kr}{QD}\right).
$$
The two-by-two equation has matrix $`H\,1-A\,\mathrm{diag}(1,0)-iCJ`$. Its determinant condition is
$$
 \boxed{H(H-A)-C^2=0.} \tag{5}
$$
For a direct real check take $\mathbf U=(u,i w_\perp)$ with both amplitudes real. Then $iJ$ exchanges those amplitudes, giving the same minus sign on $C^2$. Equations (3) and (5) are used for positive real growth rates where the eliminations have nonzero denominators.

## 4. The unbounded branch

For $\mu=0$, insert $r=\beta k^{2/3}$ into (5). Divide the determinant by $k^{8/3}$. Uniformly for $\beta$ in any compact subinterval of $(0,\infty)$,
$$
 \frac{H}{k^{4/3}}\longrightarrow W\beta^2,\qquad
 \frac{A}{k^{4/3}}\longrightarrow\frac{2KV^2}{\beta},\qquad
 \frac{C}{k^{4/3}}\longrightarrow0.
$$
The determinant changes sign on opposite sides of the simple positive limiting zero. Continuity gives a positive branch with
$$
 \boxed{r\sim (2KV^2/W)^{1/3} k^{2/3}.}
$$
In particular the uniform third field fails to remove the growing mode. Reversing either sign leaves the leading coefficient unchanged. The perturbation grows in conformal time. The ratio $r/k$ tends to zero, and this real growth rate is not a frequency from which to infer a signal speed.

For the [active parameters](../capture.py), $V=4800$, $w=26$, $N=wV^2/2$ and residual coefficient $\delta=0.1$. As the launch is approached from the right, the instantaneous coefficients tend to
$$
 Q=1,\quad K=\sqrt5/260,\quad W=12V^2,\quad
 \dot W/V^2=-6\sqrt5/26+3K=-57K .
$$
Indeed $\dot b=\sqrt5/26$ at launch. The line inertia starts at zero and grows at $3KV^2$ from the three fields. These are one-sided coefficients for a frozen calculation, with no derivative taken across the launch front. The leading coefficient is about 0.112751.

## 5. What a shear modulus fixes

For any fixed $\mu>0$ the frozen system in this sector has a frequency-independent growth bound. To see this directly, take $\mathbf v=\dot{\mathbf U}$, strain $\mathbf e=\mathbf U_x$, and, at the frozen coefficients, replace the strain by

```math
 \widetilde{\mathbf e}=\mathbf e-
 \mu^{-1}\begin{pmatrix}E_+p_++E_-p_-\\0\end{pmatrix}.
```

The derivative part of the mechanical equations is now $`W\dot{\mathbf v}=\mu\,\partial_x\widetilde{\mathbf e}`$, $\dot{\widetilde{\mathbf e}}=\partial_x\mathbf v$. The additional $\dot p_\pm$ terms use (1) and have no spatial derivatives of the first-order variables. The $\mathbf U_x$ terms of (4) are already strain, and $\mathbf a_x$ and $\dot{\mathbf a}$ are Maxwell variables. Their derivative block is the ordinary wave block at unit speed. The momenta have speed zero. The positive mechanical form $W|\mathbf v|^2+\mu|\widetilde{\mathbf e}|^2$ together with the Maxwell energy and squares of the remaining momenta therefore controls the first-order variables. Spatial derivative terms contribute only a flux. The other coefficients are bounded matrices at the frozen point, giving an energy estimate independent of $k$. The transformation becomes singular at $\mu=0$.

A covariant option uses the positive label metric $G^{IJ}=g^{\mu\nu}\partial_\mu Y^I\partial_\nu Y^J$ and its unit-determinant shape $\bar G=G/(\det G)^{1/3}$ in the given material axes. Add to the rest energy density
$$
 \frac{\mu_{\rm phys}(n)}4\mathrm{tr}[(\bar G-1)^2] .
$$
The added term and its first variation vanish on the isotropic solution. Its second-order shear energy is $\mu_{\rm phys}|\mathbf U_x|^2/2$. A longitudinal strain instead has the extra stiffness $4\mu_{\rm phys}/3$, by removing the trace of the strain matrix. Set $\mu=\alpha W_f$ in conformal variables, equivalent to choosing $\mu_{\rm phys}=\alpha(\rho_{\rm mat}+p_{\rm mat})$. The bare material squared speeds, including the added inertia of the stored energy, are

```math
 c_T^2=\alpha\,W_f/W,\qquad
 c_L^2=\left(\frac{z}{1+z}+\frac43\alpha\right)W_f/W .
```

These give $1/8$ and $2/3$ at launch for $\alpha=1/8$. The full longitudinal system is outside this shear proof.

### A remaining slow mode

At fixed positive $r$, divide (5) by $k^4$ and let $k$ tend to infinity. The result is
$$
 \mu\left(\mu-\frac{2KV^2}{r+K/Q}\right).
$$
When $\mu<2QV^2$, there is a positive simple limiting root
$$
 r_{\rm slow}=K\left(\frac{2V^2}{\mu}-\frac1Q\right).
$$
The same sign-change argument gives nearby real roots at large finite $k$. For $\mu=W_f/8$ at launch the limit is $K/3$, about 0.00287. This is a finite rate. The coefficients vary during the actual write, so its sign does not establish growth over the whole history.

A choice $\alpha=1/5$ avoids this particular positive limiting root throughout the active example. Here $W_f/V^2=6(b+b^{-2})$ and $b+b^{-2}\ge3/2^{2/3}>47/25$. Thus $\mu>2V^2\ge2QV^2$ on the decreasing branch. The bare squared speeds at launch become $1/5$ and $23/30$. This sufficient choice is an extra material assumption. It leaves finite-frequency behavior, other directions, return waves, evolution of constraints and nonlinear stability to be checked. Neither modulus is derived from the matching law.

## 6. Reproduction

Run `python -B check.py` with assertions enabled. The [transcript](results.txt) includes rational substitutions in the pair and third-field equations, exact comparisons of elastic coefficients and numerical bisection of selected positive roots. The root table uses the launch-side coefficients above. The scaling and bounded-growth conclusions follow from the equations, independently of the numerical roots.
