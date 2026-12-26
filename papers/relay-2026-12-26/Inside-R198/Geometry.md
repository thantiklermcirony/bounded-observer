# Does the common-speed argument survive without a charged particle pole?

**Daniel John Murray · The Bounded Observer · R198 · Conditional extension of R197**

[Guide](README.md) · [Spectral edge](Edge.md) · [New formal step](Edge.lean) · [Shared geometry](Common.lean)

**Yes for the following reduced model.** In R197 the charge needed a sharp spectral atom in a low open set. The usual inverse-square-root soft factor already made that impossible for a moving charge in its single-radiation block. Here the charged premise is a vanishing *inverse return* at a continuous spectral edge. The charge need not have any atom there. The radiation input still needs its stated low line or an equivalent determinant condition. We have not derived either physical premise from bounded observation alone.

## 1 · Matter hypothesis

Use [Edge](Edge.md), with the same analytic controls on the fixed law as in R197. More explicitly, along any straight path below the first speed contact require the bare scalar term, the candidate dispersion and the source factors after removal of $r^{-1/2}$ to be real analytic in total momentum, with local complex extensions through the contact. Require smooth dependence on directions and radius down to zero and locally uniform integrable bounds on the large-radius tails. A positive mass and rapidly decreasing analytic form factors suffice for the explicit linear vertex below. No other singular continuum or arbitrary rescattering is admitted.

Let $G_p$ be the scalar resolvent element at the charged input. In a nonempty open subcritical region assume

$$
 \lim_{\eta\downarrow0}1/G_p(E(p)+i\eta)=0.
$$

This is strictly more than observing the onset of the free continuum, which always begins at $E(p)$ in this subcritical model. With $V=r^{-1/2}g\Pi_u j$ the [edge calculation](Edge.md) makes the assumption equivalent to

```math
 f(p)=B(p)-E(p)-\int_{S^2}\int_0^\infty\frac{N(p,r,u)}{H_0(p,r,u)}\,dr\,du=0,\qquad
 N=|g|^2|\Pi_u j|^2 .
```

The weight in this integral is regular at zero because $r^2$, $r^{-1}$ and $1/r$ cancel. For a moving charge the eigenvector norm instead has a logarithmic divergence. Under the stated analyticity conditions $f$ is analytic locally in the subcritical region, using $H_0\ge1-|v|$. In a complex continuation use $`L^\#(z)=L(\bar z)^\dagger`$ for the conjugated factor. The opposite sign between $f$ and the inverse return at zero has no effect on the zero condition. For [Edge.low](Edge.lean) use the sequence of negative inverse returns.

## 2 · A speed contact gives a contradiction

Suppose $|v(p)|>1$ somewhere. From a point in the tested open set go to a nearest point of $|v|\ge1$. The contact is transverse because $\nabla |v|=(\nabla^2 E)v/|v|\ne0$ there. Use coordinate $t$ along the segment, increasing through contact. The function

```math
 H_0=1-\int_0^1 u\cdot\nabla E(p-\theta r u)\,d\theta
```

is strictly increasing in $r$ with derivative at zero $u^T\nabla^2 E(p)u/2>0$. At the first contact its only zero is at $r=0$ and $u=v$. Near that point $\partial_t H_0<-\gamma<0$. At $t+i\tau$ for sufficiently small positive $\tau$ the imaginary part is at most $-\gamma\tau/2$ there. Outside this patch the denominator is separated from zero, using monotonicity, compactness in angle, and the uniform bounds on the complex continuation. Therefore $f$ is holomorphic through an upper half-neighborhood connecting the two sides. The identity theorem would keep it zero.

Fix a real $t$ just above contact. For each direction in the cap $u\cdot v>1$, $H_0$ has one simple positive root $r_0$. The roots tend uniformly to zero as contact is approached. The imaginary part of $f$ on approach from above tends to

```math
 -\pi\int_{u\cdot v>1}
       \frac{N(p,r_0,u)}{\partial_r H_0(p,r_0,u)}\,du .
```

**The endpoint issue.** The radial weight here need not vanish at the cap rim. Use $x=H_0(t,r,u)$ in a small fixed patch. In this coordinate the denominator has the form $x-i\tau h+O(\tau^2)$ with $h$ bounded above and below by positive constants. Replacing the numerator by its real boundary value incurs at most $O(\tau\log(1/\tau))$ after integration. The imaginary kernel is bounded by a constant times $\tau/(x^2+\tau^2)$, with uniformly bounded integral on every truncated ray. Its integral converges to the ordinary interior factor $\pi$ at the simple root or to zero outside the cap. The rim is a circle of angular measure zero. Dominated convergence after radial integration gives the formula. For the complex limit the constant part of the real primitive at the radial endpoint grows at worst as $1+|\log|1-u\cdot v||$, integrable in angle. This follows by subtracting the smooth numerator at $x=0$ after local extension, freezing $h$ there and integrating the remaining constant explicitly. Errors from freezing $h$ are bounded by a constant times $`\int \tau |x|/(x^2+\tau^2)\,dx`$. The one-sided limit thus exists. This replaces the vanishing-weight argument valid for the regularized source.

At the rim the transverse current tends to a vector of length $|Q|\sqrt{|v|^2-1}$. A strip inside the cap therefore gives strict loss if the coupling is nonzero there. The negative imaginary part contradicts the analytic identity. This rules out $|v|>1$. In particular $d\cdot n+\sqrt{n^T A n}\le1$ along any unit ray by evaluating the specified gradient formula at large argument. No measurement there is required.

## 3 · The reverse direction still needs a second process

For clarity, here are sufficient assumptions for the unchanged R197 reverse argument. Let a transverse radiation input with two polarizations have an exact low line at $t$ on a radial interval below the free pair continuum of energies $E(p)+E(tn-p)$. Use the same analytic reduction and a nonzero smooth form factor near the test points. Assume the signed pair vertex is the same polynomial conserved charged current after external normalizations. In particular on the complex mass-shell diagonal at zero shifted frequency its spatial current is $2Q A p$. The basic linear vertex on signed legs $x,y$ has time component $Q(\epsilon_x+\epsilon_y)$ and spatial component $Q[(\epsilon_x+\epsilon_y)d+A(\mathbf x+\mathbf y)]$ where $\epsilon_x=x_0-d\cdot\mathbf x$.

If $d\cdot n+\sqrt{n^T A n}<1$, put $\Delta=(1-d\cdot n)^2-n^T A n>0$. The pair minimum crosses $t$ transversely at $2m/\sqrt\Delta$. The matrix determinant of the two bare levels minus the trial energy and the pair self-energy must continue to zero on the upper boundary above contact. Indeed the denominator at the isolated minimizing pair has negative parameter derivative there. The same upper-half-plane argument used in section 2 applies, now in regular coordinates normal to the compact energy surface. Its imaginary part is a positive multiple of the integrated squared pair amplitude with the sign fixed by the inverse convention. Thus a nonzero polarization must kill the amplitude at every point of each nearby open shell.

For orthonormal transverse $u_i$, put $a_i=A^{-1}u_i$ and $s_i^2=(\Delta t^2/4-m^2)/(a_i^T A a_i)$. Use the signed spatial legs $tn/2+s a_i,-tn/2+s a_i$ and signed energies $t/2+s d\cdot a_i,-t/2+s d\cdot a_i$ for $s=\pm s_i$. They satisfy the signed dispersion relations and have difference $(t,tn)$. Subtract the transverse currents at the two signs and divide by $2s_i$. Each resulting column is polynomial in $t$ since only even powers of $s_i$ remain. A common annihilating polarization makes the two-column determinant vanish throughout the interval. But at $t=0$ the signed legs coincide at the complex diagonal and the columns are $2Q u_i$. The determinant is $4Q^2\ne0$. This is impossible. A connected holomorphic extension of these differences to that same diagonal would suffice instead of polynomiality.

Both directions now give $d\cdot n+\sqrt{n^T A n}=1$. Take both signs of the three axes to conclude $d=0$ and unit diagonal entries. The three normalized pair sums determine the off-diagonal entries by polarization. In the radiation calibration, $A=I$. Undoing that calibration gives a common quadratic form and drift.

## 4 · Compatibility and limits

For $A=I,d=0$ and $m>0$ the linear vertex with a Gaussian cutoff provides a nonempty example. In the matter channel choose $B=E+S$ as in [Edge](Edge.md). The correction is locally analytic at every finite $p$. The quadratic form of $H-E$ is a completed square using $(W-E)^{-1/2}V$, which has finite norm. This gives positivity and the required resonance. The stronger vector $(W-E)^{-1}V$ need not have finite norm. In the radiation sector the pair gap is strictly positive. The analogous matrix correction gives the exact line there. A direct sum of the two blocks is a consistency example with designed bare matrices.

An arbitrary detuning removes the edge resonance while leaving the logarithmic coefficient of $X$ unchanged. Thus measuring the coefficient alone cannot prove the resonance hypothesis. An exact low interval is stronger than any finite list. Changing a bare law while preserving its values at finitely many points can preserve all those local fits. The reduced model contains one emission channel at a time. It does not include the full cloud of arbitrarily many soft photons, or derive the assumed free recoil and pair laws from one local interacting theory. Those distinctions remain central.
