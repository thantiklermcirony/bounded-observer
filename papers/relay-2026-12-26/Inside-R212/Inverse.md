# Which measurements identify the remaining local dynamics?

[Guide](README.md) · [Action class](Dynamics.md) · [Signed deflection](Context.md)

Fix the contact geometry, an oriented orthonormal frame with consistent volume units, and calibrated coordinates for the $m$ field components. This result is conditional on membership in the classical action class of [Dynamics](Dynamics.md). It requires local preparation of arbitrary first derivatives at a specified field value and measurement of coordinate accelerations and spatial second derivatives at the same event.

## 1 · Count the settings

At a value $\phi$ use $a=\partial_t\phi$, $b_i=\partial_i\phi$. The measured vector $B=\partial_t^2\phi-\sum_i\partial_i^2\phi$ has the form

$$
 B(a,b_1,b_2,b_3)=h-\Gamma(a,a)+\sum_i\Gamma(b_i,b_i)+C(a,b_1,b_2,b_3).
$$

Here $h=-H^{-1}dU$, $\Gamma$ is the symmetric connection in the chosen coordinates, and $H(w,C(a,b_1,b_2,b_3))=d\omega(w,a,b_1,b_2,b_3)$. These are the Euler–Lagrange equations with an invertible time block. In particular $C$ is alternating in its four inputs.

* At zero derivatives obtain $h$.
* Put the spatial derivatives to zero. Take $a$ to be each component basis vector and each pairwise sum. Subtract each reading from $h$. The diagonal and polarized values determine $\Gamma$ in $m(m+1)/2$ settings.
* For each increasing four-tuple of component indices set the four derivatives to the corresponding four basis vectors. Subtract the known terms to obtain $C$. This needs $\binom m4$ settings. A reversal of the time derivative gives an independent check of the odd part.

Thus $1+m(m+1)/2+\binom m4$ vector readings **per field value** suffice to determine all local equations in this class. For five fields this is 21. It counts exact settings, without claiming optimality. It does not reconstruct arbitrary functions over a field chart from finitely many points. Uniform control over that chart would require further regularity and data.

## 2 · Does an action exist for the measured equations?

On a contractible chart assume smooth coefficient data. A symmetric connection alone need not be the connection of a positive metric. The following is a necessary and sufficient check, given the displayed dependence on derivatives.

Choose a positive-definite symmetric matrix $H_0$ at a base value. Require every parallel transport $P$ around a loop at the base to satisfy $P^T H_0 P=H_0$. Parallel transport is obtained by the linear ODE with coefficients $\Gamma$. Then along a path from the base to $\phi$ define

$$
H_\phi=(P^{-1})^T H_0 P^{-1}.
$$

The loop condition is exactly path independence, by concatenating a path and the reverse of another. The resulting metric is smooth by solving the transport equation along smoothly varying local paths. It is parallel by construction. Since the connection is torsion-free it is the Levi-Civita connection of this metric.

Require $\alpha(w)=-H(w,h)$ closed, and $F(w,a,b,c,d)=H(w,C(a,b,c,d))$ fully alternating in all five slots and closed. The local Poincaré lemma gives $dU=\alpha$ and $d\omega=F$ on the contractible chart. The resulting action has precisely the measured equations. Conversely any action in the class supplies every one of these identities. Failure of a single identity excludes the candidate metric. Failure for every positive $H_0$ excludes this class under the measurement premises.

## 3 · Five fields give a shortcut

There is usually a normalization ambiguity. Multiplying $H,U,\omega$ together by a positive constant preserves all the equations. An additive constant in $U$ and a closed addition to $\omega$ are invisible in these local field equations. Independent uncoupled blocks can have distinct scales.

For **five** fields a nonzero alternating force identifies the entire metric at one point up to a positive multiplier, even without energy readings. Choose a reference oriented volume $\epsilon$. Write $F=f\epsilon$. Build the matrix $M$ whose column $j$ is $(-1)^{j-1}C$ on the ordered four basis vectors with vector $j$ omitted, using indices from 1. Then

$$
 H M=f I,\qquad M=f H^{-1}.
$$

If $C\ne0$, a singular, nonsymmetric or indefinite $M$ is an immediate rejection of the model in these coordinates. Otherwise $M^{-1}$ with the sign chosen for positivity fixes $H$ up to a positive multiplier. For example $`H/H_{11}=M^{-1}/(M^{-1})_{11}`$. This determines the shape of the kinetic energy using deflections from a term that contributes **zero stress**. Where the consistency conditions hold, transport extends that one calibration across the connected chart, including regions where $C$ vanishes. A single independently calibrated kinetic energy at the base can fix the remaining scale.

If $H$ was supplied independently, only one nonzero basis four-tuple is needed to determine the scalar $f$. Thus 17 settings suffice in this special case. The additional four readings in the 21-setting version supply the missing metric information and checks. [The exact calculation](inverse.py) recovers a nondiagonal metric from signed accelerations, predicts other inputs and rejects a perturbed reading. Weak or nearly singular matrix signals make inversion sensitive to noise. Exact identifiability alone supplies no uniform error guarantee.
