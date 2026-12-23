# What an added radiation energy would measure

**R47 · Conditional response of the reduced quantum model**  
[Model](Model.md) · [Moment bound](Bound.md) · [Distance data](README.md)

Light crossing a classical homogeneous universe accumulates a comoving distance $\int dy/H$. In the quantum model the expansion operators at different volumes need not commute. We can still define a single response operator, derive it by varying a specified energy in the constraint, and bound its spectral distribution. We can also compare two finite probe energies without differentiating them.

The new physical premise here is the redshift law for an isotropic radiation probe. The result gives the response **if that probe is admitted**. It leaves local light propagation, creation of the acoustic ruler, and the design of a detector open.

## 1. The response and the direction of time

Use the [model conventions](Model.md) and set the present scale factor to one. Lengths are in units of the comoving ruler. Choose $`1\le y_1<y_2\le Y=10600`$ and propagate towards the past, from $y_1$ to $y_2$. Let $\psi_1$ be the unperturbed state at $y_1$ obtained from the packet today. Write $R$ for the reduced generator, $H=R/(12KV)$, and $`H_*=\sqrt{A_0+C y^3}`$ for the fitted reference.

Suppose an additional homogeneous isotropic component has total proper energy $k y$, where $k\ge0$ is its conserved comoving energy. Its density scales as $y^4$ since $V=V_0/y^3$. Using an isotropic component avoids inserting a net momentum flux or a preferred direction into the homogeneous constraint. This assumes the equation of state of radiation. A single directed beam would require a separate treatment of its stress.

The extra term in the lapse constraint is $+k y$. Multiplication by $24 K V$ and the same expanding-branch reduction give

```math
 R_k=\sqrt{R^2+24 K V k y},\qquad
 \left.\partial_k R_k\right|_{0^+}=12 K V y/R=y H^{-1}.
```

Write $W_k(y)$ for propagation from $y_1$ with $W_k(y_1)=I$. Since $\alpha=-\log y$,
$$
 \partial_y W_k=(i/y)R_k W_k .
$$
The positive cosmological constant gives $`H\ge\sqrt{A_0}\,I`$. Consequently $R_k-R$ is bounded in norm by $ky/\sqrt{A_0}$, and the right derivative at zero exists in operator norm uniformly on the finite interval. Variation of constants in the interaction picture gives

```math
 \boxed{\displaystyle
 \widehat\chi=-i W_0(y_2)^\dagger
 \left.\partial_k W_k(y_2)\right|_{0^+}
 =\int_{y_1}^{y_2} W_0(y)^\dagger H(y)^{-1} W_0(y)\,dy .}
```

The integral is a bounded positive operator on the initial space. This response uses an ordered propagator. It does not require simultaneous readings of expansion at different times. Its classical reference is $`\chi_*=\int_{y_1}^{y_2}dy/H_*(y)`$.

Differentiation treats the added energy as a continuous parameter, for example the amplitude of a homogeneous radiation density. If only discrete comoving energies are allowed, the finite comparison in section 4 applies to the admitted values. A continuum of wave numbers on a compact torus would be an extra assumption.

## 2. Why taking the inverse is safe here

On the unperturbed state $\psi_y=W_0(y)\psi_1$ put

```math
 U=(H/H_*)^2,\qquad b=3\cdot10^{-15},\qquad
 \epsilon=Y^3/E,\qquad M=3b+2\epsilon b+\epsilon^2.
```

The [moment bound](Bound.md) gives
$$
 |\langle U-1\rangle_y|\le b+\epsilon,\qquad
 \langle(U-1)^2\rangle_y\le M<10^{-14}.
$$
Indeed in each relative sector $U-1$ is $y^3 A_\mu/E-1$ plus $y^3 q/(sE)$, all multiplied by $`Cy^3/H_*^2\le1`$. The bounds on the first two moments apply sector by sector, so the cross term is bounded by $2\epsilon b$. Orthogonality gives the same estimates for superpositions.

Small rms error alone would allow rare states with expansion arbitrarily close to zero. Here we also have

```math
 \sqrt U\ge\lambda(y)=\sqrt{A_0}/H_*(y),\qquad
 1/\lambda(y)\le\sqrt{1+C Y^3/A_0}<711000.
```

For $u>0$ the exact scalar identity
$$
 u^{-1/2}
 =1-\tfrac12(u-1)
 +(u-1)^2\frac{\sqrt u+2}{2\sqrt u(\sqrt u+1)^2}
$$
has a nonnegative remainder coefficient at most $1/\sqrt u$. Spectral calculus therefore gives the uniform bound

```math
 |H_*\langle H^{-1}\rangle_y-1|
 \le (b+\epsilon)/2+711000\,M<7\cdot10^{-9}.
```

In particular $`|\langle\widehat\chi\rangle/\chi_*-1|<7\cdot10^{-9}`$. This controls the expected inverse expansion directly.

## 3. A bound on the probability of too little response

Write $B_y=W_0(y)^\dagger U(y)^{-1/2} W_0(y)$ and $`dw=dy/(\chi_* H_*)`$. Then $dw$ is a probability measure and $`X=\widehat\chi/\chi_*=\int B_y\,dw`$. Take expectations in $\psi_1$. The inverse of this average satisfies

```math
 \langle X^{-1}\rangle
 \le\int\langle B_y^{-1}\rangle\,dw .
```

To see this, for any bounded strictly positive operator $T$ with trivial kernel, interpret $\langle T^{-1}\rangle$ as a quadratic form, possibly infinite. By completing the square on spectral cutoffs and taking the limit, it equals

```math
 \sup_v\big(2\,\mathrm{Re}\langle\psi_1,v\rangle-\langle v,Tv\rangle\big).
```

For $T=X$, putting the supremum inside the integral only increases the result. The estimate below proves finiteness. No pair of the $B_y$ needs to commute.

Since $u^{-1/2}+\sqrt u-2=(u-1)^2/[\sqrt u(\sqrt u+1)^2]$, this yields

```math
 \left\langle\frac{(X-1)^2}{X}\right\rangle
 \le\int\langle B_y+B_y^{-1}-2I\rangle\,dw
 \le711000\,M<7\cdot10^{-9}.
```

For $y_1=1060$ and $y_2=10600$, replacing $A_0$ by $(A_0/y_1^3)y^3$ in the reference integrand gives

```math
 \chi_*\ge\frac{2(y_1^{-1/2}-y_2^{-1/2})}{\sqrt{C+A_0/y_1^3}}>2.2737.
```

On the spectral event $\widehat\chi\le1$, $`X\le1/\chi_*<1`$. The function $(x-1)^2/x$ decreases up to one, so

```math
 \boxed{\displaystyle
 \Pr_{\psi_1}(\widehat\chi\le1)
 \le7\cdot10^{-9}\frac{\chi_*}{(\chi_*-1)^2}<10^{-8}.}
```

The probability refers to a hypothetical spectral measurement of this response in the chosen model state. It is neither a confidence level from sky observations nor a probability that a physical sound wave travels one ruler length.

## 4. A comparison at finite comoving energy

The phase response also controls a finite change in generator. At each $y$ define $u_k=24 K V k y/R^2$. From $12 K V=P/(\sqrt C y^3)$ and the positive floor for $H$,

```math
 0\le u_k\le\frac{2k\sqrt C\,Y^4}{P A_0}<6\cdot10^{-73}k
 \quad(k>0).
```

Rationalizing the square root gives
$$
 R_k-R=k y H^{-1}\frac{2}{1+\sqrt{1+u_k}} .
$$
The factor differs from one by at most $u_k/4$. Also,

```math
 \|(H^{-1}-H_*^{-1})\psi_y\|
 \le \frac{\|(U-1)\psi_y\|}{H_*\lambda(y)}
 <\frac{10^{-7}}{\sqrt{A_0}},
```

by $|u^{-1/2}-1|=|u-1|/[\sqrt u(\sqrt u+1)]$.

Compare $W_k(y)\psi_1$ with $`e^{ik\int_{y_1}^{y}dt/H_*(t)}W_0(y)\psi_1`$. The latter evolves with generator $`R+k y/H_*`$ in the same backward convention. Variation of constants bounds the final norm difference by the integral of the generator difference on the reference state, with measure $dy/y$. Thus

```math
 \boxed{\displaystyle
 \|W_k(y_2)\psi_1-e^{ik\chi_*}W_0(y_2)\psi_1\|
 \le\frac{k(y_2-y_1)}{\sqrt{A_0}}
       \left(10^{-7}+1.5\cdot10^{-73}k\right).}
```

At $k=1$ the norm error is below $0.034$ for $1060\to10600$, and below $8.3\cdot10^{-6}$ from today to any $z\le2.33$. Both alternatives start with the same background state at $y_1$. A relative phase between them would need coherent alternatives and a phase reference. The calculation supplies no device that performs this comparison.
