# A packet, its phase and the effect of the cutoff

**R64 · Uniform propagation on the volume interval $1\le V\le2$**  
[Chapter](../README.md) · [Numerical checks](check.py) · [Transcript](results.txt)

A packet centered on a moving classical solution can keep its full quantum phase to leading order even while its width and orientation change. A phase comparison between two branches must include the overlap of their moving carriers. The difference of the classical actions alone can give a wrong answer.

We prove an $O(\sqrt h)$ **vector norm** bound for the Weyl prescription below, including a continuous convention for the complex amplitude. All estimates are uniform on a compact family of parameters, which may approach zero with $h$.

## 1. Reduced problem

Let $q=(u,r,\sigma)$ and $p=(p_u,p_r,P)$. The first two canonical momenta are $U/2$ and $2H/3$, where $H$ denotes the old anisotropy velocity. Use $\mathcal H$ for the Hamiltonian. Put

```math
 \begin{aligned}
 F&=(2-V)^3,\quad L=1/16,\quad M=15/16,\quad Q=3u^2/4+r^2,\\
 E&=M+F\left[L(1+Q)+(V-1)^2\beta\epsilon^4(3u/4-r/2)\right],\\
 (X,Y,Z)&=V^{4/3}\left(e^{-u+2r/3},e^{u+2r/3},e^{-4r/3}\right),\\
 D&=p_u^2+3p_r^2/4+P^2/2+
     k^2(X f_K^2+Y+Z)/2+V(E+B),\\
 \mathcal H&=\frac{2}{\sqrt3 V}\sqrt D,\qquad W=\sqrt{3D}.
 \end{aligned}
```

Here $k=\epsilon$, $f_K''=-K f_K$, $f_K(0)=1$, $f_K'(0)=0$, where primes denote $\sigma$ derivatives. Allow a smooth branch-dependent $B=B(V,u,r)$ without momentum dependence, including $`VB=a\,w(V)u`$ for signed $w$. In this example
$$
 \partial_a\mathcal H=\frac{w(V)u}{VW},\qquad
 \partial_p\mathcal H=\frac{(2p_u,3p_r/2,P)}{VW}.
$$
Take the expanding sign, initial data $q=0$, $p=(0,0,\epsilon)$ and the quantum equation $ih\partial_V\psi=\mathrm{Op}^W_h(b)\psi$ with $`0<h\le1`$. The symbol $b$ is a real, smooth, compactly supported continuation in phase space that equals $\mathcal H$ on a fixed neighborhood of all the trajectories. These are post-reduction assumptions. Weyl quantization of the root is one ordering prescription. Nothing here equates it with an operator square root or selects a constraint quantization.

### A common tube

The proof needs only a uniform positive root and bounded trajectories. For example take $0\le\epsilon\le1$, $|K|\le1$, $|\beta|\epsilon^4\le0.15$ on a compact parameter set. The series $\sum_{n\ge0}(-K)^n\sigma^{2n}/(2n)!$ makes $f_K$ smooth also at zero curvature. Since $|3u/4-r/2|\le\sqrt Q$, one has $E\ge M-0.15^2/(4L)>0.84$. It suffices, for example, that $|B|\le1/4$ on $Q\le1$, $1\le V\le2$ and the branch family have bounded derivatives there. Thus $D\ge V/2$ on this box. With a dot meaning $d/dV$, $\dot q=\mathcal H_p,\ \dot p=-\mathcal H_q$. The velocity formula gives

```math
 \left\|\frac{d}{d\log V}(\sqrt3\,u/2,r)\right\|\le1,\qquad
 |d\sigma/d\log V|\le\sqrt{2/3}.
```

Hence $\sqrt Q\le\log2<1$ throughout the interval by continuation. The force $-\partial_q D/(VW)$ is uniformly bounded there since the numerator has no momentum dependence. This bounds the momenta. A smooth compact bump equal to one on a slightly larger tube can be supported in the positive-root region. Extend by zero outside its support. Uniform symbol estimates below require common compact support and uniformly bounded derivatives of the cutoff family. Only the indicated volume interval is used.

## 2. Exact evolution and the Fourier estimate

Use $d=3$, $z=(q,p)$, $\rho=(\xi,\eta)\in\mathbb R^{2d}$ and

```math
 \widehat b(\rho)=(2\pi)^{-2d}\int e^{-i\rho\cdot z} b(z)\,dz,
 \qquad B_h=\mathrm{Op}^W_h(b)=\int\widehat b(\rho)U_h(\rho)\,d\rho ,
```

$$
 (U_h(\xi,\eta)v)(x)=e^{i\xi\cdot(x+h\eta/2)}v(x+h\eta).
$$
Here $B_h$ denotes the full quantized Hamiltonian, distinct from the material correction $B$. The translation and multiplier are unitary. Fourier inversion gives the Weyl midpoint kernel $`(2\pi h)^{-d}\int e^{i(x-y)\cdot p/h} b((x+y)/2,p)\,dp`$. The integrals defining operators above act on each $L^2$ vector. Each $`U_h(\rho)^*=U_h(-\rho)`$, so $B_h$ is bounded self-adjoint for real $b$. All moments $\int(1+|\rho|)^j|\widehat b|$ are uniformly finite. Indeed integrate by parts using $(1-\Delta_z)^m b$ with $2m>6+j$. This also works for every fixed parameter derivative under the same smoothness assumptions.

Consequently $V\mapsto B_h(V)$ is norm continuous by the same estimate on differences. For fixed $h$, iterating the integral evolution equation gives terms bounded by $`(|V-V_0|\sup\|B_h\|/h)^n/n!`$. The series converges and iteration of the difference gives uniqueness. The inner product is conserved by self-adjointness and backward evolution gives the inverse. In particular, if $\Phi$ starts at $\psi(1)$ and has residual $\mathcal E=(ih\partial_V-B_h)\Phi$, integration in this unitary frame gives

```math
 \|\psi(V)-\Phi(V)\|_2\le h^{-1}\int_1^V\|\mathcal E(s)\|_2\,ds .
 \tag{1}
```

Use the **anchored carrier**
$$
 (T_{z,h}v)(x)=h^{-d/4} e^{ip\cdot(x-q)/h}v((x-q)/\sqrt h).
$$
It is unitary by substitution. Direct multiplication gives

```math
 T_{z,h}^*U_h(\rho)T_{z,h}=e^{i\rho\cdot z}U_1(\sqrt h\,\rho).
```

Write $`D_y=-i\nabla_y`$ and $`A_\rho=\xi\cdot y+\eta\cdot D_y`$. On Schwartz functions the explicit formula for $`U_1(t\rho)`$ has derivative $`iU_1(t\rho)A_\rho`$. Taylor expansion in this single real parameter gives

```math
 T_{z,h}^* B_h T_{z,h}v=
 \sum_{j=0}^m h^{j/2}\mathcal Q_j v+\mathcal R_m v,\qquad
 \mathcal Q_j=\frac1{j!}\int \widehat b(\rho)e^{i\rho\cdot z}(iA_\rho)^j\,d\rho ,
```

```math
 \|\mathcal R_m v\|_2\le
 \frac{h^{(m+1)/2}}{(m+1)!}\int |\widehat b(\rho)|\,\|A_\rho^{m+1}v\|_2\,d\rho .
 \tag{2}
```

For instance $\mathcal Q_0=b(z)$, $\mathcal Q_1=b_q\cdot y+b_p\cdot D_y$. More generally the $\mathcal Q_j$ are exactly the Weyl-ordered homogeneous Taylor terms at $z$. Expand $(iA_\rho)^j$ as ordered words without commuting the factors. Every coefficient integrates to the corresponding derivative of $b$ at $z$. Thus no global choice of the symbol enters these polynomials. For a bounded family of Schwartz functions the right side of (2) is uniformly $O(h^{(m+1)/2})$ by the moment bound.

## 3. The moving Gaussian including its argument

Along the classical path, put
$$
 A=\mathcal H_{qq},\qquad C=\mathcal H_{pp},\qquad
 R=\mathcal H_{pq},\qquad
 \mathcal Q_2=\tfrac12 y^TAy+
 \tfrac12\left[(Ry)\cdot D_y+D_y\cdot(Ry)\right]+\tfrac12 D_y^T C D_y .
$$
The second mixed term differentiates the product. Let $Z_0=Z_0^T$ have positive definite imaginary part, fixed or in a compact subset of these matrices. $Z_0=iI$ gives the standard unsqueezed initial state. Evolve complex matrices $\mathsf X,\mathsf Y$ from $I,Z_0$ at $V=1$ by
$$
 \dot{\mathsf X}=R\mathsf X+C\mathsf Y,\qquad
 \dot{\mathsf Y}=-A\mathsf X-R^T\mathsf Y .
$$
These symbols are distinct from the scale factors $X,Y,Z$. The linear system has bounded coefficients and its solutions are uniformly bounded by the integral inequality for their norms. Differentiation cancels all terms in the two identities

```math
 \mathsf X^T\mathsf Y-\mathsf Y^T\mathsf X=0,\qquad
 \mathsf X^*\mathsf Y-\mathsf Y^*\mathsf X=2i\,\mathrm{Im}\,Z_0 .
```

The second gives $`\|\mathsf X v\|\|\mathsf Y v\|\ge v^*\mathrm{Im}\,Z_0 v`$. Thus $\mathsf X$ has uniformly bounded inverse, even when the analogous real ray projection would focus. Put

```math
 Z_c=\mathsf Y\mathsf X^{-1},\qquad
 \ell(V)=\int_1^V\mathrm{tr}(R+C Z_c)\,ds .
```

Then $Z_c$ is symmetric, $`\mathrm{Im}\,Z_c=\mathsf X^{-*}\mathrm{Im}\,Z_0\mathsf X^{-1}`$ is uniformly positive, and $\exp\ell=\det\mathsf X$ by differentiating the determinant. Use

```math
 g(V,y)=\pi^{-d/4}(\det\mathrm{Im}\,Z_0)^{1/4}
 \exp\left(-\ell(V)/2+i y^T Z_c(V)y/2\right).
 \tag{3}
```

In particular its scalar phase is $`-\mathrm{Im}\,\ell/2`$, anchored at zero. Replacing this by a principal square root at the endpoint could change the sign. The determinant identity and Gaussian integration give unit norm. Bounded coefficients and a uniform Gaussian tail bound every fixed polynomial moment of every derivative.

Indeed $\dot Z_c=-A-R^TZ_c-Z_c R-Z_c C Z_c$. On $g$ one has $D_y g=Z_c y g$ and $`D_j D_k g=((Z_c y)_j(Z_c y)_k-i(Z_c)_{kj})g`$. These identities give $i\partial_V g=\mathcal Q_2 g$ including the constant term $-i\mathrm{tr}(R+C Z_c)/2$. No assumption about a global propagator for unbounded quadratic symbols is needed.

## 4. Error theorem and branch comparison

Define the action with $S(1)=0$ and the approximate state

```math
 S(V)=\int_1^V[p\cdot\dot q-\mathcal H(s,z)]\,ds,\qquad
 \Phi(V)=e^{iS(V)/h}T_{z(V),h}g(V).
```

**Claim.** The exact solution with $\psi(1)=\Phi(1)$ satisfies

```math
 \sup_{1\le V\le2}\|\psi(V)-\Phi(V)\|_2\le C_*\sqrt h .
 \tag{4}
```

Constants may depend on the bounded classical tube, width family and uniform cutoff norms, not on $h$ or the chosen member of the parameter family.

To prove this, apply $ih\partial_V$ to the ansatz and remove the common unitary prefactor. The result is
$$
 \left[-\dot S+p\cdot\dot q+
 \sqrt h(-\dot p\cdot y+\dot q\cdot D_y)\right]g+ih\partial_Vg .
$$
The terms of orders $1,\sqrt h,h$ agree exactly with $\mathcal Q_0,\mathcal Q_1,\mathcal Q_2$ by the action, Hamilton equations and (3). The remaining residual has norm at most $h^{3/2}$ times

```math
 \frac16\int |\widehat b(V,\rho)|\,\|A_\rho^3 g(V)\|_2\,d\rho .
```

Its uniform supremum can be used for $`C_*`$ in (4) by (1). In particular the estimate controls the phase in vector norm, beyond convergence of energy or position distributions. It gives no small numerical error at a named finite $h$ without a bound on this constant.

For two fixed compact continuations with the same second-order data along the trajectory, their leading packets coincide. Subtract (4) for an $O(\sqrt h)$ bound between exact states. Agreement on an open tube gives a stronger all-orders statement below.

### Conventions and what survives in an overlap

A carrier using $p\cdot(x-q/2)$ instead of $p\cdot(x-q)$ needs the action $S-p\cdot q/2$ for the same vector, including its initial phase. In its derivative the expression $p\cdot\dot q$ becomes $(p\cdot\dot q-q\cdot\dot p)/2$.

For two trajectories with indices $a,b$, write $\Delta q=q_a-q_b$, $\Delta p=p_a-p_b$, $\bar p=(p_a+p_b)/2$ at the observation volume. Define the symmetric displacement
$$
 (\mathcal W(d,e)v)(y)=e^{ie\cdot(y-d/2)}v(y-d).
$$
With the inner product linear in its second slot, substitution gives
$$
 \boxed{
 \langle\psi_b,\psi_a\rangle
 =e^{i(S_a-S_b-\bar p\cdot\Delta q)/h}
 \langle g_b,\mathcal W(\Delta q/\sqrt h,\Delta p/\sqrt h)g_a\rangle
 +O(\sqrt h).}
 \tag{5}
$$
This is valid even if the two packets are widely separated in width units. Translation by $d$ changes a Schwartz vector by at most $`|d|\,\|\nabla g\|_2`$ in norm. For the combined displacement differentiate $\mathcal W(td,te)$ from $0$ to $1$ to get

```math
 \|(\mathcal W(d,e)-I)g\|_2
 \le |d|\|\nabla g\|_2+|e|\|y g\|_2 .
```

Therefore the second factor tends to one for approaching widths and scalar Gaussian phases if $|\Delta z|=o(\sqrt h)$. For $O(\sqrt h)$ separations the exact factor in (5) can matter.

### Closed overlap when centers return but widths differ

Let $Z_a,Z_b$ here denote the final complex widths $Z_c$ of the two branches. Use $d=\Delta q/\sqrt h$ and $e=\Delta p/\sqrt h$ in this subsection, where the spatial dimension is always three. Put

```math
 L_j=\mathrm{Im}\,Z_j,\quad R_j=\mathrm{Re}\,Z_j,\quad
 D=-i(Z_a-\overline Z_b),\quad v=e-Z_a d .
```

In particular $`\mathrm{Re}\,D=L_a+L_b>0`$. For the factor in (5), direct integration gives

```math
 \begin{aligned}
 \langle g_b,\mathcal W(d,e)g_a\rangle
 &=\frac{2^{3/2}(\det\mathrm{Im}\, Z_{0a}\det\mathrm{Im}\, Z_{0b})^{1/4}}
         {\sqrt{\det D}}\\
 &\quad{}\times\exp\left[
 -\frac{\ell_a+\overline\ell_b}{2}
 +\frac i2(d^T Z_a d-e^T d)-\frac12 v^TD^{-1}v\right].
 \end{aligned}
```

The transpose on $v$ is bilinear. The square root is continued from the identity along $D_t=(1-t)I+tD$, $0\le t\le1$. More explicitly take $`\exp(\frac12\int_0^1\mathrm{tr}(D_t^{-1}(D-I))\,dt)`$. To check the integral, the product of the two packets has variable exponent $-y^TDy/2+i v^Ty$. At zero source integrate by parts to see that the unnormalized matrix of second moments for $D_t$ equals $D_t^{-1}$ times the integral. Differentiation in $t$ gives precisely the inverse square root. Next scale $v$ by $s$. Integration by parts gives first moment $isD^{-1}v$ times the integral, hence logarithmic factor $-s^2v^TD^{-1}v/2$. The positive real part ensures integrability at every step.

There is also a real-valued test of the contrast. Put $`B_*=(L_a+L_b)/2`$ and

```math
 S_*=B_*^{-1/2}(L_a-L_b)B_*^{-1/2}/2,\qquad
 T_*=B_*^{-1/2}(R_a-R_b)B_*^{-1/2}/2 .
```

For a phase-space vector $\zeta=(y,\xi)$ define the positive quadratic form
$$
 G_j[\zeta]=y^TL_j y+(\xi-R_j y)^TL_j^{-1}(\xi-R_j y) .
$$
Then for $s=(d,e)$ the squared modulus is

```math
 \boxed{
 |\langle g_b,\mathcal W(d,e)g_a\rangle|^2
 =\sqrt{\frac{\det(I-S_*^2)}{\det(I+T_*^2)}}
 \exp\left(-\min_\zeta\{G_b[\zeta]+G_a[\zeta-s]\}\right).
 }
```

For zero displacement the previous formula gives $8\sqrt{\det L_a\det L_b}/|\det D|$. Factoring out $`B_*^{1/2}`$ gives the determinant ratio displayed here. To verify the displacement factor, take

```math
 W_g(y,\xi)=(2\pi)^{-3}\int e^{-i\xi\cdot v}
 g(y+v/2)\overline{g(y-v/2)}\,dv .
```

Integration of the Gaussian gives $\pi^{-3}e^{-G_j[\zeta]}$ and a displacement translates this by $s$. Fourier inversion in the product of two such transforms pairs $v$ with $-v$. Changing variables to $y\pm v/2$ then yields $(2\pi)^3\int W_f W_g=|\langle f,g\rangle|^2$. Completing the positive square in the product integral leaves exactly the minimum in the exponent. In particular $`|S_*|_{\rm op}<1`$, and if $`|S_*|_{\rm op}\le \alpha<1`$, $`|T_*|_{\rm op}\le\gamma`$, the squared contrast is at least
$$
 \left(\frac{1-\alpha^2}{1+\gamma^2}\right)^{3/2}
 \exp\left[-(G_a[s]+G_b[s])/4\right]
$$
by testing $\zeta=s/2$. These formulas concern the approximating packets. The exact overlap still carries the additive error of (5). Even an exact return of classical centers leaves a finite loss if the limiting widths differ.

### Parameter derivatives

All statements about derivatives apply on a smooth compact parameter family with the indicated bounds on a neighborhood. A finite family of distinct curvature choices can alternatively use the maximum of the constants. Difference quotients of the classical integral equation converge to the solution of the variational equation: Taylor's formula leaves an error bounded by the parameter increment times a uniform second-derivative bound after the first Lipschitz estimate. The integral inequality for the linearized system sends this error to zero. Repetition gives each higher derivative, with an inhomogeneous term formed from lower ones. This also applies to $\mathsf X,\mathsf Y,S,\ell$ by their equations and uniform inverse estimate. Differentiating (3) then gives bounded Schwartz seminorms for any fixed number of parameter derivatives. In particular the factor $\langle g_b,g_a\rangle$ is $1+O(|a-b|)$ for nearby parameters of one smooth family.

For a scalar parameter $a$, variation of $S$ and integration by parts give the exact identity

```math
 \partial_a S=
 [p\cdot\partial_a q]_{1}^{V}
 -\int_1^V\partial_a\mathcal H(s,z(s))\,ds ,
 \tag{6}
```

where the last derivative is at fixed phase point. Both bulk path terms cancel by Hamilton's equations. For parameter-independent initial data and $a,b$ close, Taylor expansion at $m=(a+b)/2$ yields

```math
 S_a-S_b-\bar p\cdot\Delta q
 =-(a-b)\int_1^V \partial_m\mathcal H_m(s,z_m(s))\,ds+O(|a-b|^3).
```

One must divide the remainder by $h$ before neglecting it in a phase. The exact evolution is smooth for fixed $h$ by the integral equation and bounded symbol derivatives. Uniformly bounded parameter derivatives of the full quantum state as $h\downarrow0$ are neither assumed nor implied by (4).

## 5. Stronger cutoff statement and limits

There is a direct way to see why distant changes of the symbol do not enter any fixed order of this approximation. For any fixed integer $N\ge0$, replace $g$ in $\Phi$ by $\sum_{n=0}^N h^{n/2} g_n$, $g_0=g$. Use $g_n(1)=0$ for $n>0$ and solve
$$
 (i\partial_V-\mathcal Q_2)g_n
 =\sum_{j=3}^{n+2}\mathcal Q_j g_{n+2-j}.
$$
This is a finite system. Write $g_n=P_n(y)g$ with $\deg P_n\le3n$. After division by $g$ the left side is
$$
 i\partial_VP_n+i[(R+C Z_c)y]\cdot\nabla P_n+
 \tfrac12\sum_{j,k}C_{jk}\partial_j\partial_k P_n .
$$
It preserves that degree bound. Each term on the right divided by $g$ has degree at most $j+3(n+2-j)\le3n$. Induction and integration of the linear coefficient equations give existence and uniform bounds on these polynomials, hence on all fixed Schwartz seminorms of $g_n$. Apply (2) with $m=N+2$ to the sum. Terms through $h^{(N+2)/2}$ cancel, leaving an $O(h^{(N+3)/2})$ residual. Equation (1) bounds the vector error by $O(h^{(N+1)/2})$.

If two smooth compact cutoffs agree on the classical tube, every polynomial in this construction agrees. Choosing $N$ for each desired power gives an exact-state difference $O(h^j)$ for each fixed $j$. No convergence of the formal expansion or exponentially small estimate is asserted. This does not compare with an arbitrary unbounded self-adjoint extension of an uncut symbol. It also does not cover a cutoff shrinking onto the packet without uniform derivative bounds.

**Ordering is different from cutoff.** For example a real compact symbol correction $h b_1$ instead multiplies the leading packet by $`\exp(-i\int_1^V b_1(s,z(s))\,ds)`$, as follows from (2) with $m=0$ applied to $b_1$. The remaining residual is still $O(h^{3/2})$. Thus the principal classical flow alone does not determine every branch phase.

**Why the square-root error is natural.** In one coordinate take the multiplication Hamiltonian $\sin x$ and a centered Gaussian $\pi^{-1/4}h^{-1/4}e^{-x^2/(2h)}$. After duration one the exact and quadratic approximations differ only by their factors $e^{-i\sin x/h}$ and $e^{-ix/h}$. After $`x=\sqrt h\,y`$ the norm of their difference divided by $\sqrt h$ tends to

```math
 \frac16\sqrt{\int_{\mathbb R}y^6e^{-y^2}\,dy/\sqrt\pi}=\frac{\sqrt{15/8}}6 .
```

Indeed $|x-\sin x|\le |x|^3/6$ gives an integrable squared bound. The same example works in three dimensions by adjoining two inactive coordinates. Although the sine itself lacks compact support, its Fourier transform is a sum of two point masses with all absolute moments finite, so the argument of (2) and the polynomial expansion hold verbatim with finite sums. Compactly cutting it off on a neighborhood of the path $q=0,\ p_1=-(V-1)$ therefore preserves the limit. A generic improvement in (4) needs a correction beyond the quadratic packet.

## Reproduction

Run `python -B check.py` with standard Python 3. The [script](check.py) evolves the center, linearized flow, complex amplitude and action for the triaxial model. It checks the symplectic identities, the width normalization, a numerical derivative in (6), and convergence in the explicit sine example. Its baseline uses $B=0$ with the test variation $w=V(2-V)^3$. The theorem does not restrict the variation to this shape or sign. The [transcript](results.txt) is floating-point verification of examples, not a computed value of the general error constant. The proof above uses only the displayed evolution, Fourier identities and elementary estimates.
