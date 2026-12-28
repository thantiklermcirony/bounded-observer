# What locality protects when excited levels cross

**Daniel John Murray · Bounded Observer · R312 · Paper argument for review**

[Guide](README.md)

**A uniform gap and local couplings can protect the small-pitch sign without identifying any excited state in one direction with a state in another.** They control the variation of the summed response. They do not set the first derivative of a mismatch between energy current and momentum. That derivative can be tested at a second, larger pitch or bounded by the size of the mismatch in each local term.

## 1 · Compare sums at the same preparation

Use the positive excitation energies $E$ above a fixed ground state, and the two transition identities $E\rho=kJ$ and $E\pi=kT_a$ along coordinate $a$ at signed pitch $k$. Write $\sigma=\sum_b T_b$ for the spatial trace at that momentum and $\delta_a=J-\pi$. The cost considered here is the mixed **intermediate-state** coefficient divided by $k^2$. The local second variation of the Hamiltonian is separate.

For operators $U,V$ let

```math
 K_p(U,V;q)=\mathrm{Re}\,\langle 0|U(q)^\dagger R^p V(q)|0\rangle,\qquad
 R=(H-E_0)^{-1}\text{ on the excited space and zero on the ground space}.
```

On a finite translation array use the Fourier sum of the local operators divided by the square root of the number of cells. All components use the same preparation, normalization and momentum convention. A spectral projection at an excited degeneracy includes the **whole** eigenspace. Define

$$
 A_a(k)=K_3(\sigma,T_a;k e_a),\qquad
 D_a(k)=K_2(\sigma,\delta_a;k e_a).
$$

Substitution in the mixed sum gives $C_a(k)=-2A_a(k)-2D_a(k)/k$. For a real standing wave average the two senses, so

$$
 \bar C_a(k)=-2A_a^+(k)-2D_a^-(k)/k,\qquad
 f^\pm(k)=(f(k)\pm f(-k))/2 .
$$

For individual senses this expression requires the even and odd parities respectively. A lattice difference with signed multiplier $\kappa(k)$ uses $\kappa$ in the identities. If the denominator is still $k^2$ the result becomes $-2(\kappa/k)^2[A_a^+(k)+D_a^-(k)/\kappa]$ for odd real $\kappa$. Bond offsets must be included consistently.

Only at zero momentum is a common comparison needed. Suppose $T_1(0),T_2(0),T_3(0)$ are the three components of one stress operator in the same finite system. Then

$$
 \sum_a A_a(0)=K_3(\sigma,\sigma;0)=S\ge0 .
$$

If the zero-momentum preparation and dynamics permute the axes with the stress components, $A_a(0)=S/3$ individually. Without that input the statement is about the axis average. Even cubic symmetry does not identify the longitudinal stress at a nonzero momentum with the transverse stresses there. Degenerate excitation labels play no role in these equations.

## 2 · A bound usable at nonzero pitch

Suppose the summed responses have derivative bounds $|A_a''|\le M_2$, $|D_a'''|\le M_3$. On finite periodic arrays it suffices that a common interpolation through the allowed momenta has these bounds. Section 4 supplies one. Put $d_a=D_a'(0)$. Taylor's formula gives

$$
 |\bar C_a(k)+2A_a(0)+2d_a|
 \le k^2(M_2+M_3/3).
$$

For exact current equality and $S>0$ this gives a strictly negative interval on symmetric axes. With $S=0$ it gives only a nonpositive limit under exact equality. In a family of growing arrays, a uniform negative interval needs a uniform positive margin. If the current mismatch vanishes at zero alone, the odd slope can still be nonzero.

Here are two ways to avoid measuring a tiny difference at the smallest nonzero pitch.

* If $|D_a'|\le M_1$, the possible excess above $-2A_a(0)$ is at most $k^2M_2+2M_1$. For an operator difference bounded in each cell, §4 makes $M_1$ proportional to that bound.
* At any accessible $h>0$ suppose $|\widehat D-D_a^-(h)|\le\epsilon$. Then
$$
 \left|\bar C_a(k)+2A_a(0)+2\widehat D/h\right|
 \le k^2 M_2+(k^2+h^2)M_3/3+2\epsilon/h .
$$

The second formula is valid at two different allowed modes on the **same** array. For $M_3,\epsilon>0$ balance the last two $h$ terms near $h=(3\epsilon/M_3)^{1/3}$, subject to the allowed range. A uniform small bound on $|D_a^-(h)|$ also works by taking $\widehat D=0$. Curvature control makes a uniform error tending to zero useful even when it is larger than the lowest pitch. If $k$ is the only measured mode, that advantage can disappear.

The derivative $d_a$ depends on the chosen interpolation on a finite grid. The second displayed test eliminates it, and uses no continuous pitch reading. The hypothesis on $\widehat D$ is an extra measurement or source calibration. The mixed cost alone does not supply it.

## 3 · An explicit finite-matrix bound

One sufficient representation is a supplied smooth family of nonnegative matrices $L(k)$ in a fixed physical basis, with zero spectrum separated from all positive levels by $g>0$. The matrices may be Bloch blocks when such blocks have actually been identified. Let $P$ project onto the zero levels and $F_p$ give the inverse $`p`$th power with zero omitted. Write $`K_j=\sup\|L^{(j)}\|`$. A contour of radius $g/2$ about zero has resolvent norm at most $2/g$. Differentiating its integral gives

```math
 \|P'\|\le 2K_1/g,\qquad
 \|P''\|\le 2K_2/g+8K_1^2/g^2 .
```

With $B=L+gP$ we have $F_p=B^{-p}-g^{-p}P$. Differentiating the inverse factors yields

```math
 \begin{aligned}
 \|F_p\|&\le g^{-p},\\
 \|F_p'\|&\le(3p+2)K_1/g^{p+1},\\
 \|F_p''\|&\le(3p+2)K_2/g^{p+1}
  +[8p+9p(p+1)+8]K_1^2/g^{p+2}.
 \end{aligned}
```

For example $`\|(B^{-1})'\|\le3K_1/g^2`$. Higher bounds follow by the same product rule. To bound the $`r`$th derivative of $\mathrm{Re}\langle u,F_p v\rangle$, sum $`\|u^{(i)}\|\|F_p^{(j)}\|\|v^{(l)}\|`$ weighted by $r!/(i!j!l!)$ over $i+j+l=r$. The source vectors and their derivatives need independent bounds. Neither internal level crossings nor arbitrary rotations inside an excited degeneracy enter. A sharp spectral selection cutting through those levels requires another gap or a smooth filter.

A finite array does not automatically supply such a family of blocks. A basis chosen by matching excited eigenstates at different momenta could put in the conclusion. Even in a smooth basis these norm bounds can grow with the volume. The next argument avoids that representation.

## 4 · Uniform bounds using local correlations

Here is a sufficient many-body setting. Assume a unique ground state and a uniform positive gap $g$. Use bounded local operators $U_x,V_y$, uniformly bounded support radii and a propagation estimate on a periodic array. Write $r$ for the cell distance and $\tau_t$ for Heisenberg evolution. Assume, for constants $c,\mu,v>0$ independent of the volume,

```math
 \|[U_x^\dagger,\tau_t(V_y)]\|
 \le 2\|U_x\|\|V_y\|\min(1,c e^{v|t|-\mu r}).
```

The prefactor absorbs fixed support radii. Bounded finite-range spin interactions with bounded local coordination provide bounds of this type. For the locality estimate and Gaussian separation of positive frequencies see [Nachtergaele and Sims, Theorem 1 and Lemma 1](https://arxiv.org/pdf/math-ph/0506030). The following constants are derived here for the inverse-energy moments. A constrained or unbounded field theory needs its own justification of these hypotheses.

For $p=2,3$ put

```math
 a_p=\frac{\Gamma(p/2)}{2\Gamma(p)},\qquad
 b_p=\frac{\Gamma(p/2)}{4\pi\Gamma(p)}
       \int_0^\pi\sin^{p-1}\theta\,d\theta .
```

For $r>0$ take $\alpha=gv/(\mu r)$ and define $B_p(r)$ as the smaller of $g^{-p}$ and

$$
 \left[2a_p\alpha^{-p/2}+(2/g)^p\right]e^{-g^2/(4\alpha)}
 +2b_p\alpha^{-p/2}\left[c e^{-\mu r/2}
                    +2^{p/2} e^{-\alpha\mu^2r^2/(8v^2)}\right].
$$

Set $B_p(0)=g^{-p}$. Then

```math
 |\langle0|U_x^\dagger R^p V_y|0\rangle|
 \le \|U_x\|\|V_y\| B_p(r).
```

**Proof.** For $b>0$ use

```math
 f_b(E)=\frac1{2\pi}\int_{\mathbb R}
   \frac{e^{-\alpha(b^2+t^2)}e^{itE}}{b+it}\,dt
 =e^{-bE}\int_0^\infty
    \frac{e^{-(z-E+2\alpha b)^2/(4\alpha)}}{\sqrt{4\pi\alpha}}\,dz .
```

Insert the Laplace integral for $1/(b+it)$ to obtain the second expression. Integrate $f_b$ against $b^{p-1}db/\Gamma(p)$ to form a frequency filter. For $E\ge g$ and $b\le E/(2\alpha)$ the missing Gaussian tail times $e^{-bE}$ is bounded by $e^{-E^2/(4\alpha)-\alpha b^2}$. For larger $b$ use $e^{-bE}\le e^{-E^2/(4\alpha)} e^{-bE/2}$. For $E\le-g$ the retained tail has the first bound at every $b$. The sum of the two uniform approximation errors for the desired positive and excluded negative frequencies is therefore at most the first term in $B_p$ before taking the minimum.

Apply this time filter to the ground-state expectation of the commutator. The forward order contains the positive frequencies and the reversed order the negative frequencies. The zero contributions cancel for a unique ground state. Each uniform spectral error costs at most $`\|U_x\|\|V_y\|`$ times that error by Cauchy–Schwarz. The absolute integral of the filter is bounded by $b_p\alpha^{-p/2}$ by polar coordinates on $(b,t)$. For $|t|\le\mu r/(2v)$ apply the propagation bound. Outside, use the trivial commutator bound, remove half the Gaussian at the threshold and integrate the rest with $\alpha/2$. This gives the second term. The trivial bound on $R^p$ finishes the proof.

**How to use the constants.** Suppose there are at most $N_r$ cells at integer distance $r$ from any cell, with a volume-independent polynomial bound. On a cubic torus one may use $N_r=(2r+1)^3$ for graph distance, a loose upper bound. For an allowed Fourier pitch use the shortest signed coordinate separation in the phase of each $x,y$ term, including fixed offsets bounded by $r_0$. This agrees exactly at the allowed pitches because the omitted whole periods contribute unit phases. Holding those representatives fixed between readings defines a trigonometric interpolation. An $`l`$th derivative costs at most $(r+r_0)^l$. Consequently the following is a volume-independent derivative bound,

```math
 M_{p,l}(U,V)=\sup_x\|U_x\|\,\sup_y\|V_y\|
   \sum_{r\ge0} N_r(r+r_0)^l B_p(r).
```

The Fourier normalization cancels the number of choices of the first cell. The series converges exponentially up to polynomial factors. Use $M_{3,2}(\sigma,T_a)$ for $M_2$ and $M_{2,1}(\sigma,\delta_a),M_{2,3}(\sigma,\delta_a)$ for $M_1,M_3$. The small local mismatch estimate requires a local operator for the difference in a common convention. If currents at distinct offsets have only nearly equal coefficients, their phase difference can itself contribute at first order. Bound the terms separately in that case.

The uniform estimates give control of variation within each array. They do not establish convergence of the zero-pitch response between arrays. They can fail with a closing gap, unbounded operator norms, increasing interaction range or a nonlocal spectral cutoff. They leave the local metric response outside the intermediate-state sum undetermined, as in R311.
