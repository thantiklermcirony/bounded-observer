# Give the other channels a gap

**Daniel John Murray · Bounded Observer · R320 · Mathematical model for review**

[Guide](README.md) · [Static](Contrast.md) · [Replay](gap.py) · [Results](gap.txt)

**A fixed transverse gap restores a second-order discrepancy.** This holds even at fixed nonzero clock contrast in the family below. The mechanism is measurable in one propagating polarization. A slowly varying magnetic flux can adjust through a second light channel. If that channel costs energy even at zero momentum, the same adjustment requires a growing field displacement.

For a stronger test, require the vacuum loss also to be $o(k^2)$. In this model the common first moment must then preserve the measured direction. The squared-speed excess at fixed contrast is at least $P^2 k^2/4+O(k^4)$ in the sense of its leading coefficient. The bound is sharp. Only one field contributes to the logarithm in the vacuum energy.

## 1. A specified transverse Hamiltonian

Take $d$ real link fields with canonical momenta and the same periodic forward curl. Use the physical row space of the curl separately for every copy, omitting gradients and harmonic modes in the finite vacuum calculation. Write $A_i,p_i,F_i$ for link potential, momentum and face curl, each a column in copy space. Fix a real unit detector $u$, write $\Pi=I-uu^\top$, and add a transverse mass $M>0$ to the complementary copies. Each term in twice the Hamiltonian is of the form

$$
 p_i^\top E_i p_i+F_i^\top B_i F_i+
 M^2 A_i^\top\Pi E_i\Pi A_i .
$$

Sum on the corresponding cells. At uniform lapse $N$ all energy terms rescale by $N$. The massive frequencies at flat lapse are $\sqrt{\omega^2+M^2}$ for free frequency $\omega$. The projection to the transverse row space is held fixed. This is a choice of reduced Hamiltonian. It assumes no longitudinal massive polarization and gives no derivation of a local gauge theory of mass generation.

Let $k=2\pi/L$, $L>2$, and $N_j=1+P\sqrt2\cos(kj)$ with $|P|<1/\sqrt2$. The two sampling rules are

```math
 V_j=\sum_{r\in\mathbb Z}Q_rN_{j+r},\qquad
 H_j=\sum_{r\in\mathbb Z+1/2}Q'_rN_{j+1/2+r}.
```

Real symmetric positive semidefinite effects sum to the identity separately on each fixed finite support. Use $E=(H,V,V)$ and $B=(V,H,H)$. Denote the two Fourier symbols by $G_X(k)=\sum_r e^{ikr}Q_{X,r}$, their first and second offset moment matrices by $D_X,S_X$, for $X=V,H$. In particular the common half-step centre phase is outside $G_H$. The results concern this one orientation of the clock pattern.

## 2. The observable and the exact static problem

Repeat the period and send a wave along axis 1, with electric component 2 and magnetic component 3. The other transverse polarization gives the same answer. Use $D_\kappa=e^{i\kappa}S-I$ for the forward layer shift $S$ at small nonzero Bloch momentum $\kappa$, and $D=D_0$. This $D$ is a difference operator, distinct from the moments $D_X$. Use the period mean inner product and write $\langle\cdot\rangle$ for a layer mean. The squared frequencies solve

$$
 [D_\kappa^\dagger H D_\kappa+M^2\Pi V\Pi]a
 =\nu^2 V^{-1}a .
$$

For the photon limit take $\kappa\to0$ first at fixed $L,M,P$. The continued stiffness at zero has just one kernel vector, constant $u$. Its eigenvalue is simple in this polarization. Expanding the minimizing mode as $u+i\kappa\phi+O(\kappa^2)$ gives the squared speed

$$
 c_M^2=\lim_{\kappa\to0}\nu_{\min}^2/\kappa^2=\sigma_M/T,
 \qquad T=\langle u^\top V^{-1}u\rangle ,
$$

$$
 \sigma_M=\min_{\phi}
 \left\langle(u+D\phi)^\top H(u+D\phi)+
 M^2(\Pi\phi)^\top V(\Pi\phi)\right\rangle .
$$

Indeed the positive complement at zero allows a smooth eigenvector normalized by mean projection on $u$. Conjugation reverses $\kappa$, so its first correction is purely imaginary. Its coefficient solves the normal equation of the displayed minimum. The denominator at this order is just $T$. No harmonic mode needs to be prepared at exactly zero. The numerator is a static stiffness for imposed mean magnetic flux $u$ with the stated displacement penalty.

For an exact reduction write $A=u^\top H u$, $b=\Pi H u/A$, $W=\Pi H\Pi-A b b^\top$ at each layer, and $\psi=\Pi\phi$. Completing the square in $1+D(u^\top\phi)$ and minimizing over all real sequences of mean one gives

$$
 \sigma_M=\min_\psi\left[
 \frac{(1+\langle b^\top D\psi\rangle)^2}{\langle 1/A\rangle}
 +\langle\psi^\top K\psi\rangle\right],\qquad
 K=D^\dagger W D+M^2\Pi V\Pi .
$$

Here the minimum acts on the whole expression, with $\psi$ valued in the complement of $u$. A second square completion gives

$$
 \boxed{\sigma_M^{-1}=\langle 1/A\rangle+
 \langle(D^\dagger b)^\top K^{-1}(D^\dagger b)\rangle.}
$$

The inverse acts on that complement, with $K\ge M^2(1-\sqrt2|P|)I$. This fixes the order of limits responsible for the result.

## 3. Fixed contrast

Put $h_L=1/\langle1/N\rangle$ and hold the rules, $M$ and $P$ fixed. Then

```math
 \boxed{c_M^2-h_L^2=P^2 k^2\,\Gamma+O_{M,P}(k^4),}
```

$$
 \Gamma=u^\top(S_V-D_V^2)u+
 u^\top S_Hu-(u^\top D_Hu)^2.
$$

The first contribution is a matrix variance read along $u$, the second the ordinary variance of the scalar distribution $`u^\top Q'_r u`$. The difference matters when a moment sends the detector direction into another copy.

To prove this let $n(\theta)=1+\sqrt2 P\cos\theta$. At the relevant cell centre $\theta$, either rule expands as $nI+k n'D_X+k^2 n''S_X/2+O(k^3)$. Thus $b=O(k)$ with angular derivative $O(k)$, giving $D^\dagger b=O(k^2)$ and a correction $O(k^4/M^2)$ to the reciprocal stiffness. In the electric inverse expansion the second term in powers of $k$ after the linear one is

$$
 (n')^2 D_V^2/n^3-n'' S_V/(2n^2).
$$

For $1/A$ use the same expression with $D_V^2$ replaced by $(u^\top D_Hu)^2$ and $S_V$ by $u^\top S_Hu$. Smooth periodic averages can be replaced by angular integrals to $O(k^4)$ by summing the Fourier coefficients at multiples of $L$ and integrating by parts four times. Odd Taylor orders average to zero by reflection. Integration by parts gives equal averages of $n''/(2n^2)$ and $(n')^2/n^3$. Their value is $P^2/(1-2P^2)^{3/2}$, by differentiating the integral of $1/n$ or integrating the derivative of $\sin\theta/n^2$. Since $h_L=\sqrt{1-2P^2}+O(k^4)$, expanding $1/(T\sigma_M^{-1})$ proves the formula.

### Common first moments alone

Suppose $`D_V=D_H=D_*`$. Let $v_V,v_H$ be the two scalar variances in $u$ and $`z=\|\Pi D_*u\|^2`$. Both variances are at least $z$, since $S_X-D_X^2$ is positive semidefinite by the identity $\sum_r(rI-D_X)Q_{X,r}(rI-D_X)=S_X-D_X^2$. Hence $\Gamma=v_V+v_H-z\ge\max(v_V,v_H)$.

Reduce the common scalar mean by integer translation and reflection to $\mu\in[0,1/2]$. On the integer and half-integer grids respectively, $r(r-1)\ge0$ and $r^2\ge1/4$. Thus

```math
 \Gamma\ \ge\ \max\{\mu(1-\mu),1/4-\mu^2\}\ \ge\ 3/16 .
```

Equality would require $\mu=1/4$, both distributions on their two nearest grid points and both matrix variances zero on $u$. In that case $`Q_{X,r}^{1/2}D_*u=rQ_{X,r}^{1/2}u`$ at every point, forcing both third moments to equal $`u^\top D_*^3u`$. The two nearest-point laws give $1/4$ and $1/16$ instead.

The infimum $3/16$ is sharp across finite radii already with two copies. For an integer $J\ge1$ take an integer law on $-J,0,1$ with probabilities $p,1-p-q,q$, where

$$
 p=\frac{3}{32J(J+1)(J-1/4)},\qquad q=1/4+Jp .
$$

Its mean is $1/4$, third central moment zero and variance $v=3/16+3/[32(J-1/4)]$. Reflect it about $1/4$ to get the half-grid law. On each grid multiply each probability by the outer square of $(1,(r-1/4)/\sqrt v)^\top$. These effects have the same first matrix, with diagonal $1/4$ and off-diagonal $\sqrt v$. The first detector has $\Gamma=v$. Each choice of $J$ is fixed before taking the wavelength limit.

## 4. How small must the gap be?

At fixed period take the weak-source coefficient instead. For $g=\sin^2(k/2)$ the excess in squared speed over $h_L^2$ at order $P^2$ is exactly

```math
 \boxed{\Delta_M=
 2-\|G_Vu\|^2-\|G_Hu\|^2+
 \frac{M^2}{M^2+4g}\|\Pi G_Hu\|^2 .}
```

Indeed $T$ has second coefficient $`\|G_Vu\|^2`$. In the stiffness minimum the flat normal operator is $D^\dagger D+M^2\Pi$. The linear forcing is a difference of the modulated column $H_1u$, where $H_1$ is the coefficient of $P$. On either Fourier component $D^\dagger D$ has eigenvalue $4g$. Minimization gives full relaxation along $u$ and the fraction $4g/(M^2+4g)$ on the complement. This proves the expression. At $M=0$ the formula denotes a projected reading or the one-sided limit after the photon limit. Degenerate modes can split, so the projection need not be an eigenmode speed.

For the two-copy parity sampler use weights $1/8,3/4,1/8$ at $-1,0,1$ and $1/2,1/2$ at $\pm1/2$, each times the outer square of $(1,2r)^\top$, with $u=(1,0)^\top$. Then

$$
 \Delta_M=\tfrac34g^2+\frac{M^2g}{M^2+4g}.
$$

For the general $d\ge2$ sharp parity family of R319, the first two deficits together are $2\binom{2d}d g^d/4^d$ and $`\|\Pi D_*u\|^2=d/8`$ for the constant-polynomial detector. The latter follows from the variance of $(n-d)/2$ for a binomial variable of size $2d$ with fair probabilities, unchanged through degree two by parity conditioning. Its first power lies in the retained polynomial space. Thus $\Gamma=d/8$. Preserving order $k^{2d}$ in this weak-source test requires and suffices that $M=O(k^d)$. A fixed positive $M$ fails this test. These varying-gap statements require the photon limit at each positive gap first.

## 5. What the three-dimensional vacuum counts

Return to the finite $L^3$ box and take the oscillator vacuum. Let $R_L$ be minus its quadratic energy coefficient per vertex. For common $`D_*`$ the result at fixed $M>0$ is

```math
 R_L=\frac{k^2}{2}\|\Pi D_*u\|^2
 \left\langle\frac{\omega\Omega}{\omega+\Omega}
              (1-\omega/\Omega)^2\right\rangle_{\!p}
 +\frac{k^4}{120\pi^2}\log(1/k)+O_M(k^4),
 \qquad \Omega=\sqrt{\omega^2+M^2}.
```

Here $\omega(p)=|s(p)|$, $s_i(p)=2\sin(p_i/2)$ and the brackets are the normalized Brillouin-zone integral. In particular the gap adds a positive second-order cost when the common moment mixes the light and heavy spaces.

**Pair sum.** Use species basis starting at $u$, with masses $m_a=0,M,\ldots,M$. Write $q=k e_1-p$ without folding its sines, $w=\omega(p)$, $v=\omega(q)$, $a'=\sqrt{w^2+m_a^2}$, $b'=\sqrt{v^2+m_b^2}$. Let $n=s(p)/w$, $l=s(q)/v$, $P_n=I-nn^\top$ and $J_n x=n\times x$. Form the spatial diagonals $U_{ab},W_{ab}$ from the species entries of the electric and magnetic symbols of each orientation. Sum over $a,b,p$ with $wv>0$ the quantities

```math
 \frac{a'b'}{8L^3(a'+b')}
 \left\|\left(1-\frac{m_am_b}{a'b'}\right)P_n U_{ab}P_l+
 \frac{wv}{a'b'}J_n^\top W_{ab}J_l\right\|_F^2 .
```

This is $R_L$. In centre phases the momentum creates with factor $i\sqrt{a'/2}$, the curl with $-iwJ_n/\sqrt{2a'}$ and the mass coordinate with $m_a/\sqrt{2a'}$. The last has opposite pair sign to the momentum and uses its same electric symbol. Squaring the ordered coefficient with the Hamiltonian factor $1/2$, including both bosonic contractions and summing the two source powers gives $1/8$. There is no direct second variation.

**Light pair.** The single light channel has a common scalar first moment, so the response through first order factors out of the reference amplitude $P_nP_l+J_n^\top J_l$. Its two transverse singular values are $1+n\cdot l=O(k^2/\max(w,v)^2)$. The remaining symbol error is $O(k^2)$ and changes the sum by $O(k^4)$ since $1/w$ is integrable with bounded mesh means. On the annulus $4k<\rho=|p|<\rho_0$ the reference summand before volume averaging is

$$
 \frac{k^4}{32\rho^3}(1-p_1^2/\rho^2)^2
 +O\left(\frac{k^4}{\rho^3}(\rho^2+k/\rho)\right).
$$

This follows from $n+l=(I-\hat p\hat p^\top)k e_1/\rho+O(k\rho+k^2/\rho^2)$. The error and the mesh-to-integral error sum to $O(k^4)$ by shells, using the leading term's $O(k^4/\rho^4)$ gradient. The excluded regions cost $O(k^4)$ by the singular-value bound. The angular mean $8/15$ gives the stated logarithm.

**Heavy pair.** For equal masses $M$, the difference $a'b'-M^2-wv=M^2(w-v)^2/(a'b'+M^2+wv)$ is $O(k^2)$. The remaining common-symbol part multiplies the light reference amplitude by $wv/(a'b')$. This makes the whole amplitude uniformly $O_M(k^2)$, including its second-order symbol errors. The contribution is $O_M(k^4)$.

**Mixed pair.** Both cross symbols start at $`ik(D_*)_{ab}`$. Their real parts are $O(k^2)$ and the imaginary remainders are $O(k^3)$. At zero transfer after factoring out $`ik(D_*)_{ab}`$ the matrix is $(1-\omega/\Omega)P_n$. Its two polarizations and the two species orders give the first term displayed above. To bound the remainder, average the leading squared term at transfers $\pm k$ by momentum reversal. Folding a momentum reflects both sine vectors in the same axes and preserves the norm. Outside $|p|\le4k$ the second transfer derivative of the weighted expression after stripping $k^2$ is $O_M(1/|p|)$. The frequency weight is $O_M(|p|)$ near zero and each derivative of normalized directions costs at most one inverse power of $|p|$. The zero-transfer mesh integrand has the same Hessian bound. The inner region costs $O_M(k^4)$ before restoring $k^2$. Thus the transfer and midpoint-integration errors are $O_M(k^2)$ before restoring that factor. No other logarithm enters at the displayed order.

**Necessity without assuming a common moment.** If $R_L=o(k^2)$ each nonnegative pair term after division by $k^2$ must vanish in the limit on every open set away from the origin, by continuity and Riemann convergence there. On a coordinate axis the light pair then equates each electric first moment entry to each differently oriented magnetic entry. The heavy pairs do the same, multiplied by the common positive factor $\omega^2/\Omega^2$. For a mixed entry the condition is instead $A_i=(\omega/\Omega)B_j$ for every $i\ne j$, where $A_i,B_j$ are its electric and magnetic first moments. Varying the axial momentum forces both to vanish. Thus all six moments agree and preserve $u$. The expansion proves the converse.

In this quiet case $\Gamma=v_V+v_H$. Independent draws from the two grids with the same mean have expected squared difference $v_V+v_H\ge1/4$. Sampling integers at zero and the nearest half steps equally, with identity effects, attains the bound. The enhanced parity suppression therefore fails in both the speed and vacuum tests once a fixed mass is introduced in this way.

## Checks and limits

The [code](gap.py) compares the exact static minimization with small nonzero Bloch momenta and independent weak-contrast fits in dimensions two through four. For $P=0.4$, $M=1/2$, $L=256$ the two-copy value of $(c_M^2-h_L^2)/(Pk)^2$ is $0.24895$, approaching $1/4$. It also tests the asymmetric near-minimizers, the two-copy gap crossover and four independent real-space vacuum Hessians. The [log](gap.txt) includes finite-grid values. These are numerical checks. The conclusions depend on the transverse mass term and its lapse coupling, fixed effects, and the stated order of limits. They give no general exclusion of other mechanisms for gapping extra fields.
