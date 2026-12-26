# The exact range of rates a moving pair can carry

**Daniel John Murray · The Bounded Observer · R216 · Analytical draft for review**

[Guide](README.md) · [Dynamics and compactness](Motion.md) · [Algebra in Lean](Band.lean) · [Fixed-charge test](Pair.md) · [Radar prediction](Radar.md)

## 1 · Statement

Use the independent phase version $\ell=0$ of [Motion](Motion.md). It couples the two intensities attractively. Neither field has access to the other's absolute angle through this interaction. Fix any velocity $b$ in the common open interior. Call a pair admissible if both profiles are nonzero, have finite energy and solve the supplied equations in the form

$$
 \phi_i(t,X)=e^{i\omega_i t}U_i(X-bt),\qquad U_i\in H^1(\mathbb R^3;\mathbb C).
$$

The permitted **squared rate ratios** are exactly

$$
 \boxed{\quad m C(b)<\frac{\omega_2^2}{\omega_1^2}<\frac{C(b)}m,\qquad
 m=1-2\gamma,\quad C(b)=\frac{\tau_2(b)^2}{\tau_1(b)^2}.\quad} \tag{1}
$$

Every interior value occurs in a family of constrained minimizers stable as a set. Outside this open interval even unstable pairs of the displayed form are excluded. This theorem imposes no minimization on the exclusion direction. It says nothing about general time-dependent localized states, periodic breathing or externally forced systems.

## 2 · How the cone enters a local rate

Write $k_i=\omega_i H_i^{-1}w_i$. Direct multiplication gives $H_i^{-1}w_i=G_i^{-1}w_i/\tau_i^2$. Put $U_i=e^{-ik_i\cdot X}\psi_i$. The real coefficients multiply the two internal components in the same way. Substitution cancels the first spatial derivatives, leaving

$$
 -H_i:D_X^2\psi_i-2\gamma f_i\psi_i=(\omega_i^2/\tau_i^2-1)\psi_i,\qquad
 f_1=\frac{y(1+y)}{(1+x+y)^2},\quad f_2=\frac{x(1+x)}{(1+x+y)^2},
$$

with $x=|\psi_1|^2,y=|\psi_2|^2$. Testing each equation against its own profile gives $\omega_i^2/\tau_i^2>1-2\gamma$ since $0\le f_i<1$ and the profile is nonzero.

There is also an upper bound. Each $f_i$ is bounded by the other squared field, hence belongs to $L^{3/2}\cap L^2$ by $H^1$ embedding and interpolation. A constant invertible spatial change sets $H_i$ to the identity for this individual equation. A positive right-hand eigenvalue is impossible by [Koch and Tataru, Theorem 3 and assumptions A1–A2](https://math.berkeley.edu/~tataru/papers/em4.pdf#page=3). Here their long-range coefficient is the putative positive constant, their short-range term belongs to $L^2(\mathbb R^3)$ with vanishing tail, and their weighted condition holds with exponent parameter $1/4$ because the profile lies in $L^2$. Apply the theorem to each real component. Hence

$$
 m<\omega_i^2/\tau_i^2\le1 .
$$

This proves necessity in (1) including the exclusions at either endpoint. It uses an established spectral theorem. An individual equality at the upper bound need not be settled.

## 3 · Sufficiency

Take positive charge weights $l_1,l_2$ as in [Motion](Motion.md). Write $A=l_1^2/\tau_1^2,B=l_2^2/\tau_2^2$. At any trial multiplier $\omega$ set $\omega_i=\omega l_i$. For arbitrary data complete the velocity and spatial squares,

```math
\begin{aligned}
 2(F_b-\omega Q)=\sum_i\int \big(&|\pi_i+w_i\cdot\nabla\phi_i-i\omega_i\phi_i|^2+
 |\nabla\phi_i+i k_i\phi_i|_{H_i}^2\\
 &+(1-\omega_i^2/\tau_i^2)|\phi_i|^2\big)-2\gamma\int W .
\end{aligned} \tag{2}
```

The linear threshold is $\tau=1/\sqrt{\max(A,B)}$. Indeed at this value all the quadratic terms are nonnegative. A broad envelope in the vanishing-mass component alone, with its ramp and the velocity that sets the first square to zero, approaches that ratio. Its charge density is $l_i\omega_i|\phi_i|^2/\tau_i^2$ for a real envelope.

Fix $\omega=\tau$. Give the two components squared amplitudes $S(1-p),Sp$ with $`0<p<1`$, their respective ramps and minimizing momenta. In a flat region as $S\to\infty$, the condition that (2) be negative per unit intensity becomes

$$
 \max(A,B)\big(1-(1-m)p(1-p)\big)<(1-p)A+pB . \tag{3}
$$

If $A\ge B$, this is equivalent to $`A(1-m)p<B-mA`$. A positive $p$ below one exists exactly when $`mA<B`$. Interchange labels for $B\ge A$. Thus existence is equivalent to $`m A<B`$ and $`m B<A`$. For $l_1=1,l_2=\sqrt r$, these are exactly (1) for the proposed ratio $r$.

To get a finite trial first fix $S$ large enough to keep the strict gain. Use a cube of side $L$ and a smooth real unit-width cutoff outside it. The negative cost grows like $L^3$ and the layer costs at most a constant times $L^2$. The resulting charge is positive. Further amplitude scaling gives binding at all larger charges by [Motion §3](Motion.md). The minimizers rotate at the common multiplier times the chosen weights. This realizes the ratio exactly. The weights select a conserved constraint in an unchanged dynamical system. Their choice does not predict the ratio of an arbitrary preparation. [Pair](Pair.md) removes this tuning.

## 4 · What fails first?

For untilted speeds one and two, put $s=b^2<1$ along any line. Then $C=(1-s/4)/(1-s)$. A matched absolute rate is possible exactly when

$$
 s<\frac{4(1-m)}{4-m}=\frac{8\gamma}{3+2\gamma}.
$$

At $\gamma=1/4$ this is $s<4/7$. At $b=0.8$ the squared ratio must lie strictly between $7/6$ and $14/3$. The slower wave front has yet to be reached. A pair with different rates is still possible. This threshold concerns existence at each speed with freely chosen charges. It does not show what happens if an existing pair is accelerated.

The geometric mean of the two endpoints in (1) is precisely $C$. Their quotient is $1/m^2$. Thus changes in the centre isolate geometry in this family while the width in log coordinates isolates attraction. If the entire set of ratios is independent of motion on any open set, the two positive quadratics $\tau_i^2$ are proportional by polynomial identity. Each has global maximum one at its own drift. Proportionality forces identical drifts and matrices. The converse is immediate. This equivalence assumes invariance of the set, a stronger requirement than the existence of a stable record.

[Band.lean](Band.lean) checks the scalar square completion, the strict fraction test, rate comparisons and the cutoff. Its conditional theorem takes the two analytical implications above as inputs.
