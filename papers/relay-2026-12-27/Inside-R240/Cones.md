# Causality, arbitrary directions and the tension threshold

**Daniel John Murray · The Bounded Observer · R240 · Principal part of the coupled field equations**

[Selection](Selection.md) · [Stress and observables](Test.md) · [Einstein solution](Gravity.md) · [Independent replay](cones.py)

## 1 · Vary the fields before choosing a wave

Use the matter action and notation of [Selection](Selection.md). This calculation includes disturbances in the two material labels and both signal fields. The label gradients need only have a positive spacelike Gram matrix. Use an orthogonal transformation in label space and an orthonormal spacetime frame to put them along transverse axes with norms $L_i>0$. Then $b=L_1L_2$. There is no equality-of-stretch assumption.

Freeze coefficients at an event. For a real covector $k$ define

$$
 l=k^2=\omega^2-k_z^2-|p|^2,\quad
 p_i=-\nabla X^i\cdot k/L_i,\quad
 \Gamma_s=\nabla\psi_s\cdot k .
$$

Vary the field gradients along the same covector by $L_i U_i k$ for the labels and $v_s k$ for the signals. These are arbitrary polarizations. The second derivative of the Lagrangian along this line is the quadratic principal symbol. Writing $u=p\cdot U$ and $w=\Gamma\cdot v$, one obtains

$$
 \delta b=b u,\quad \delta^2 b=-b(l+|p|^2)|U|^2,\qquad
 \delta Q=2w,\quad \delta^2Q=2l|v|^2 .
$$

For example remove the two label scales from the Gram matrix. Its perturbed value is $I+\epsilon(Up^{\mathsf T}+pU^{\mathsf T})-\epsilon^2 l UU^{\mathsf T}$. Expanding its determinant and taking the square root gives the first two identities. The result is

```math
 \begin{aligned}
 \mathcal P(k)[U,v]={}&l\left(\sum_i(aL_i^2+bV)U_i^2-2bV'|v|^2\right)\\
 &+b\left(V |p|^2|U|^2-4V' u w-4V'' w^2\right).
 \end{aligned}
```

This computation has imposed no null background condition on the signals. It also applies when they have acquired transverse derivatives. In harmonic coordinates the Einstein metric has its own wave principal part. The material stress uses only first derivatives, and the scalar equations contain only first derivatives of the metric apart from the separate metric equations. There is no cancellation of a bad material root by the gravitational principal block.

## 2 · Inspect the light cone first

For a null $k$ with $p\ne0$ and $\Gamma\ne0$, align $U$ with $p$ and choose $v$ along $\Gamma$. This realizes arbitrary $u,w$. Completing the square in the last line yields

$$
 b\left[V(p_1U_2-p_2U_1)^2
 +V\left(u-\frac{2V'}{V}w\right)^2
 -\frac4V(V'^2+VV'')w^2\right].
$$

With $V>0,V'<0$, positivity on null covectors is therefore exactly $V'^2+VV''\le0$ where the test is available. A zero signal gradient can be approached by nonzero ones. If the inequality fails, a negative direction on the light cone and positive definiteness at sufficiently high frequency at fixed spatial wave vector force an exterior characteristic. The latter definiteness is required of the time kinetic matrix. If the inequality holds, every timelike covector gives a positive definite symbol directly. This condition alone does not guarantee real frequencies.

For the selected law write $h=\sqrt{1-Q/T}$, $B=bTh$, $H_i=aL_i^2+B$. The symbol takes the particularly simple form

$$
 \mathcal P(k)=l\left(\sum_i H_iU_i^2+\frac b h |v|^2\right)
 +B\left[(p_1U_2-p_2U_1)^2+
 \left(p\cdot U+\frac{\Gamma\cdot v}{T h^2}\right)^2\right].
$$

At a generic null covector with transverse component there are two independent kernel directions among the four matter variables. A strictly concave $V^2$ leaves just one there if both $p$ and $\Gamma$ are nonzero. Counting light-speed polarizations at one bias measures equality in the cone inequality at that bias. Requiring the extra polarization on a continuum of biases is a different sufficient condition for the same square root. Indeed $(V^2)''=0$ throughout that interval and the initial value and slope fix the affine function. The condition concerns generic oblique directions. Axial waves have additional degeneracies.

## 3 · Spatial sign in all directions

Let the signal gradients at the event be longitudinal. Write $E=\sum_s\psi_{s,t}^2$ and $Z=\sum_s\psi_{s,z}^2$. No balance assumption is needed for sufficiency. Test $\omega=0$ at unit spatial wave number and set $x=k_z^2$. Then $|p|^2=1-x$, $|\Gamma|^2=Zx$. The negative label block is diagonal with entries $aL_i^2+Bx$. Eliminating it by completing squares, strict negativity of the symbol is equivalent to

$$
 \frac{Zx}{Th^2}\left(1+B\sum_i\frac{p_i^2}{aL_i^2+Bx}\right)<1.
$$

With $m=a\min_i L_i^2>0$,

$$
 x\left(1+B\sum_i\frac{p_i^2}{aL_i^2+Bx}\right)
 \le\frac{x(m+B)}{m+Bx}\le 1 .
$$

At $x=1$ this upper bound is attained. Thus the exact condition for strict spatial negativity in this frame is $Z < Th^2=T-E+Z$, or $E < T$. No oblique direction fails earlier. In particular the absence of a lower bound on the ratio of the transverse stretches does not change this threshold. Uniform estimates over a family still require control of very small $a L_i^2$.

With a tilted signal background replace $Zx$ in the test by the actual spatial value $|\Gamma|^2$ at unit wave number. The positive time sign and the strict spatial gap persist for sufficiently small changes by continuity on the compact sphere. The completed squares keep every timelike covector positive for any such change. This establishes an open neighborhood, without a claim about arbitrary large departures from longitudinal data.

### Why this gives real, controlled characteristic speeds

For each spatial unit direction write its matrix polynomial as $A\omega^2+2D\omega-C$ with $A,C$ symmetric positive definite and $D$ symmetric. The generalized symmetric eigenproblem

```math
 \begin{pmatrix}-2D&C\\ C&0\end{pmatrix}
 \binom{\omega u}{u}
 =\omega\begin{pmatrix}A&0\\0&C\end{pmatrix}\binom{\omega u}{u}
```

has the same frequencies and a complete basis. Its positive metric gives a uniform symmetrizer on a compact set with strict margins. The timelike sign excludes speeds larger than one in magnitude. Equivalently the hyperbolicity cone contains all future metric-timelike covectors. Its dual propagation cone is contained in the metric cone. For context on regular hyperbolicity and the different role of energy conditions see [Wong](https://arxiv.org/abs/1011.3029).

These are local principal and frozen-coefficient statements. They control high-frequency propagation. They do not prove global nonlinear stability, absence of shocks, quantum stability or stability of an arbitrary supplementary detector.

## 4 · The sharp failure at the boundary

For a general $V$ and a purely axial wave vector the label modes are luminal. The signal determinant has a luminal factor and an active factor

$$
 \omega^2-k_z^2+\chi|\Gamma|^2,\qquad \chi=2V''/V'.
$$

If $\sum_s\psi_{s,t}\psi_{s,z}=0$, then $|\Gamma|^2=E\omega^2+Zk_z^2$. For the selected law $\chi=1/(T-Q)$, so this factor is proportional to

$$
 (T+Z)\omega^2-(T-E)k_z^2.
$$

There are imaginary frequencies above the threshold. At the threshold the zero-frequency root at $k_z\ne0$ is double with a one-dimensional kernel in the active signal block. The usual first-order frequency reduction is defective. Strict inequality is essential for the estimate.

For separate null signals $`\nabla\psi_s=K_s(dt-s\,dz)`$ in the local frame, a longitudinal boost scales their amplitudes inversely. The minimum possible $E$ is $2|K_+K_-|$ and occurs in the balanced frame when both are nonzero. For a lone beam one can make $E$ arbitrarily small by a finite boost chosen for any given positive tolerance. Thus the sharp invariant test on the paired signals is

```math
 2|K_+K_-|<T .
```

The balancing boost just selects a frame to test hyperbolicity. It is not a physical redistribution of energy. Above the bound, in the balanced frame the active axial quadratic form has no real cone. No alternative metric-timelike evolution covector restores regular hyperbolicity. If one such covector worked, the connected future timelike covectors, all noncharacteristic by section 2, would belong to the same hyperbolicity cone of the determinant. In particular the balanced time covector would work too.

## 5 · A factorization that checks the repeated roots

Write $D_i=H_i l+B|p|^2$. For two signals the full determinant in the normalized variations equals

$$
 (b/h)^2 l^2\left[D_1D_2+\frac{|\Gamma|^2}{Th^2}
 \big(H_1H_2 l+B(H_1 p_1^2+H_2 p_2^2)\big)\right].
$$

This follows by block elimination away from zero factors and then polynomial continuation. For equal stretches, $H_1=H_2=H$, the bracket factors as $D_1(D_1+H|\Gamma|^2/(Th^2))$. An arbitrary shear normally splits this simple factorization. The two generic luminal modes survive.

[Independent Hessian, factorization and frequency checks](cones.txt) · [Parameter-free measurement test](Test.md)
