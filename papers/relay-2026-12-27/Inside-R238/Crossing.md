# A clock that writes a record without changing the light cone

**Daniel John Murray · The Bounded Observer · R238 · Main analytical draft for review**

[Guide](README.md) · [Reading the pointer](Reference.md) · [Propagation check](pulse.py) · [Formal scope](Checks.md)

## 1 · What problem this solves

In R237 a classical clock could read a high-frequency wave at a point. In its rate-coupled class the price was a change in the wave speed when the clock was adjusted. Here we change the physical question. Two incident waves have equal energy but carry opposite internal rotations. The sign is stored in a relative pointer phase. The clock, pointer, reference and incident fields are terms of one positive matter action coupled to Einstein gravity. All its classical matter characteristics have the metric light cone. There is a dynamical gate and a later interval in which a single comparison works. No prescribed switch in coordinate time is used.

For a comparison that removes an absolute handedness convention and writes the result to a flag, see [the two-record extension](Flag.md). The answer here is conditional. We choose a curved field-space metric, a compact spatial reduction and a state preparation. The sign is a conserved charge of a selected field, not the unknown material fraction of R237. The [separate calculation](Gravity.md) treats a rate-coupled gravitating comparison. The theorem here does not derive the matter action or quantize local gravity.

## 2 · Covariant starting point

Use signature $+---$, $8\pi G=c=1$, and scalar fields with Lagrangian $\frac12 g^{ab}h_{AB}\partial_a\phi^A\partial_b\phi^B$. The target line element is

```math
 h=d\chi^2+dR^2+ds_{\rm ref}^2+
   |dX+g_0(\chi)JX\,dR|^2+|dY|^2 .
```

Here $\chi\in\mathbb R$ is the moving clock and $R$ a pointer angle of period $2\pi$. The reference is a compact free scalar target, initially a unit circle with angle $S$. We will also use a round unit two-sphere or a product of unit circles. $X,Y$ are each real two-by-two arrays. $J$ rotates the first index by a quarter turn, $J(x_1,x_2)=(-x_2,x_1)$. Use the sum of squares on the arrays. This is a choice of internal metric. No measurement of cosmic curvature determines it.

The displayed sum of squares is positive definite. Its triangular change of coframe has determinant one. In the field equations the second-order coefficient is the target metric times the inverse spacetime metric. Multiplying by the inverse target metric leaves the wave operator on every component. The target connection gives first-derivative terms. The Einstein equations in harmonic coordinates have the same wave principal part with a source quadratic in first derivatives. This is a classical characteristic statement. It does not imply that all backgrounds are stable or that wave packets at different frequencies have identical transfer functions.

**Can the interaction be removed by relabelling?** In the field frame the rotation one-form is $A=g_0(\chi)dR$. Its curvature is $dA=g_0'(\chi)d\chi\wedge dR$. Under a rotation of the field basis $A$ changes by an exact form. A nonzero derivative cannot be removed this way. More intrinsically, choose the orthonormal horizontal vectors $\partial_\chi$ and $\partial_R-g_0 JX\cdot\partial_X$. Their bracket is the vertical vector $B=-g_0' JX\cdot\partial_X$. The metric connection has $\nabla_1e_2=B/2,\ \nabla_2 e_1=-B/2,\ \nabla_i e_i=0$ for these two directions, by the Koszul formula. Metric compatibility gives $\langle\nabla_2 B,e_1\rangle=|B|^2/2$ and the bracket of $B$ with $e_2$ is vertical. The horizontal sectional curvature is $-3|B|^2/4$. The target is genuinely curved wherever $B\ne0$. The observable below compares branches in the common uncoupled frames before and after the pulse.

## 3 · A consistent reduced classical sector

On a three-torus use periods $2\pi,L,L$ and $V=2\pi L^2$. Take

$$
 ds^2=e^{2\sigma}(\ell^2 d\lambda^2-dz^2)-T(d\xi_1^2+d\xi_2^2).
$$

Let $X=x(\lambda)\otimes(\cos Nz,\sin Nz)$, and similarly $Y=y(\lambda)\otimes(\cos Nz,\sin Nz)$. The remaining fields are homogeneous. $N$ is a positive integer. Axial differentiation acts only on the second index. Thus temporal and axial derivatives have zero target inner product, including the pointer connection. The stress is homogeneous, has zero momentum flux and equal transverse stresses. The array equations close since the axial second derivative multiplies by $-N^2$ and the first-index operation leaves the second index alone. The clock and pointer sources contract that second index to one. In the trace-reversed Einstein equation the transverse source vanishes, and the transverse equation is conservation of $\dot T/\ell$. These checks exclude an omitted longitudinal momentum constraint or an inhomogeneous matter source in this ansatz.

As in [the R236 lapse calculation](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R236/Reduction.md), the reduced Lagrangian per coordinate volume after the gravitational boundary term is

```math
 -\frac{\dot T\dot\sigma+\dot T^2/(4T)}{\ell}
 +\frac{T}{2\ell}\left(\dot\chi^2+\dot R^2+|\dot S|_{\rm ref}^2+
 |\dot x+g_0 Jx\dot R|^2+|\dot y|^2\right)
 -\frac{\ell T N^2}2(|x|^2+|y|^2).
```

Use canonical momenta per volume. Write $b=-p_\sigma=\dot T/\ell>0$, $L_x=p_x\cdot Jx$, and $E_{\rm ref}$ for half the squared norm of the reference momentum in the inverse metric, $h_{\rm ref}^{ij}p_i p_j/2$. In particular $p_R=T\dot R/\ell+g_0L_x$. On the area clock $t=T$ the constraint and reduced generator are

```math
 \begin{aligned}
 A&=\tfrac12 p_\chi^2+\tfrac12(p_R-g_0 L_x)^2+E_{\rm ref},\\
 h_w(t)&=\frac{|p_x|^2+|p_y|^2}{2t}+\frac{t N^2}2(|x|^2+|y|^2),\\
 0&=b p_T+b^2/(4T)+h_w(T)+A/T,\\
 H_b(t)&=b/(4t)+h_w(t)/b+A/(bt).
 \end{aligned}
```

The derivative at fixed canonical data gives $\sigma'=-1/(4t)+(h_w+A/t)/b^2$. The interaction and the reference both gravitate. The clock momentum evolves in the time $u=\log t/b$ according to $dp_\chi/du=(p_R-g_0L_x)g_0'L_x$. The charge $L_x$ is conserved. Reaction is present even though $A$ as a whole is constant.

## 4 · What is quantized

Use $\epsilon=\hbar/V$ and the reduced rule $p=-i\epsilon\partial$. Quantize the reference by its positive Laplace–Beltrami kinetic energy $-\epsilon^2\Delta_{\rm ref}/2$. In the other matter variables the field-space volume is constant, the rotation is divergence free and the square in $A$ needs no reordering. This fixes the reduced ordering. No curvature potential has been added. Use a normalized compactly supported packet of $b$ in $[0.9,1.1]$ with measure $db$. The self-adjoint dilation observable for longitudinal geometry is $D=-i\epsilon(b\partial_b+1/2)$ as in R236. We do not treat the momentum conjugate to positive $b$ as a self-adjoint translation on a half-line.

For fixed $b$ the two time-dependent isotropic oscillators preserve their rotation sectors exactly. Their propagator commutes with $A$ since $L_x$ generates rotations. The remaining evolution is exactly $\exp(-iu A/\epsilon)$. On each fixed momentum and rotation sector the clock generator is a free one-dimensional Laplacian plus a bounded real potential. This defines unitary evolution without an adiabatic replacement. Uniform estimates in $b$ pass to the direct integral.

Use one oscillator quantum of circular polarization $m=\pm1$ in $x$ and the opposite in $y$, prepared at $t=1$ with $L_x=\epsilon m,\ L_y=-\epsilon m$. The two inputs have equal energy and total internal rotation zero. The harmonic energy includes the vacuum. It is $4\epsilon N$ on these states. Indeed the two circular modes of each planar oscillator have occupation difference $m$ and energy $\epsilon N(n_++n_-+1)$. This also proves a necessary condition for this signed pair with initial wave energy per volume at most $E$,

$$
 V/\hbar\ \ge\ 4N/E .
$$

If one counts excitation above the two vacua only, the numerator is $2N$. Both conventions give the same growth. This is an energy lower bound for the specified preparation. Take $V/\hbar=N$, so $\epsilon=1/N$. The two pointer packets have momentum eigenvalues $s=\pm1$, hence integer labels $\pm N$. Use a balanced superposition. A joint preparation with the reference is also allowed as specified in [Reference.md](Reference.md). Preparing these excitations and their relative phases is a resource.

## 5 · A crossing that writes the sign

Choose one fixed interaction for every $N$,

```math
 g_0(\chi)=\frac{2\pi}3\sin^4(\pi\chi)\quad(0\le\chi\le1),
 \qquad g_0=0\ \text{elsewhere},\qquad
 G(\chi)=\int_{-\infty}^{\chi}g_0(v)\,dv.
```

Its full integral is $\gamma=\pi/4$. The incoming normalized clock is $e^{i\chi/\epsilon}f(\chi)$, with $f(\chi)=\sqrt{8/3}\sin^2(\pi\chi)$ on $[-1,0]$ and zero elsewhere. The vanishing of $f,f'$ at the endpoints puts it in $H^2$. Its mean kinetic energy is $\frac12(1+4\pi^2\epsilon^2/3)$. Initially the pointer has kinetic energy $1/2$ and the interaction is absent on the clock support. All these mean energy densities remain finite in this preparation family at fixed reference budget.

Remove the common pointer free phase and the commuting reference evolution. Put $k=sm$. The exact clock Hamiltonian and a comparison packet are

$$
 A_k=P^2/2-\epsilon k g_0+\epsilon^2g_0^2/2,
 \qquad
 w_k(\chi,u)=e^{i(\chi-u/2)/\epsilon}e^{ikG(\chi)} f(\chi-u).
$$

The force can change the clock. We keep it in $A_k$. Differentiation gives the exact residual after dividing out the two phase factors,

$$
 (i\epsilon\partial_u-A_k)w_k\ \longmapsto\
 \epsilon^2\left[\tfrac12 f''+ikg_0 f'+\tfrac i2 k g_0' f-g_0^2 f\right].
$$

The cancellation at order $\epsilon$ uses the motion of the clock packet. Its initial position is not a delta function. The residual norm is at most $28\epsilon^2$ because $`\|f'\|_2=2\pi/\sqrt3`$, $`\|f''\|_2=4\pi^2/\sqrt3`$, $`\|g_0\|_\infty=2\pi/3`$ and $`\|g_0'\|_\infty=\sqrt3\,\pi^2/2`$. Unitarity and integration of the residual give

```math
 \|\psi_k(u)-w_k(u)\|\le28u/N.
```

At every $2\le u\le3$ the entire comparison packet lies at $\chi\ge1$ and $G=\gamma$. Every $b$ in the support satisfies this condition throughout $2.2\le\log t\le2.7$. This is a range of allowed read times. It is not a requirement to trigger an interaction at one of those times. The phase for branch $s$ is then $e^{ism\gamma}$ on a common clock state. It is the integral of the rotation connection along the nominal pointer path $`dR=s\,du`$. Closing the two opposite paths in the uncoupled regions gives an integral $2\gamma$ independently of local frame choices.

For a balanced pair of branches the ideal pointer vectors for the two signs have inner product $\cos(2\gamma)=0$. This comparison is uniform in $b$, time in the interval and the two inputs. If the observer has the comparison basis, the probability of an incorrect answer is at most

```math
 \min\{1,(84/N)^2\}.
```

Indeed the norm estimate bounds the component orthogonal to the correct subspace. Failure of a joint demand that the clock also be past the gate obeys the same bound, since the same comparison vector lies in the joint success space. Rejected runs must count. A complete readout still needs a reference. [The next paper](Reference.md) specifies when an invariant measurement can reach this bound. For another pulse of fixed integral the ideal unrestricted probability becomes $(1+|\sin(2\gamma)|)/2$ with a residual constant depending on the profile. The selected area is a calibration. The equations do not choose $\pi/4$.

## 6 · A geometry that cannot see the sign

If the pointer is balanced and the reference is independent, tracing out the pointer leaves an equal mixture of clock evolutions with $k=+1$ and $k=-1$ for either sign. The wave factors also have identical overlaps between the evolutions at any two values of $b$ for the two inputs. Reflection of both planar oscillators interchanges their handedness and commutes with $h_w(t)$. Thus the reduced density kernel on $b$ is **exactly identical** for the two signs at every time. The statement extends to the opposite-momentum entangled comparison below because the two reference energies are equal. An initial correlation between the pointer branch and different reference energies could invalidate this symmetry.

This equality does not assert zero response to changing the apparatus. The comparison with the same clock but $g_0=0$ has a free-packet residual at most $2\pi^2\epsilon^2/\sqrt3$. Throughout the stated late read interval the actual state at a fixed input differs in norm from the free evolution with the ideal pointer phase appended by less than $119/N$. After tracing out the pointer this bounds the change in all remaining event probabilities. The common reference energy affects expansion independently of the sign.

## 7 · What an observer has been given

The interaction is local in the original field action. The reduction retains one coherent homogeneous pointer and one global pair of modes. This does not construct a local measurement of their phase by one spacetime event. At fixed $\hbar$, increasing $V$ can make the clock comparison inaccessible to a localized observer. The [network calculation](Network.md) treats a different access model. Both the clock packet and the coherent preparation of opposite rotor momenta are supplied. The dynamics writes a relative phase without an external switch. It does not by itself prepare the two branches or route a terminal bit.

The common light cone comes from a covariant wave-map action. The sign channel comes from the connection on its target and the charge of the wave. The argument leaves the choice of target, couplings, dimension, high-frequency access and quantization of omitted degrees of freedom open. For context on scalar maps coupled to gravity see [the Einstein wave-map equations in a different symmetry and dimension](https://arxiv.org/abs/1511.09371). No priority claim is made for the component methods.
