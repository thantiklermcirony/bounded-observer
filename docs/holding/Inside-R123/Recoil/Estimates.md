[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Recoil/Estimates.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Uniform quantum estimates for a mobile support

[Receiver](README.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R123/Recoil/check.py) · [Pressure](Stress.md)

Throughout, the symbols of the receiver paper are used. These details establish the controlled large-mass approximation on the actual prepared packet. No norm bound on the momentum of arbitrary states of the field is assumed.

## 1. Stress and vacuum convention

For one complex species let $P_-=\mathbf1_{p<0}$. For a smooth increasing map $F$ acting by half densities, the transformed covariance of its vacuum is, with $h=F^{-1}$,

```math
 \sqrt{h'(x)h'(y)}\,P_-(h(x),h(y)).
```

The kernel off the diagonal has $P_-(x,y)=-i/(2\pi(x-y))$. Subtracting the reference kernel removes the delta term. The difference of the fractions, with the factor $-i/(2\pi)$ removed, is

```math
 \frac{\sqrt{h'(x)h'(y)}}{h(x)-h(y)}-\frac1{x-y}
 =\frac{x-y}{12}\{h,y\}+o(x-y),\qquad
 \{h,y\}=\frac{h'''}{h'}-\frac32\left(\frac{h''}{h'}\right)^2 .
```

Thus normal-ordered stress transforms by the homogeneous weight two rule and the additive term $`-\{h,x\}/(24\pi)`$ per species. The non-scalar term follows also by applying the half-density map to the symmetrically differentiated product of two fields before taking the coincidence limit. For a test velocity $r$ this gives

```math
 \mathcal U_F^\dagger T(r)\mathcal U_F
 = T((r\circ F)/F')-C\int r(y)\{F^{-1},y\}\,dy
```

on two species. Here $\mathcal U_F$ acts on Fock space. For $W H_0 W^\dagger$ use $F=G^{-1}$ in this formula and integrate by parts to get $C\int(G''/G')^2/2=C\int v'^2/(2v)$. The formula for $J$ admits the same treatment with speed $v^2$, adding the required finite constant. Its lower bound need only be finite.

For clarity on domains, one may begin with a compact spatial smearing and the symmetric point split of the derivative. The normal-ordered quadratic form on finite-particle test vectors has diagonal sign blocks given by the first-order operator and pair terms given by its off-diagonal blocks. For maps with derivatives constant outside finitely many compact intervals as used here, the transformed vacuum has finite excitation energy. One justification is to regularize the trace with $p\exp(-s p^2)$ and a broad compact spatial cutoff $\chi(x/R)$. The difference of the covariances is Hilbert–Schmidt by the estimate below, and its diagonal momentum-sign blocks are trace class by the finite excitation count. The off-diagonal momentum blocks of the cut-off multiplier have squared Hilbert–Schmidt norm bounded by a constant times $\int_0^\infty r^3R^2|\widehat\chi(Rr)|^2dr=O(R^{-2})$. Hence first letting $R$ grow leaves the two nonnegative particle and hole energy traces. In position space the subtracted kernel at separation $s'$ vanishes outside a midpoint set of length $O(1+|s'|)$ and is uniformly differentiable near zero. The differentiated Gaussian converges to the diagonal derivative above as $s\downarrow0$. The diagonal traces increase to the energy. This also works for the inverse maps.

For the unbounded generators used below there is a direct operator-domain check. On one rail, a real velocity equal to a positive constant outside a compact set has a one-particle generator with bounded Hilbert–Schmidt off-diagonal blocks when its derivative is sufficiently smooth. Removing these blocks leaves self-adjoint sign-diagonal generators with $H^1$ cores. More explicitly on a sign subspace their domain is the part of $H^1$ in that subspace. The diagonal pair of generators is a bounded perturbation of the first-order generator on the full one-particle space. The lifted diagonal generators give the free second-quantized flows. In this interaction picture the pair terms send an $n$-excitation vector to at most $n\pm2$ sectors with norm bounded by a constant times $(n+2)$ times the vector norm, by exterior multiplication and contraction. More directly for the domain statement, the finite-particle tridiagonal operator is essentially self-adjoint on finite sectors with the diagonal domains. Indeed, on any deficiency vector, taking the imaginary part after truncating through sector $n$ bounds the truncated norm squared by a constant times $(n+2)$ times the sum of squared norms in the four boundary sectors from $n-1$ to $n+2$. The component equation puts each component in its diagonal domain. A nonzero deficiency vector would violate summability by the harmonic series. The resulting operator generates the stated CAR action by its commutators with smeared fields, integrating on $H^1$ test functions. Bounded CAR fields on these functions preserve the generator domain by the same commutator on the core. Irreducibility fixes the implementer up to the scalar set by the vacuum expectation. Applied directly to the velocity $(r\circ F)/F'$ this calculation also justifies taking its square on the test states below. Finite $H^1$ vectors and one-pair kernels with finite first momentum norm are reached by core approximation.

## 2. Static vacuum error

For the interpolation $G_s(x)=x-s\delta b((x-a)/w)$, $0\le s\le1$, its single-particle anti-Hermitian logarithmic derivative is $L=-u\partial-u'/2$ with $u(G_s(x))=-\delta b((x-a)/w)$. The two off-diagonal blocks give

```math
 \|[P_-,L]\|_{\rm HS}^2=
 \frac{1}{24\pi^2}\int_0^\infty r|\widehat{u'}(r)|^2\,dr
 \le\frac{\|u'\|_2\|u''\|_2}{24\pi}.
```

Indeed the momentum kernel of $h_u$ is $(p+q)\widehat u(p-q)/(4\pi)$, with the Fourier transform unnormalized. At fixed $r=p-q>0$, $p>0>q$ gives $\int_0^r(2p-r)^2dp=r^3/3$. The zero-frequency part is irrelevant to the off-diagonal blocks. Changing variables gives $`\|u'\|_2\le\delta\sqrt{35/18}/\sqrt{mw}`$ and $`\|u''\|_2\le\delta\sqrt{40\pi^2/9}/(m^{5/2}w^{3/2})`$. Integrate the derivative of $U_{G_s}^\dagger P_- U_{G_s}$ and use the [Shale–Stinespring implementability criterion](https://www.esi.ac.at/preprints/esi059.pdf#page=5). The corresponding construction for other smooth increasing maps with constant translation tails uses the same interpolation with their own derivative bounds.

The expected particle-plus-hole count for $W^\dagger\Omega$ on the two species is at most $2(\delta/w)^2 C_m^2$. This follows by taking the two sign traces of the covariance relative to $P_-$, equal to the squared off-diagonal Hilbert–Schmidt norms. The nonvacuum probability is at most this count. Conjugation by $W$ and free invariance of the vacuum give the bound $2\sqrt2(\delta/w) C_m$ for $`\|(e^{-itH_v}-1)\Omega\|`$. We use $4(\delta/w)C_m$ in the readout.

## 3. A derivative bound with cancellation of the free wave number

Work in the support frame, writing $U=e^{-itH_v(0)}$ and $\chi_X=e^{iXH_0} A\Omega$. The frozen state is $U g(X)\chi_X$. Since $P\chi_X=H_0\chi_X$, where $P=-i\partial_X$, put

```math
 D_t=H_0-U^\dagger J(0)U=T(l)-c_t,\quad
 l=1-v(v\circ F_t),\quad
 c_t=\tfrac{3C}2\int v'^2-C\int v^2\{F_t^{-1},y\}\,dy.
```

This uses $F_t'=v(F_t)/v$ for the flow of $v$. The two products involving $P$ are
$$
 U^\dagger\mathcal D\psi_f=(Pg)\chi_X+g D_t\chi_X,\qquad
 U^\dagger\mathcal D^2\psi_f=(P^2g)\chi_X+2(Pg)D_t\chi_X+
 g\big(D_t^2+[D_t,H_0]\big)\chi_X .
$$
Here $[D_t,H_0]=i T(l')$. The cancellation of the free translation is important. Bounding the two derivatives of the initial pulse separately before cancellation would charge a large artificial recoil. For direct kinetics replace $J(0)$ by $H_0$, so $l=1-v/(v\circ F_t)$ and $`c_t=-C\int\{F_t^{-1},y\}\,dy`$. The same argument yields finite uniform bounds for that prescription. The numerical constants below apply to the corrected one.

### Bounds on the profile

Work in unit widths $w=\ell=L=1$. Let $a_1=4\pi\delta$, $a_2=32\pi^2\delta/3$, $a_3=32\pi^3\delta$. These bound the first three derivatives of $G'$ by elementary differentiation of the cosine profile. Define
$$
 v_1=a_1/m,\quad v_2=a_2/m^2+a_1^2/m^3,\quad
 v_3=a_3/m^3+4a_1a_2/m^4+3a_1^3/m^5 .
$$
They bound the corresponding derivatives of $v$ by differentiating with $d/dG=(1/G')d/dx$. For both $F_t$ and its inverse bound the first three derivatives by
$$
 t_1=1/m,\quad t_2=2v_1/m^2,\quad
 t_3=v_2(1+1/m)/m^2+6v_1^2/m^3 .
$$
Use $(\log F_t')'=(v'(F_t)-v')/v$. The support of $l$ has length at most $S=1+1/m$, since it lies in the union of the station and its preimage. For the inverse map the corresponding Schwarzian has the same support-length bound. Thus
$$
 |c_t|\le c_0=C\big(3v_1^2/2+S(v_2(1+1/m)/m+4v_1^2/m^2)\big).
$$
The product and chain rules bound $`\|l^{(j)}\|_\infty`$ by

```math
 \begin{aligned}
 l_0&=16\delta/3,\qquad l_1=v_1(1+t_1),\\
 l_2&=v_2+2v_1^2t_1+v_2t_1^2+v_1t_2,\\
 l_3&=v_3+3v_2v_1t_1+3v_1(v_2t_1^2+v_1t_2)+v_3t_1^3+3v_2t_1t_2+v_1t_3 .
 \end{aligned}
```

### Vacuum and localized pulse terms

The Fourier calculation of the previous section gives the following bounds for the two species. Only the pair creation block acts on the vacuum. Acting once more by $H_0$ multiplies its kernel by $p-q$. Thus

```math
 \|T(l)\Omega\|\le d_0=\sqrt{C S l_1l_2/2},\quad
 \|H_0 T(l)\Omega\|=\|T(l')\Omega\|\le d_1=\sqrt{C S l_2l_3/2}.
```

Indeed each species contributes $\int_0^\infty r^3|\widehat l(r)|^2dr/(48\pi^2)$ to the first squared norm. On this single particle-hole pair the diagonal sign blocks cost at most $2l_0 d_1+l_1d_0$ in norm since each absolute momentum is bounded by their sum. The reverse contraction costs at most $d_0^2$, creation of a second pair at most $2d_0^2$ by antisymmetrizing the product of two single-pair kernels on both particle and hole factors. Hence

```math
 \|T(l)^2\Omega\|\le 3d_0^2+2l_0d_1+l_1d_0 .
```

Write $u=4\pi^2/\sqrt3$, $s=2\pi/\sqrt3$, $p_1=k+s$, $p_2=k^2+2ks+u$. These last two bound the first and second pulse derivative norms. The support norms are $`\|Pg\|=s,\ \|P^2g\|=u`$. Endpoint vanishing of the envelope and its first derivative justifies the zero extensions. For $r_0=l_0p_1+l_1/2$, the single CAR field commutator costs at most $`\|h_l f\|\le r_0`$ by the canonical anticommutation relations. The double commutator uses $h_l^2 f$. For the two-field unitary and all its translates this bounds the first and second commutators with $T(l)$, and the first with $T(l')$, respectively, by
$$
 k_1=2r_0,\quad
 k_2=2(l_0^2p_2+2l_0l_1 p_1+l_0l_2/2+l_1^2/4+r_0^2),\quad
 k'=2l_1p_1+l_2 .
$$
If the pulse is on another rail the commutators vanish. Moving the local unitary past the two operators now gives

```math
 \begin{aligned}
 A_1&=d_0+c_0+k_1,\\
 A_2&=3d_0^2+2l_0d_1+l_1d_0+2c_0d_0+c_0^2+
      2k_1(d_0+c_0)+k_2+d_1+k',\\
 J_1&=s+A_1,\qquad J_2=u+2s A_1+A_2 .
 \end{aligned}
```

These bounds are independent of $X,t$ and of the memory branch. Orthogonality of the branches gives the same constants on the superposition. For this family they stay bounded as $k\to\infty$ because $\delta k$ stays fixed.

Finally the conserved energy above rest is bounded by
$$
 2\sqrt{k^2+s^2}+\frac{\delta^2}{24\pi m^2}\frac{40\pi^2}{9}+\frac{J_1^2}{2M}.
$$
The first term is the pulse. The second follows from the vacuum scalar using the derivative norm of $b'$. The pulse initially commutes with the station's localized energy perturbation. The third follows from the momentum estimate at zero. [Integer enclosures](../../../../papers/records-2026-12-25/Inside-R123/Recoil/check.py) round all positive square roots upward, use $3.14<\pi<22/7$, and bound the negative exponent of $m$ in the conservative direction.
