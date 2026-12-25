# A positive clock can give exactly the same waves

**Daniel John Murray · The Bounded Observer · R189 · Countermodels**

[Guide](README.md) · [What excludes these clocks?](Budget.md) · [Arithmetic](budget.py)

The two directions of a constraint wave, its phase, and even a fully programmed measurement inside it need not identify the underlying kinetic law. This is the most important negative result of the comparison.

## 1. First try a finite network

Let $D:X\to Y$ be any linear map of finite Hilbert spaces and $A>0$. No length or embedding of a network is required. With positive $M$ on $X$, set

$$
 C=M-D^\dagger D/(2A).
$$

Choose $`B\ge\|D\|^2/(2A)`$. The ordinary clock $h=B I-D^\dagger D/(2A)$ is positive and $h+M-BI=C$ **as operators**. This holds simultaneously for every load $M$, with no change to the clock. All spectral projections match after the energy shift. It also holds on any Hilbert space for bounded $D$. If this is the entire comparison class and the budget can be freely chosen, the sign of the kinetic term cannot decide between these interpretations. On a finite graph the shift is often local as well.

## 2. An unbounded momentum with one extra component

Suppose $D$ is closed and densely defined, $M$ bounded nonnegative. Consider the ordinary Hamiltonian on $X\oplus Y$ written in form notation

```math
 \mathcal H=A I+
 \begin{pmatrix}
 M+D^\dagger D/(2A)&D^\dagger\\
 D&A I
 \end{pmatrix}.
```

Its quadratic form on $`\mathrm{dom}\,D\oplus Y`$ is

```math
 \frac{\|Du+2Av\|^2}{2A}+\langle u,(M+A)u\rangle.
```

It is nonnegative and closed since the form norm plus the Hilbert norm controls $`\|Du\|`$ and conversely. It defines a self-adjoint Hamiltonian. At energy $A$ its second row forces $v=-Du/A$. The weak first row then implies $`Du\in\mathrm{dom}\,D^\dagger`$ and exactly $Cu=0$. Conversely every kernel vector lifts. The map induces the norm $`\|u\|^2+\|Du\|^2/A^2`$, not generally the old normalization.

For $D=p=-i\partial_x$ and position-dependent matrix $M(x)$, this is local in $x$. Put $M=A I/2+H(x)$. The upper equation is precisely the second-order wave equation in [the reflection construction](Constraint.md), divided by $2A$. There is no commutation requirement on preparations, control gates, probe interactions or memory terms at different positions. The equality applies to the whole load at once. The conserved current in the ordinary model on this energy surface is

$$
 j=\mathrm{Re}(u^\dagger p u)/A+2\mathrm{Re}(u^\dagger v)
   =-\mathrm{Re}(u^\dagger p u)/A .
$$

This also follows directly by differentiating the current on the coupled equations. In a free region with $M=A I/2$, the negative momentum outgoing wave has $v=u$, and the positive momentum incident wave has $v=-u$. Both components carry the same register vector for a given direction. For compact load changes on a line the current-normalized incoming and outgoing amplitude maps agree with those of $C$ at this energy. This follows by solving the same ODE with the same asymptotic coefficients. On a half-line choose $D$ with Dirichlet form domain $H^1_0$, yielding the same Dirichlet boundary on $u$. A free $H^1$ form domain instead gives the Neumann condition on the reduced solution. An arbitrary Robin wall would need its own matching argument.

Thus even a return path with a reference bit and a scalar Dirichlet wall can be duplicated in its **direction-resolved output**. This does not identify local normalized probabilities during passage or the full Hilbert spaces. The extra component carries none of the applied $M$. That selective coupling is an assumption a universal physical source might forbid. The [common-load test](Budget.md) forbids it explicitly.

## 3. What changes away from the selected energy?

At energy $A+z$ with $z\ne A$, the reduced equation becomes

$$
 \left[M-z-\frac{A+z}{2A(A-z)}D^\dagger D\right]u=0 .
$$

For a scalar constant load $m$ and plane wave of momentum $p$, $(A+z)p^2=2A(A-z)(m-z)$. Varying the energy can reveal the auxiliary component even when every at-energy gate agrees.

More generally write the blocks of a positive Hamiltonian minus $BI$ as $K,D^\dagger,D,\Delta$ with invertible self-adjoint $\Delta$. In finite dimensions elimination at detuning $z$ gives

```math
 C(z)=K-z-D^\dagger(\Delta-z)^{-1}D,\qquad
 -C'(0)=I+Q_*^\dagger Q_*,\qquad Q_*=\Delta^{-1}D .
```

The slope is the metric on the graph $`(u,-Q_*u)`$. Positivity of the original operator on that graph yields

```math
 \langle C(0)\rangle_u+B(\|u\|^2+\|Q_*u\|^2)\ge0.
```

A slope of exactly $-I$ on the entire space forces decoupling. Matching a kernel at one energy is a weaker demand. These observations are direct block elimination, a method related to [Feshbach's projection treatment](https://doi.org/10.1016/0003-4916(58)90007-1). The use of stationary correlations has a long history including [Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885). Neither reference is evidence that these examples occur in nature.
