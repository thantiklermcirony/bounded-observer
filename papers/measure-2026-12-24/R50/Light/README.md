# A light signal that gravity cannot decode

**R50 · Six independent Maxwell fields, a common evolving geometry and two local records**  
[Guide](../README.md) · [Quantum readout](Quantum.md) · [Envelope checks](check.py) · [Results](results.txt) · [Formal identities](Light.lean)

Choose two fair independent bits $d,e=\pm1$. Give the listener its entire early causal region and even the metric everywhere and at all times. Its best guess of $e$ still has probability one half. Later it receives $e$ directly in a pulse. All four preparations solve the **same classical equations** with identical total stress at every event. The information was in the polarization of incoming radiation outside the early region.

Use the torus, material and clock in [Clock](../Clock.md), replacing the six wave scalars by six independent Maxwell actions $`-\tfrac14\int\sqrt{-g}\,F_{\mu\nu}F^{\mu\nu}\,d^4x`$. Ordinary beams of one field would generally have cross terms. The number of species is a choice. Set the classical pointer momenta to zero. In $(s,{\bf x})$ the metric is $(b/\omega_i)^2\eta$. In four dimensions the volume factor cancels the two inverse metrics in the Maxwell action. For the general conformal result see [Côté, Faraoni and Giusti](https://arxiv.org/abs/1905.09968).

## 1. Light and gravity

Normalize $A$ by multiplying its coordinate components by $(2\pi)^{3/2}$ so the action uses $d\mu=d^3x/(2\pi)^3$. Put $\mathbf E=\partial_s\mathbf A-\nabla A_s$ and $\mathbf B=\nabla\times\mathbf A$. This electric sign convention gives
$$
 \mathbf E'=-\nabla\times\mathbf B,\qquad
 \mathbf B'=\nabla\times\mathbf E,\qquad
 \nabla\cdot\mathbf E=\nabla\cdot\mathbf B=0 .
$$
A beam on axis $i$ has phase $t=s+\epsilon x_i$ with $\epsilon=\pm1$, transverse electric vector $\mathbf E=V\mathbf p(t)$, $V=1200/R^2$ and $|\mathbf p|=1$. Take $`\mathbf B=\epsilon\,\mathbf e_i\times\mathbf E`$. Substitution solves all four equations. For a periodic polarization of zero mean one may use the periodic spatial potential $`V\int_0^t\mathbf p(v)\,dv`$ with $A_s=0$.

Its dimensionless energy density is $V^2$ and the spatial stress $V^2\delta_{jk}-E_j E_k-B_j B_k$ is $V^2$ along the axis and zero otherwise. Flux reverses with $\epsilon$. Use one independent field for each of the six oriented axes. Their total flux vanishes, their pressure is isotropic and equals one third of the density. This holds pointwise at every time. The total proper radiation energy in $H_0$ units is $6wV^2/b$. Thus for the [background material](../Clock.md) with $C=6$ the expanding Einstein solution obeys
$$
 h^2=(1+b^{-3})^2+\lambda b^{-4},\qquad
 \lambda=wV^2/N,\quad b'=b^2h/w,\quad b(0)=1 .
$$
The radiation obeys continuity and the other Einstein equations follow as in the scalar case.

Take $`0<R\le1/2`$ and even $N\ge10^{24}(0.5/R)^4$. Then $\lambda<10^{-15}$. To bound the scale at $s=\pi$, write $y=1/b$. Its slope is $-\sqrt{(1+y^3)^2+\lambda y^4}/w$. For $0\le y\le1$ this differs at fixed $y$ from the reference slope by at most $\lambda/w$, and decreases with $y$. Thus $y(s)$ stays within $\pi\lambda/w$ of the reference through $\pi$, with $b<1.26$. The clock can be programmed with $s(\sigma)=w\int_0^\sigma b(t)^{-1}dt$ from this common solution. Its gates require no knowledge of either bit. In this family the deadline is $s=\pi$. Exact doubling of volume takes place slightly earlier.

## 2. A polarization with four controls

Give five of the fields ordinary circular polarization in their transverse planes. In the remaining field take $t=s+x_1$. On the period $[-0.51,2\pi-0.51]$ insert four pulses of length 1.32.

| Index $j$ | Start | End | First component sign $a_j$ |
|---|---:|---:|---:|
| 0 | −0.51 | 0.81 | $d$ |
| 1 | 1.79 | 3.11 | $e$ |
| 2 | 3.11 | 4.43 | $-e$ |
| 3 | 4.43 | 5.75 | $-d$ |

At local time $v$ within a pulse take
$$
 (p_y,p_z)=(a_j\sin\theta(v),(-1)^j\cos\theta(v)).
$$
Use $S(x)=10x^3-15x^4+6x^5$. Set $\theta(v)=(\pi/2) S(v/0.01)$ for the first 0.01, keep it at $\pi/2$ through 1.31, and use $\theta(v)=\pi-\theta(1.32-v)$ on the final ramp.

In each unused gap turn once around the circle starting at the adjoining pole. On its first half turn through angle $\pi S(x)$ with $x$ the fractional time in that half, and on the second half use the antipode of the first. Each gap therefore integrates to zero. The pulses have antisymmetric $p_z$ and equal absolute areas in $p_y$ with the two compensating signs. All joins have two continuous derivatives and every polarization has unit length and zero mean.

**Why the early region cannot tell.** For fixed $d$ only pulses 1 and 2 change with $e$. Together they occupy $[1.79,4.43]$ modulo $2\pi$, outside the launch ball $|x|\le1.6R\le0.8$. Their combined potential increment vanishes. All local data in that ball are identical, even if all six fields and the material are available. Initial constraints, charges, and the whole subsequent metric are identical. The backward cones of all first-window interactions stay in that initial ball. This gives equality in the early region for the explicit histories with no appeal to a finite resolution threshold.

**What the receiver reads.** In the first window $|x|\le R$ implies $-0.5\le s+x_1\le0.8$. In the second it implies $1.8\le s+x_1\le3.1$. Both intervals lie on exact plateaus. Thus $E_y$ is $dV$ in the first and $eV$ in the second. In particular there is no need to estimate how close a partial Fourier series comes to either answer.

## 3. Which observable is inside the apparatus?

Use a material unit vector $e_y$ transverse to the beam along the second axis, transported at rest. One implementation uses a periodic material label $Y=x_2$ advected by a multiplier $J^\mu l_Y\partial_\mu Y$. Normalize its spatially projected gradient to define $e_y$. The multiplier can vanish on the passive solution. In the pointer action replace $\partial_\mu\phi$ in the sensitive channel by
$$
 \frac{(2\pi)^{3/2}}{\omega_i} F_{\mu\nu}e_y^\nu
$$
using the original unscaled field strength of the selected beam. This coupling is gauge invariant. For zero pointer momenta the term and its variations with respect to the other fields, metric and material frame vanish. Varying the pointer momentum itself gives, in conformal time,
$$
 X_j'=G_j(s)E_y/b .
$$
The factor $b^{-1}$ follows from the unit vector. At every point of the aperture the two values of $R^2 X_j/I$ have independent signs and magnitudes at least $1200/1.26>950$. The material element at the origin alone suffices classically.

## 4. A failure that identifies the assumption

If the kinetic term is multiplied by a variable scalar factor $Q(s)$, the source-free equation becomes $(Q\mathbf E)'=-Q\nabla\times\mathbf B$. The same traveling profiles leave residual $Q'\mathbf E$. Since $|\mathbf E|=V>0$, these profiles require $Q'=0$. Other dynamics may carry the bits using different solutions.

The [quantum calculation](Quantum.md) keeps the common metric fixed and includes nonzero pointer fluctuations. It does not prove identical metric histories in a theory where quantum fluctuations themselves gravitate. This example isolates the information a complete classical stress record discards.
