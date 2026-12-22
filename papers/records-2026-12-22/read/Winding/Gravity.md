[All studies](../../ORDER.md) · [Original source](../../collection/Winding/Gravity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When clock comparisons select the Einstein equation

[Main result](README.md) · [The clock reading](Clock.md)

**The decisive assumption concerns what two observers can agree on.** Suppose equal readings of total matter density by different movers at the same event always give equal corrected clock readings. This forces a locally affine relation, with no choice of response function or matter rest frame in advance. To obtain one gravitational coupling, it suffices to match one nonzero density contrast on each link of a connected network of calibrations. Conservation then leaves a cosmological constant.

## 1. What the comparison requires

Work on a connected smooth four-dimensional Lorentzian region with signature $(-+++)$. At each event require a nonempty open patch of future unit timelike directions $u$ and two readings

```math
 D(u)=T_{ab}u^a u^b,\qquad C(u)=\mathrm{Ric}_{ab}u^a u^b .
```

Here $T$ is an independently specified symmetric **total** stress tensor, including any apparatus that gravitates. Using the curvature equation to infer $D$ would be circular. The [clock argument](Clock.md) supplies the second reading. For a timelike conserved projected current $p u$, let $\dot z=p>0$ along its flow and use proper time. With expansion $\theta$, acceleration $a$ and squared shear and vorticity given by full contractions,

```math
 C(u)=\{z,t\}+\theta^2/6-\sigma_{ab}\sigma^{ab}
       +\omega_{ab}\omega^{ab}+\nabla_b a^b .
```

Indeed $\dot p=-\theta p$ gives $`\{z,t\}=-\dot\theta-\theta^2/2`$, and Raychaudhuri gives the displayed correction. The divergence is the spacetime divergence. Proper-time calibration and information about nearby flow lines are real requirements.

For projections of the same matrix current, rank four of the traceless current as a map from tangent vectors to matrices suffices algebraically. The dual map then spans covectors at the event. Choose each projection constant in the internal frame on a neighborhood to retain conservation. Physical access to these projections still needs justification. If instead one changes gravitating probes between measurements, the underlying $T$ and geometry might change too.

## 2. The local result

At a given event assume only
$$
 D(u)=D(v)\quad\Longrightarrow\quad C(u)=C(v)
$$
for all velocities in the patch. If $D$ is constant there, say $d$, the quadratic form $T+d g$ vanishes on an open cone by rescaling. It vanishes identically. Likewise $\mathrm{Ric}$ is proportional to $g$. Such an event permits any slope.

Otherwise the attained densities contain an interval. Choose an attained $d$ with $Q=T+d g$ nondegenerate. This is possible since $\det(T+d g)$ is a polynomial with nonzero leading coefficient. Let $c$ be the common reading on that level and $P=\mathrm{Ric}+c g$. By rescaling, $P$ vanishes on the part of the $Q$-null cone whose directions normalize into the patch.

Take a vector $e$ on this part and a $Q$-null vector $n$ with $Q(e,n)=1$. To construct $n$, choose $b$ with $Q(e,b)=1$ and subtract $Q(b,b)e/2$. On the $Q$-orthogonal complement of their span take any $w$. For sufficiently small real $r$,
$$
 v(r)=e+r w-\tfrac12 r^2 Q(w,w)n
$$
is $Q$-null and still future timelike for $g$ with direction in the patch. The polynomial $P(v(r),v(r))$ vanishes. Its constant and linear coefficients give $P(e,e)=P(e,w)=0$. The fourth and third give $P(n,n)=P(n,w)=0$ by taking $Q(w,w)\ne0$ and extending by continuity. The quadratic coefficient gives $P(w,w)=P(e,n)Q(w,w)$. Polarizing proves $P=P(e,n)Q$ on the entire tangent space. Consequently,
$$
 \mathrm{Ric}=\kappa_x T+\lambda_x g,\qquad
 C(u)=\kappa_x D(u)-\lambda_x
$$
at event $x$. Here $\kappa_x$ denotes gravitational response per unit density, distinct from the kinetic coefficient in [the field action](Kinetic.md). The slope is unique wherever the density varies. Strict local increase gives $\kappa_x>0$. The proof never diagonalizes either tensor.

## 3. How much calibration must be shared?

Use events with nonconstant density as vertices. On each chosen edge $x,y$, require **one** pair of velocities at each end for which the signed density differences are the same nonzero number and the signed clock differences also agree. Then

```math
 \kappa_x\,\Delta D=\Delta C=\kappa_y\,\Delta D .
```

Matching small density differences is mathematically possible because each range contains an interval. Matching the clock differences in common physical units is the additional law. If the graph is connected by finite paths, every slope equals a single $\kappa$. At pure-trace events the same $\kappa$ can be used by adjusting $\lambda_x$. If all events are pure trace, the coupling is undetermined. A finite calibration network alone establishes agreement only on its vertices. A dense network can suffice by continuity.

Now $`\lambda=(\mathcal R-\kappa\,\mathrm{tr}_g T)/4`$ is smooth, where $\mathcal R$ is scalar curvature. Assume $\nabla^aT_{ab}=0$. The contracted Bianchi identity gives $d\lambda=d\mathcal R/2$, so $\Lambda=\mathcal R/2-\lambda$ is constant and
$$
 \boxed{G_{ab}+\Lambda g_{ab}=\kappa T_{ab}.}
$$
Conversely this equation gives $`C=\kappa D+\kappa\,\mathrm{tr}_g T/2-\Lambda`$. This explains why the shared comparison uses differences within each event. Even equal densities at different events can have different clock readings when the trace changes. Neither the numerical value of the coupling nor the cosmological constant follows from the comparison rule alone.

## 4. Where the inference fails

Take spatially flat expanding geometry with scale factor $a(t)=t>0$ and conserved comoving dust $T_{ab}=\rho_0 t^{-3}n_a n_b$, $\rho_0>0$. Here $n$ is the unit comoving velocity. We have $`\mathrm{Ric}_{tt}=0`$ and $`\mathrm{Ric}_{ij}=2g_{ij}/t^2`$. For $\gamma=-g(n,u)$,
$$
 D=\rho_0\gamma^2/t^3,\qquad C=2(\gamma^2-1)/t^2.
$$
All local equalities and strict orderings hold. The slope $2t/\rho_0$ varies. This counterexample tests the geometric inference with conservation alone. It is not presented as a solution of the matrix field action. More generally, isotropy alone can make the local equality test automatic for a perfect fluid.

Ten linearly independent velocity contractions can reconstruct a symmetric tensor in four dimensions. Ten numbers without a model of how readings depend on velocity cannot certify a rule over an open patch. A violating matched pair suffices to refute the proposed rule in the ideal setting. For finite precision one also needs a tolerance model. The algebra here assumes exact comparisons.

The geometric interpretation of Einstein gravity in terms of local volume changes has well-known precedents, including [Baez and Bunn, *The Meaning of Einstein's Equation*](https://arxiv.org/abs/gr-qc/0103044). This conditional argument separates the physical calibration hypothesis from the clock identity. No priority claim is made.
