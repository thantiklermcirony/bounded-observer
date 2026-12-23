# Hearing the clock through the matter

**R49 · What sound determines and what an invisible current can hide**  
[Construction](Current.md) · [Counterflows](Flow/README.md) · [Formal algebra](Sound.lean) · [Checks](sound.py) · [Transcript](sound-results.txt)

Take an expanding homogeneous solution observed at several densities. Can wave speeds measured in the material predict how its integrated clock angle would change with composition? With two active currents the answer is yes under a nonzero coupling condition. Even unknown inertia of relative motion drops out. With an additional current the same measurements can leave the answer unbounded above.

## 1. What has to be inferred

Use the units of [the current action](Current.md). Work along balanced coflow with density $z$, composition density $q=z(x-1/2)$ and normalized material energy $f(z,q)$. The dimensionless expansion obeys $h^2=1+f$. On $q=0$ measure $h(z)$ and the signed relative phase rate $6H_0 w(z)$, where $w=f_q$. Put
$$
 p=(h^2)',\quad c=p',\quad b=w',\quad m=f_{qq},\quad p>0 .
$$
The first three follow from those two curves. The last is unknown. Assume smooth functions on a compact positive-density interval $l\le z\le u$. With $z\propto a_{\rm space}^{-3}$, the phase accumulated along a fixed composition is

```math
 \Phi(x)=4\int_l^u h_x(z,x)\,dz/z^2.
```

Indeed $h_x=z f_q/(2h)$, and $d\tau=-dz/(3H_0zh)$. The half derivative $s=\Phi'(1/2)/2$ satisfies the exact identity

```math
 s=\int_l^u\left(\frac{m}{h}-\frac{w^2}{2h^3}\right)\,dz
 =\left[\frac{w^2}{hp}\right]_l^u+\int_l^u \frac{g}{h}\,dz,
 \qquad g=m-2(w/p)b+(w/p)^2c .
```

The second equality follows by differentiating the boundary expression. It is the response bound of R48 with its remainder kept. The [wave section](Wave.md) connects $s$ with a particular quantum moment. The identity here is classical. A clock can measure a derivative by comparing nearby preparations even when no quantum readout is available.

## 2. Two-speed inverse

Use a local coflow rest frame. Take the principal nondissipative longitudinal equations with two conserved currents and no extra propagating material variables. Gravity is fixed for the local principal measurement. This is a short-wavelength or independently calibrated material response, not a model of all finite-wavelength density growth. Let $a=p/z$ and use displacement-density coordinates
$$
 v=\delta z+(w/p)\delta q,\qquad t=\delta q .
$$
Thus $\delta f=pv$. In this basis the stiffness and inertia matrices are

```math
 C=\begin{pmatrix}c&e\\e&g\end{pmatrix},\qquad
 D=\begin{pmatrix}a&0\\0&d\end{pmatrix},\qquad e=b-(w/p)c,\quad d>0 .
```

Here is why one may leave $d$ unknown. For species densities $r_0=z/2-q,r_1=z/2+q$ the linear continuity equations are $\dot{\delta r_i}=-\nabla\cdot\delta j_i$. The potential equations have spatial part proportional to $\mathcal D\delta j$ and temporal variation proportional to the density Hessian times $\delta r$, with opposite signs. Equality of mixed derivatives gives $`\mathcal D\,\ddot{\delta r}=\nabla^2(f_{rr}\delta r)`$. The inertia $\mathcal D$ is symmetric by variation of the local action. A common infinitesimal boost of the currents must boost the two chemical covectors with them, so $\mathcal D r=\nabla_r f$. In $(\delta z,\delta q)$ coordinates the inertia has first column $(p,w)^T/z$ at balance. Substituting $\delta z=v-(w/p)t$ diagonalizes that form and gives the displayed stiffness. This argument needs common boost covariance and a regular local two-current description. Entrainment can change the relative entry $d$.

Let $\sigma_-\le\sigma_+$ be the **squares** of the sound speeds, the generalized eigenvalues of $(C,D)$. Write $A=c/a$. Then
$$
 (\sigma_+-A)(A-\sigma_-)=\frac{e^2}{ad},\qquad
 \sigma_++\sigma_--A=\frac gd .
$$
These are the determinant and trace identities. If $e\ne0$, $A$ lies strictly between the two measured values and
$$
 \boxed{\displaystyle
 g=\frac{e^2(\sigma_++\sigma_--A)}
 {a(\sigma_+-A)(A-\sigma_-)} .}
$$
This fixes the full response integral from the clock, the expansion and the two acoustic curves. It also gives $d$ as a separate consistency check. Both modes appear in the energy perturbation since $e\ne0$ rules out an eigenvector of the form $(0,t)$. Their weights can be very unequal. If $e=0$ on an interval, the relative mode can be invisible. Simultaneously scaling $g,d$ by any positive factor there preserves both speeds. An isolated zero can be bridged by continuity if justified.

## 3. One static reading can suffice

Apply a calibrated infinitesimal source $J$ conjugate to $v$, keeping the composition free to relax and the other sources fixed. Define $\chi=v/J$ for the static linear response. This can be defined by the quadratic energy minimum with source $-Jv$, or by a zero-frequency response at nonzero spatial wave number in a uniform sample. The uniform mode with both total charges fixed cannot supply this measurement. For $C$ positive definite,

```math
 \chi=(C^{-1})_{11}=\frac{g}{cg-e^2},\qquad
 g=\frac{e^2}{c-1/\chi}\quad(e\ne0).
```

Freezing composition would give $1/c$. A nonzero coupling makes the static reading strictly larger. Response to an external field, sound and static susceptibility in two-fluid systems have a substantial literature, for example [Hu et al.](https://arxiv.org/abs/1001.0772). Our variables and clock interpretation concern a specific conserved charge pair. We have not identified an actual cosmological material with these properties.

The inverse has a practical failure mode. For fixed $c,e$, errors from using $\hat\chi$ give exactly

```math
 |\hat g-g|=\frac{e^2|\hat\chi-\chi|}
 {|c\hat\chi-1|\,|c\chi-1|}.
```

A tolerance interval reaching $1/c$ gives no finite upper guarantee. In the speed inverse it is the small gap between $A$ and a squared speed that amplifies errors. For known $A,a,e$ one may enclose each factor by the two measured endpoint intervals, provided each gap stays strictly positive. Neither route recovers continuous curves from finitely many samples without regularity or a chosen functional form.

## 4. A sharp loss when a charge is hidden

With more independent composition directions use a column $E$ for the radial cross derivatives after the same change of coordinates, and a positive definite block $G$ for the composition stiffness. The steady measurement gives $c-1/\chi=E^TG^{-1}E$. The clock follows the first composition axis. Its needed curvature is $G_{11}$. By Cauchy–Schwarz,
$$
 G_{11}\ge \frac{E_1^2}{c-1/\chi}.
$$
Here $E_1=e$ and the denominator must be positive. Thus the two-current formula is a lower bound, attained when $G^{-1}E$ is along the first axis.

**Even complete linear acoustic data in the energy channel can miss the difference.** Start with the covariant action of [Current](Current.md). Add a signed conserved current $T$ and the positive scalar sector with normalized energy contribution $\gamma s(T+\kappa Q)$, $\gamma>0$. Set $t$ equal to the homogeneous time component of $T$. The clock comparison is defined holding $t=0$ as $q$ varies. Along coflow this adds $\gamma(t+\kappa q)^2$ to $f$. At balanced $q=t=0$ it changes neither measured curve, and the radial cross derivatives are unchanged. Nevertheless
$$
 G_{11}\mapsto G_{11}+2\gamma\kappa^2,\qquad
 s\mapsto s+2\gamma\kappa^2\int_l^u dz/h.
$$
Under the invertible change of current $T'=T+\kappa Q$ and dual phase change, the extra field is a free scalar with zero background charge and no linear perturbation of its stress. The rest is the original system. Consequently the energy response to an energy source with vanishing extra initial disturbance, including its sound poles and strengths, is unchanged. Choosing even integers $\kappa$ preserves the compact charge lattice, since $Q$ can have half-integral charge. The response difference remains unbounded. The new input is operationally which charge is held fixed when changing the preparation. If that constraint were also transformed to $T'=0$, there would be no difference. Merely hiding a variable by renaming it cannot change an observable.

This example is for the **classical integrated response**. For the quantum moment one additionally needs a specified charge lattice, a prepared subspace and access to its relative phase. When $T$ has its own accessible probe, driving that channel or varying the preparation breaks the equivalence.

## 5. Numerical target

For $f=2z+(z+q)^2+\eta q^2$, $p=2(1+z)$, $w=2z$, $e=2/(1+z)$, $g=2\eta+2/(1+z)^2$, so

```math
 \chi=\tfrac12+\frac{1}{2\eta(1+z)^2},\qquad
 s=\left[-\frac4{1+z}+\frac1{(1+z)^2}+2\eta\log(1+z)\right]_l^u .
```

At $\eta=1$, $u=1$ the two completions have squared speeds about $(0.122515,0.544152)$ and $(1/3,1)$, yet both give $\chi=5/8$ and predict the same $s=17/36+2\log(4/3)$ down to $l=1/2$. The clock alone would miss their difference. With an extra invisible $\gamma=1,\kappa=2$ current this $s$ increases by $8\log(4/3)$ without changing either original sound response.

The [check](sound.py) constructs the matrices and forces explicitly, compares both inverses, and tests the invisible current with arbitrary off-resonance frequencies. [Sound.lean](Sound.lean) formalizes the scalar identities, the integrated two-speed inverse under the stated derivative and spectral hypotheses, and the missing-information inequality. The physical hypotheses, continuum limit and operational definition of a static source remain written arguments.
