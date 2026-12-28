# One fastest front, two acoustic speeds

[Guide](README.md) · [Exact check](front.py) · [Output](front.txt)

Suppose you can send a pulse on either of two channels and listen on either. Every pairing gives the same first possible arrival. Even if you ignore arrivals carrying a vanishing fraction of the probability, all four pairings still give the same fastest front. **Do all long waves then have one speed?** Here is a counterexample with local, reversible coupling.

R331 compares two acoustic sectors on a triangulated torus. Here we change the model to isolate the inference from propagation alone. We use the R336 reflection walk with two components per site on a square grid. We assume this stencil and these ports. We do not assume R336's incidence constraint, derive a spatial dimension, or identify a physical medium. This is a proof on paper with finite checks.

## A finite device

Take an $L\times L$ periodic grid, $L\ge3$, with two encoded amplitudes at each site. Put

```math
A_x=\frac1{16}\begin{pmatrix}4&1\\1&2\end{pmatrix},
\qquad A_y=\frac1{16}\begin{pmatrix}2&1\\1&4\end{pmatrix}.
```

Both matrices are positive definite with strictly positive entries. Their sum is at most $I/2$. Their commutator has upper right entry $4/256$, so no fixed change of channel basis splits the two directions into independent scalar walks.

Encode a two-vector at each site into five two-vector slots by the isometry $B$ with blocks

$$
\sqrt{I-A_x-A_y},\quad
\sqrt{A_x/2},\quad\sqrt{A_x/2},\quad
\sqrt{A_y/2},\quad\sqrt{A_y/2}.
$$

The first slot stays put. The involution $S$ exchanges each outgoing slot with the oppositely directed slot at the neighbouring site. One tick is the unitary $U=S(2BB^\dagger-I)$. Measure the encoded ports only at the end. With $\tau_j$ a one-step translation,

$$
T=B^\dagger SB=I-A_x-A_y+\tfrac12\sum_j A_j(\tau_j+\tau_j^{-1}).
$$

The encoded response $R_t=B^\dagger U^t B$ obeys $R_0=I$, $R_1=T$ and $R_{t+1}=2TR_t-R_{t-1}$. Indeed $UB=SB$ and $U^2B=2UBT-B$, giving the Chebyshev recurrence and commutation with $T$ by induction. Equivalently the output $u_t=R_t u_0$ solves

$$
u_{t+1}-2u_t+u_{t-1}
=\sum_j A_j(\tau_j+\tau_j^{-1}-2I)u_t .
$$

This is linear mixing through spatial differences.

## First arrival

Write $R_t(r)$ for the two-by-two block from the origin to site $r$. At any positive graph distance $m$ all earlier blocks vanish. Only the leading monomial $2^{m-1}T^m$ can reach the site at tick $m$. Thus

$$
R_m(r)=\tfrac12\sum_{\text{shortest paths}} A_{j_m}\cdots A_{j_1}.
$$

Each $j_i$ names the axis of the step. Every entry is strictly positive. All four port pairs therefore have the same exact first arrival, even on the finite torus. On the cover the reachable diamond grows by one step per tick. On an axis its rim amplitude is just $A_x^m/2$ or $A_y^m/2$, exponentially small. A second test addresses that concern.

## Two distinct long-wave speeds

In Fourier variables $T(k)=I-2M(k)$ with $M(k)=\sum_j A_j\sin^2(k_j/2)$. Away from $k=0$ modulo $2\pi$, the two eigenvalues of $M$ satisfy $0<\mu_-<\mu_+\le1/2$. Write $P_s$ for their projectors. The off-diagonal of $M$ is strictly positive, so every entry of either projector is nonzero. We have

$$
R_t(k)=\sum_{s=\pm}\cos(t\omega_s)P_s,\qquad
\omega_s(k)=2\arcsin\sqrt{\mu_s(k)} .
$$

For unit $\xi$ and $\epsilon\downarrow0$, the ratios $\omega_s(\epsilon\xi)/\epsilon$ tend to $c_s(\xi)$ where

$$
c_\pm(\xi)^2=\lambda_\pm(\xi_x^2 A_x+\xi_y^2 A_y)
=\frac{3\pm\sqrt{1+(\xi_x^2-\xi_y^2)^2}}{16}.
$$

Both frequencies appear in every original port pair. The speeds on an axis are $\sqrt{3\pm\sqrt2}/4$, on a unit diagonal $1/2$ and $\sqrt2/4$. The long-wave and large-time statements use the cover, equivalently growing finite grids with $L>2t$ for the pulse before it wraps.

## A shared front carrying measurable weight

Launch a unit input vector $b$ at the origin and analyse along a unit vector $a$. At tick $t>0$ the unconditioned encoded detection law on scaled positions is the subprobability

```math
\nu_t=\sum_{r\in\mathbb Z^2}|a^\dagger R_t(r)b|^2\,\delta_{r/t}.
```

For **any fixed** $a,b$, any unit normal $\xi$ and any $\delta>0$,

```math
\nu_t\{v:\xi\cdot v>c_+(\xi)+\delta\}\longrightarrow0,\qquad
\liminf_{t\to\infty}\nu_t\{v:\xi\cdot v>c_+(\xi)-\delta\}>0.
```

This specifies a projected front by the fraction arriving in a region. A threshold for one detector at one site is a different test.

**Proof of the velocity law.** With normalized area $dk/(2\pi)^2$ on the Fourier torus,

```math
\nu_t\ \Rightarrow\
\frac14\sum_{s=\pm,\ \sigma=\pm1}
\int |a^\dagger P_s(k)b|^2\,\delta_{\sigma\nabla\omega_s(k)}
\,\frac{dk}{(2\pi)^2}.
```

Indeed set $`F_t(k)=\sum_r a^\dagger R_t(r)b\,e^{ik\cdot r}`$. Fourier orthogonality gives the characteristic function at $\eta$ as the integral of $\overline{F_t(k)}F_t(k+\eta/t)$. Expand both cosines into signed phases. Matching phases converge to the stated terms by bounded convergence. For distinct phases factor off the oscillation with phase $t(\sigma'\omega_{s'}(k)-\sigma\omega_s(k))$. The remaining amplitude has an $L^1$ limit, smooth inside each open quadrant of $(-\pi,\pi)^2$, by the same first-order expansion away from the origin.

To see cancellation, use coordinates $(\sin^2(k_x/2),\sin^2(k_y/2))=\rho(h,1-h)$ inside each quadrant. Then $\mu_s=\rho\lambda_s$ with $\lambda_s$ the distinct positive eigenvalues of $hA_x+(1-h)A_y$. The derivative

$$
\partial_\rho\omega_s=\frac{\sqrt{\lambda_s}}{\sqrt\rho\sqrt{1-\rho\lambda_s}}
$$

is positive and strictly increasing in $\lambda_s$. Distinct signed phases always have different radial derivatives. After a smooth cutoff to a compact subset of the quadrant, integration by parts in $\rho$ gives $O(1/t)$. The discarded area can be arbitrarily small. This eliminates every cross term. Compact support of the pulse laws and uniqueness of characteristic functions give weak convergence.

**Proof of the front.** For a normalized eigenvector $w$ on either branch set $\alpha_j=w^\dagger A_j w$. Then $\sum_j\alpha_j\le1/2$. Differentiating the simple eigenvalue $\cos\omega_s$ of $T(k)$ gives $`\sin\omega_s\,\partial_j\omega_s=\alpha_j\sin k_j`$. Cauchy–Schwarz yields

$$
|\xi\cdot\nabla\omega_s|^2\sin^2\omega_s
\le\left(\sum_j\xi_j^2\alpha_j\right)\left(\sum_j\alpha_j\sin^2 k_j\right)
\le c_+(\xi)^2\sin^2\omega_s .
$$

The last step uses the Rayleigh bound and Jensen's inequality for $1-u^2$, since $\cos\omega_s$ is a weighted mean of $\cos k_x,\cos k_y,1$ with weights $\alpha_x,\alpha_y,1-\sum_j\alpha_j$.

Along $k=\epsilon\xi$ the fast directional derivative tends to $c_+(\xi)$ by the simple-eigenvalue expansion at small positive $\epsilon$. Thus an open set of wave numbers lies within any positive tolerance of the upper bound. For the original ports all projector entries are nonzero there. More generally each real eigenline of $hA_x+(1-h)A_y$ varies with $h$. If it repeated at two different $h$, both matrices would share the eigenline and commute. For fixed nonzero $a,b$ each can be orthogonal to at most one such line on a branch. Hence the open set has positive weight even for arbitrary fixed input and analyser. The open- and closed-set bounds for weak convergence now give the two claims.

## What distinguishes the two speeds?

A single neighbour test in the stated positive model already determines $A_j$. The four probabilities are the entrywise squares of $A_j/2$, giving

```math
p_x=\frac1{1024}\begin{pmatrix}16&1\\1&4\end{pmatrix},
\qquad p_y=\frac1{1024}\begin{pmatrix}4&1\\1&16\end{pmatrix}.
```

Taking twice the entrywise square roots recovers the matrices because their signs are specified. Without that input the probabilities alone lose phase information. A separate check is to launch a spatial Fourier mode, record the encoded response coherently over repeated runs, and resolve its two frequencies as the wavelength increases.

Run `python front.py` with standard Python 3. Integer arithmetic checks shortest paths and finite pulse weights. For example, at tick 64 the probability in channel 2 from channel 1 beyond $x/t\ge9/20$, between the two axis speeds, is about $0.00143$. Beyond $3/5$, faster than either axis slope, it is about $3.14\times10^{-9}$. These samples illustrate the tests. The limit follows from the argument above.

The lesson for a proposed common speed is precise. Observing the fastest arrival in every port leaves the slower mode undetermined. In this particular stencil, equality of the two slopes for every direction holds exactly when both $A_x$ and $A_y$ are scalar multiples of $I$. Necessity follows by testing the two axes. Sufficiency follows by substitution. That condition would remove the channel mixing here.
