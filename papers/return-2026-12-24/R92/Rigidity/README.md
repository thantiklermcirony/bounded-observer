# What a common wave cone forces, and what an expanding clock can hide

[Overview](../README.md) · [R91 frame and static obstruction](../../R91/Frame/README.md) · [Replay](check.py) · [Results](results.txt)

**A single expanding trajectory is too little evidence to identify the derivative law. Yet the obstruction to expansion can already be tested on that trajectory.** There are two different conclusions.

1. For four scalar fields, if all four polarizations travel on the metric cone throughout an open set of full-rank gradients, a local Lorentz scalar action with only first derivatives reduces there to a quadratic field metric, a potential and a locally invisible volume term.
2. Keep the full constant frame calibration symmetry of R91. On a solution whose order cone is identified point by point with the physical light cone, the same four-polarization requirement forces the conformal factor to be constant. This second result needs the wave test only **at the gradients realized by that solution**. No Einstein equation is needed.

The general smooth common-cone result for scalar matter already appears in the programme's Common-Cone chapter. Here a direct four-field proof works on a full-rank patch with just two continuous gradient derivatives. It gives a finite directional test and separates the two conclusions above.

## 1. Assumptions and the measured condition

Work locally in four spacetime dimensions with Lorentz metric $g$ of signature $(-+++)$. Let $X^A_\mu=\partial_\mu\phi^A$, where $A=0,1,2,3$ labels genuine scalar fields. Consider the action

```math
I=\int \sqrt{-\det g}\ L(\phi,X;g)\,d^4x .
```

Assume a smooth dependence on field values and at least $C^2$ dependence on gradients, with the mixed derivatives used below continuous. No explicit spacetime dependence, curvature couplings, metric derivatives in $L$, extra background tensors, other fields or gauge constraints are allowed. The only spacetime structures for the matter law are the metric and, optionally, orientation and time orientation. At fixed metric the principal symbol is

$$
P_{AB}(\xi)=L_{X^A_\mu X^B_\nu}\xi_\mu\xi_\nu .
$$

Require four independent polarizations at every nonzero metric-null covector. This means the entire four-by-four matrix vanishes there. Also require an invertible symbol in a timelike direction. For minimally coupled ordinary Einstein gravity in wave gauge, the matter and metric principal parts separate because the mixed terms carry at most one derivative. A reduced system with a different principal symbol needs its own check.

A repeated characteristic root alone is insufficient. For example, with $s=g^{-1}(\xi,\xi)$ take the two-field term $g^{-1}(du,dv)+\lambda[g^{-1}(du,du)]^2$. Its symbol has lower diagonal entry zero, off-diagonal $s$ and upper diagonal $4\lambda g^{-1}(du,du)s+8\lambda[g^{-1}(du,\xi)]^2$. The determinant is $-s^2$ but a generic null covector leaves only one polarization. Add two ordinary scalar fields to make the example full rank. This example has indefinite kinetic energy. The distinction matters when regularity alone is supplied.

## 2. A local test using nine directions

At a single background, a symmetric quadratic form vanishing on every metric-null covector is proportional to $g^{-1}$. In an orthonormal frame the following nine null covectors $(1,\mathbf n)$ suffice.

* Six unit spatial axes with both signs.
* Three further spatial directions $(3,4,0)/5,(3,0,4)/5,(0,3,4)/5$.

The opposing pairs kill the time-space cross terms and fix each spatial diagonal relative to the time diagonal. Each remaining direction kills one spatial off-diagonal coefficient. Apply this argument to every entry of the symbol. It gives a symmetric nonsingular field matrix $M$ at the tested background with

$$
\tfrac12\big(L_{X^A_\mu X^B_\nu}+L_{X^A_\nu X^B_\mu}\big)
=M_{AB}g^{\mu\nu}.
$$

This counts directional symbol tests with **all four polarizations**. It does not count individual measurements or determine the sign of $M$.

### Eight directions can miss a genuine Lorentz scalar

Define the full-rank symmetric matrix $B=Xg^{-1}X^\top$. For a covector $\xi$ put $v=Xg^{-1}\xi$. Given any eight null directions, choose a real symmetric target tensor $u$ with $v^\top u v=0$ for those eight and $u$ not proportional to $B^{-1}$ at the tested point. There are ten entries and at most eight homogeneous equations, so this is possible. Extend $u$ locally as a fixed target tensor. The additional term

```math
(\mathrm{tr}\,u B)^2-2\mathrm{tr}(u B u B)
```

changes the symbol at metric-null $\xi$ by $-8(v^\top u v)u$. This follows by varying $X$ along $\delta X=a\xi^\top$ and using $\delta B=av^\top+va^\top$, $\delta^2 B=0$ on a null covector. Some ninth direction must reveal it, by the proportionality criterion. Adding a sufficiently small multiple to a regular positive kinetic theory preserves its timelike kinetic sign locally. Thus nine is sharp at **one fixed background** in the stated unrestricted target class. It is unrelated to the nine phase checks of the 17-level memory. It is not a lower bound if one can vary the background or assume stronger target symmetry.

## 3. Integrating the Hessian on an open set

On a full-rank patch, $B$ and the chosen discrete orientation branch specify $X$ locally up to a spacetime Lorentz transformation. Indeed two invertible matrices with the same $B$ differ on the right by a Lorentz transformation, in the identity component if they are sufficiently close. The map $X\mapsto B$ has surjective differential, since $`\delta X=\tfrac12\delta B\, B^{-1}X`$ gives any symmetric $\delta B$. Thus locally $L=F(\phi,B)$. Hold $\phi$ fixed. Use the symmetric derivative convention

```math
dF=F_{AB}\,dB^{AB},\qquad dF_{AB}=C_{ABCD}\,dB^{CD}.
```

Every repeated index is summed, including off-diagonals. $C$ is symmetric in each pair and under interchange of the pairs. With $K=B^{-1}$, $s=g^{-1}(\xi,\xi)=v^\top K v$, direct differentiation gives

$$
P_{AC}(\xi)=2s F_{AC}+4 C_{ABCD}v^Bv^D .
$$

Form $D_{ACBD}=(C_{ABCD}+C_{ADCB})/2$. It is symmetric within and between the displayed pairs $AC,BD$. Vanishing on the null cone gives $D_{ACBD}=N_{AC}K_{BD}$ by section 2, since $v$ runs over the entire transformed cone. Interchange of pairs then forces $N=\ell K$ for some scalar $\ell$. Inverting the index rearrangement gives

$$
C_{ABCD}=D_{ACBD}+D_{ADBC}-D_{ABCD}
=\ell(K_{AC}K_{BD}+K_{AD}K_{BC}-K_{AB}K_{CD}) .
$$

Let $V(B)=\sqrt{-\det B}$. Its gradient and Hessian are

$$
Y=\tfrac12 V K,\qquad
V_{AB,CD}=\tfrac14 V(K_{AB}K_{CD}-K_{AC}K_{BD}-K_{AD}K_{BC}).
$$

Thus the Hessian of $F$ is proportional to the Hessian of $V$ at each point. The multiplier might at first depend on all ten entries. In four dimensions the change of variables $B\mapsto Y$ has explicit inverse

```math
B=2\sqrt{-\det Y}\,Y^{-1}.
```

Consequently in $Y$ coordinates the derivative of the ten-component function $\nabla_B F$ is a scalar multiple of the identity. On a small rectangular box each component depends only on its corresponding coordinate. Their derivatives are equal even when those coordinates vary independently, so they are constant. This step uses an open set of gradients. No analyticity or expansion about zero was required.

Undoing the change of variables and integrating, the complete local answer is

```math
\boxed{ L=-\tfrac12 h_{AB}(\phi)\,g^{\mu\nu}X^A_\mu X^B_\nu
              -W(\phi)+\beta(\phi)\sqrt{-\det B}. }
```

The sign convention gives positive velocity energy for $h>0$. Cone data demand invertibility of $h$ but do not prove positivity. The action density of the last term is $\beta(\phi)|\det X|$. On the chosen rank and orientation patch this is the pullback of a target four-form up to a fixed sign. It has zero direct metric variation and no local bulk field force. A local primitive is obtained by integrating the coefficient in the first target coordinate and multiplying by the remaining three coordinate differentials. Boundary effects, topology and crossing a singular gradient are separate issues. Conversely the quadratic term has symbol $`-h\,s`$ and the other terms contribute zero. Field dependence of $h$ and $W$ is left free.

The spacetime covariance hypothesis is substantive. With a prescribed vector $b^\mu$, the term $\phi^1 b^\mu\partial_\mu\phi^2$ is invisible to this symbol and can exert a first-order force. Such terms are outside the classification.

## 4. The stronger obstruction on a single realized spacetime

Use the R91 four-dimensional target locally as a central phase $\alpha$ and a round three-sphere. Write $q=-d\alpha^2+\gamma$ with $\gamma=d\Omega_3^2$. Supply the **full constant left and right calibration symmetry** of the material law. Equivalently for the following argument, assume invariance under central translations and all orientation-preserving round sphere isometries. These are stronger requirements than observing the R91 clock algebra.

The invariant law has zero horizontal target derivative when gradients are transported in the product connection of $q$. To see this, a parallel central direction and an oriented orthonormal spatial triad at one target point can be mapped to their parallel transports at any nearby point by a translation and a sphere rotation. The target components of all transported gradients then agree. The same holds for the derivative of the law with respect to those gradients. This argument applies to nonlinear functions of the derivatives.

Choose normal coordinates at the spacetime point for $g$ and at the target point for $q$. In these coordinates the explicit field derivatives $L_\phi$ and $L_{X\phi}$ vanish at the point by the preceding invariance. The metric and volume derivatives also vanish. Thus the bulk field equations there contract the gradient Hessian with the second derivatives of $\phi$. These second derivatives are symmetric in the spacetime indices. By section 2, **if the four-mode cone test holds at this one jet**, the field equation at the point reduces to

```math
M_{AB}\,\tau_{g\to q}(\phi)^B=0,\qquad
\tau_{g\to q}(\phi)=\mathrm{tr}_g(\nabla d\phi).
```

Here the two connections are those of $g$ and $q$. Invertibility gives zero tension. No differentiation of the cone identity off the realized trajectory has been made.

Now impose exact equality of the operational and physical cones on a full-rank solution throughout a spacetime patch. Use $\phi$ as local coordinates, so $g=e^{2\omega}q$ by the null-form argument. The conformal connection difference gives

$$
\tau_{g\to q}(\mathrm{id})=2e^{-2\omega}q^{-1}d\omega.
$$

Therefore $d\omega=0$ everywhere on the patch. In particular an expanding FLRW solution cannot evade R91 by changing to a nonlinear first-derivative interaction while preserving all these calibrations, regular polarizations and exact cone identification. The argument does not assume homogeneity. On the open-gradient branch of section 3, the same calibration symmetry simply makes $W$ constant and $`h=a\,d\alpha^2+b\,\gamma`$ with constant coefficients. Both R91 ratios $a/b=1,1/3$ give the obstruction.

## 5. What observations restricted to the lock can miss

Let $`R=3\,d\alpha^2+\gamma`$ and $J=R_{AB}B^{AB}$. Every conformally locked frame has $B=e^{-2\omega}q^{-1}$, so $J=0$. Add $\lambda J^3$ to the quadratic law with the constant target metric $h$ above. Its value and its first two derivatives vanish on the entire locked locus. This preserves the stated calibration symmetries. The cone, stress and field equations there all miss it. It cannot make the locked solution expand.

Off this locus the new symbol is

$$
P(\xi)=-s(h-6\lambda J^2R)+24\lambda J(Rv)(Rv)^\top .
$$

At any full-rank gradient with $\lambda J\ne0$, a nonzero metric-null covector now gives rank one. Three polarizations stay on the original cone and the fourth can move. For a check, work in orthonormal product frames, take $X=\mathrm{diag}(r,1,1,1)$ and write $\xi=(-c,1,0,0)$. Here $J=3(1-r^2)$. The additional characteristic speed obeys

$$
c^2=\frac{1-24\lambda J/(b-6\lambda J^2)}
          {1+216\lambda J r^2/(a-18\lambda J^2)} .
$$

This follows by factoring the determinant of the rank-one update where $h-6\lambda J^2R$ is positive. For $\lambda=0.001$ and $r=1.01$ the speeds are 1.007439 and 1.032434 for $(a,b)=(1,1)$ and $(2/9,2/3)$ respectively. These illustrate a discrimination experiment on locally varied gradients. They are neither measured speeds nor endorsements of the deformed theory.

## 6. An expanding example when a hypothesis is changed

The four-mode wave test alone never rules out a potential. Break the central translation calibration on a local phase interval and set, with constant $c>0$,

```math
g=e^{2c\alpha}q,\qquad h=a\,d\alpha^2+b\,\gamma,\qquad
W=a e^{-2c\alpha},\qquad k=\frac{2(1+c^2)}{a+b}.
```

Use the quadratic action of section 3 and the trace-reversed Einstein equation $\mathrm{Ric}=k h+kWg$ in the identity chart, with zero extra cosmological term. The scalar equation is $`h\,\tau_{g\to q}=dW`$. Both sides are $-2ac e^{-2c\alpha}d\alpha$. The time-time Ricci component is zero and the spatial components are $(2+2c^2)\gamma$, agreeing with the supplied source. The physical cone and order cone agree and all four modes propagate on that cone. Proper-time expansion is linear. The potential is locally chosen and does not extend as this exponential on a periodic phase circle. It illustrates exactly which extra freedom the original calibration removed. No selection of this potential or cosmological fit follows.

Run **python -B check.py** with NumPy. The exact integer ranks at eight and nine directions are 52 and 54 among the 55 independent entries of $C$. The remaining tests check the index inversion, volume term, conformal obstruction, shifted characteristic speed and potential example. The proofs are written arguments, with numerical checks on selected data.
