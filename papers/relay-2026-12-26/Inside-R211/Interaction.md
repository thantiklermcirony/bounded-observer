# Reading an elastic scattering phase from one local source

**Daniel John Murray · The Bounded Observer · R211 · Research draft**

[Guide](README.md) · [Independent form-factor check](interaction.py) · [Results](interaction.txt)

The exact quadratic test in R210 *Shell* fails in the following interacting theory **for every bounded local channel with one-particle overlap**. The reason it fails also gives an inverse experiment. With ideal, individually resolved outgoing velocities, the three-particle probabilities from that same channel determine the complex two-particle scattering phase. Even the strength of its one-particle line can then be predicted in the same normalization.

The experiment uses an interacting, autonomous field theory in one space dimension. The microscopic scattering law belongs to a specified class. Preparation in a bounded region and access to asymptotic counts are separate physical inputs. The second is considerably stronger than measuring total momentum in one room.

## 1 · A strictly local model

Take one massive scalar species, $p(\theta)=m(\cosh\theta,\sinh\theta)$, $p^2=E^2-k^2$, $m>0$, and the sinh-Gordon scattering function

```math
 S(r)=\frac{\sinh r-i b}{\sinh r+i b},\qquad 0<b<1.
```

Use the local net constructed from this function. Its time translations are fixed, the energy is positive, local algebras commute at spacelike separation, and on asymptotic states the scattering operator multiplies by $`\prod_{i<j} S(|\theta_i-\theta_j|)`$. This phase varies with relative motion. No time sequence of prescribed collision gates enters. In scattering coordinates translations act by the sum of on-shell momenta. The interaction is in localization and in the relation of incoming to outgoing packets. These properties follow from [Lechner, §§2–3 and 6](https://arxiv.org/pdf/math-ph/0601022) and the nuclearity argument of [Alazzawi and Lechner, Theorem 5.3 and Proposition 5.4](https://arxiv.org/pdf/1608.02359). Here $S(0)=-1$ and $S$ is bounded analytic on a slightly enlarged physical strip, since the nearest exterior poles are a distance $\arcsin b$ away. We need cyclicity only in sufficiently large bounded double cones.

Take any contraction $A$ there with $P_1A\Omega\ne0$, where $\Omega$ is the vacuum and $P_n$ projects onto $n$ asymptotic particles. Such operators exist by cyclicity. One may choose $A$ self-adjoint by taking a real or imaginary part and odd by projecting under $(-1)^N$. This symmetry flips the sign of the linear wedge generators, preserving the generated algebras and their intersections. Oddness eliminates every even sector and the vacuum. Assume this choice when isolating thresholds or estimating one-particle purity. If only parity-even operations are allowed the required line is inaccessible.

Use the local form-factor theorem of [Bostelmann and Cadamuro, Theorem 5.4, Propositions 5.6–5.8 and (5.10)](https://arxiv.org/pdf/1402.6127). Bounded local operators satisfy its quadratic-form hypotheses, for instance with logarithmic growth allowance. In its delta-normalized rapidity convention,

```math
 F_n(\boldsymbol\theta)=
 \langle z^\dagger(\theta_1)\cdots z^\dagger(\theta_n)\Omega,A\Omega\rangle,
 \qquad d\mu_n=\frac{|F_n|^2}{n!}\,d^n\theta .
```

The $n!$ comes from the normalized Fock projection. Sorting the measured rapidities folds $n!$ equal contributions onto one ordered chamber, giving density $|F_n|^2$ there. The in and out packet identifications change only phases there. The measures are unnormalized, summing to $`\|A\Omega\|^2`$ on the full rapidity spaces. Conditional counts divide them all by this same success probability. Use densities per unit rapidity, including the Jacobian if starting from velocity bins.

## 2 · The failed test and its information

Each $F_n$ is meromorphic in all complex rapidities and holomorphic near every real tuple by the edge-of-the-wedge step in the cited proof of Proposition 5.6. Fix generic real $t\ne u$, put $r=t-u$, and write $f(z)=F_3(t,t+z,u)$. The adjacent kinematic residue and the period relation, respectively (FD4) and (FD3), read

```math
 R_+=\mathrm{Res}_{z=i\pi} f(z)
 =-\frac{1-S(r)}{2\pi i} F_1(u),
 \qquad
 f(z+2\pi i)=S(-z)S(-r-z) f(z).
```

Indeed $S(0)S(i\pi)=1$. Take residues first at generic points of the pole divisor, avoiding intersections with other poles. The resulting identities extend meromorphically. Thus $F_3$ cannot vanish identically. Nor can it vanish on any open real set. At unequal rapidities the total momentum map has rank two since two distinct $p'(\theta)$ are independent. The pushforward of $\mu_3$ therefore has positive density on an open set, including patches arbitrarily close to the three-particle threshold.

Consequently no nonzero linear combination of $1,E^2,Ek,k^2$ vanishes on the spectrum. The four-channel R210 Gram matrix with a nowhere-zero, sufficiently decaying Fourier weight is positive definite. For odd $A$ and any such test $h$, the mass-shell residual satisfies

```math
 \int |p^2/m^2-1|^2|\widehat h(p)|^2\,d\mu(p)
 \ \ge\ 64\int_{p^2\ge9m^2}|\widehat h(p)|^2\,d\mu(p),
```

where $\mu$ is the total momentum measure. This follows from the gap between $m$ and $3m$. A bounded region has given us a genuine particle line and an unavoidable continuum.

## 3 · Recovering the complex phase from probabilities

Let $G$ be the meromorphic extension of the ordered triple **intensity**. Explicitly it is $F_3(\zeta)\overline{F_3(\bar\zeta)}$. It is symmetric because exchange on the real axis multiplies $F_3$ by a unit phase. Exact values on any open ordered patch determine this extension by uniqueness, successively in each variable and then by continuation. A patch with $`9m^2<p^2<25m^2`$ suffices. For the odd source, events in that band are exclusively triples. Their individual rapidities must still be resolved.

Continue in rapidities, where the functions are single-valued. Keep $t,u$ real and continue the **second** rapidity to $t+i\pi$, taking the upper pole in the difference $z$. Define

$$
 W(t,u)=(2\pi)^2\lim_{z\to i\pi}(z-i\pi)^2G(t,t+z,u).
$$

The period equation at $z=-i\pi$ gives $R_+=-S(r)R_-$, where $R_-$ is the residue at $-i\pi$, since $S(i\pi)=-1$ and $S(i\pi-r)=S(r)$. In the factor $\overline{f(\bar z)}$ the singular term is $\overline{R_-}/(z-i\pi)$. Taking a modulus at complex $z$ would lose this analytic continuation. Hence

$$
 W=(2\pi)^2 R_+\overline{R_-}
 =-S(r)|1-S(r)|^2 |F_1(u)|^2
 =(1-S(r))^2 |F_1(u)|^2 .
$$

In particular, wherever $W\ne0$,

$$
 \boxed{\displaystyle S(r)=-\frac{W}{|W|},\qquad
 |F_1(u)|^2=\frac{|W|}{|1-S(r)|^2}.}
$$

A common positive normalization cancels in the first formula and carries through in the second. For physical pair scattering take $r>0$. Taking the lower pole at the same gap would conjugate $W$ and return $S(-r)$. At zeros or exceptional intersections take limits of the reconstructed quantities from generic tuples. In particular **extract the pole before sending $r$ to zero**. Setting $u=t$ at the outset makes the triple vanish by exchange at coincident rapidities. One check is that the first answer depends only on the gap and the second only on the surviving rapidity. The algebra uses only the stated scalar form-factor relations, real-axis unitarity, crossing and $S(0)=-1$. It needs no explicit formula for the unknown local operator's three-particle wave function.

For this family, $D=|W|/|F_1(u)|^2=4b^2/(\sinh^2 r+b^2)$, so any nonzero gap with a visible line gives $b=|\sinh r|\sqrt{D/(4-D)}$. At $\sinh r=b$ one predicts $W/|F_1|^2=2i$. An independent check uses R206 *Triples*. Against a constant phase, $f_{\rm pair}(r)=\pi+2\arctan(\sinh r/b)$ for $r\ge0$. The fixed-total comparison of gaps $(x,x)$ and $(0,z)$ with $\cosh z=\cosh x+\sinh^2x$ gives phase difference

$$
 2 f_{\rm pair}(x)+f_{\rm pair}(2x)-f_{\rm pair}(0)-2f_{\rm pair}(z)
 =\frac{8-4\sqrt3}{b}x+o(x).
$$

The zero gap is a packet limit. This independent comparison needs coherent control as in R206. R207's three-dimensional cluster construction is unnecessary here. There is no inference from the mere presence of triples to a varying phase. For instance the constant Ising sign gives $W/|F_1|^2=4$ in these conventions.

### Independent check of orientation and normalization

Run `python -B interaction.py`. The [replay](interaction.txt) evaluates the elementary point-field bootstrap solution of [Fring, Mussardo and Simonetti, §2.6 and (4.31–32), (4.58–59), (4.63)](https://arxiv.org/pdf/hep-th/9211053). This is a separate analytic check. The point field itself is outside our bounded-operator hypothesis. Their density uses $d\theta/(2\pi)$ per rapidity, so $F_3/F_1$ gains a factor $1/(2\pi)$ in our convention. Reverse the rapidity differences to match the bra in (5.10) above. With $M$ their minimal form factor and $P_3=1$, the test function is

```math
 \frac{f(z)}{F_1}=\frac{b}{4\pi M(i\pi)}
 \prod_{w\in\{z,-r,-r-z\}}\frac{M(w)}{\cosh(w/2)} .
```

The code evaluates both poles directly without inserting the period or residue equations. For reproducibility put $g=\arcsin(b)/\pi$, $\lambda=-iw/\pi$, $q=e^{-x}$ and

$$
 Q=\frac{(1-q^g)(1-q^{1-g})(1-q)}{(1-q^2)^2},
 \qquad B=1-q^g-q^{1-g}+q^2 .
$$

Combining the normalization and sine-squared integrals in the cited solution and integrating the $B$ term by $`\int_0^\infty(e^{-ax}-e^{-cx})\,dx/x=\log(c/a)`$ gives

```math
 M(w)=\frac{\lambda(2+\lambda)}{(g+\lambda)(1-g+\lambda)}
 \exp\left[-\int_0^\infty
 \frac{(Q-B)e^{-\lambda x}+Qe^{-(2-\lambda)x}}{x}\,dx\right].
```

The subtraction first holds for $0<\Re\lambda<2$. Since $Q-B=O(e^{-(1+g)x})$ at infinity, this continues the formula past $\Re\lambda=-1$. Symmetric real offsets and Richardson extrapolation extract the Laurent coefficients. Across five signed gaps, doubling the quadrature panels and comparing with the predicted coefficients both gave absolute discrepancies below $10^{-8}$. At $\sinh r=b$ the upper coefficient divided by the line weight was $+2i$ and the recovered phase was $-i$.

## 4 · What the unresolved continuum actually looks like

Let $\Delta=p^2/m^2-9$ and $Y$ be the total rapidity. Write $\theta_i=a+y_i$ with $\sum y_i=0$ and $y=\rho n(\varphi)$ in orthonormal polar coordinates on that plane. Exchange and $S(0)=-1$ force a zero whenever two rapidities coincide, using adjacent transpositions to bring them together. Local analyticity gives divisibility by each distinct linear factor, hence their product $`V(y)=\prod_{i<j}(y_i-y_j)`$. Write

$$
 F_3=V(y)\big(H_d(a,y)+O(\rho^{d+1})\big),
$$

where $H_d$ is the first homogeneous relative Taylor term of the quotient whose coefficients are not identically zero as functions of $a$. Such a finite $d\ge0$ exists by §2. Then

```math
 \Delta=2\sum_{i<j}(\cosh(y_i-y_j)-1)=3\rho^2+O(\rho^4),
 \quad Y=a+\tfrac12\log\frac{\sum_i e^{y_i}}{\sum_i e^{-y_i}}=a+O(\rho^3).
```

At fixed $y$, $dY=da$. The rapidity volume is $`\sqrt3\,da\,\rho\,d\rho\,d\varphi`$, with $`\rho\,d\rho/d\Delta=1/6+O(\Delta)`$. Thus, including the $1/3!$,

```math
 \frac{d\mu_3}{dY\,d\Delta}
 = C_d(Y)\Delta^{3+d}+O(\Delta^{3+d+1/2}),\qquad
 C_d(Y)=\frac{\sqrt3}{36\cdot3^{3+d}}
 \int_0^{2\pi}|V(n)H_d(Y,n)|^2\,d\varphi .
```

The estimate is locally uniform in $Y$ and $C_d$ is positive except possibly at isolated rapidities. For $d=0$, taking $n_j=\sqrt{2/3}\cos(\varphi+2\pi j/3)$ gives $V(n)^2=\tfrac12\sin^2(3\varphi)$, hence $C_0=\pi\sqrt3 |H_0|^2/1944$. **Cubic is the minimum power established by this argument.** We have not assumed existence of a bounded source attaining it. A compact smooth spacetime smearing with multiplier $(9m^2-p^2)\widehat h(p)$ raises $d$ by two if $\widehat h$ is nonzero near the thresholds of interest. The one-particle overlap survives. Thus the measured power by itself cannot fix the interaction.

## 5 · Finite local filters and a sharp distinction in count rates

For a concrete scan choose $h\ge0$ smooth of compact support with integral one, $\widehat h(q)=\int h(x)e^{iq\cdot x}d^2x$. In fixed laboratory coordinates let

```math
 B_T(P)=\int T^{-2} h(x/T)e^{-iP\cdot x}\alpha_x(A)\,d^2x,\qquad
 I_T(P)=\|B_T(P)\Omega\|^2=\int|\widehat h(T(p-P))|^2\,d\mu(p).
```

Here $\alpha$ translates operators. The weak integral belongs to a bounded double cone enlarged by the support of the filter, with $`\|B_T\|\le1`$. For a real channel substitute $2\cos(P\cdot x)$ for the exponential and divide by two for a contraction. The reflected Fourier peak is separated from the positive spectrum and the resulting leading intensities are divided by four. This is a prescription for local observables. A physical apparatus implementing them autonomously would require additional dynamics.

A sector a coordinate distance at least $\delta>0$ from $P$ contributes at most

```math
 C_N^2 (1+T\delta)^{-2N}\|A\Omega\|^2,\qquad
 C_N=\sup_q (1+|q|)^N|\widehat h(q)| .
```

This auxiliary norm supplies no spacetime law. With $e(Y)=(\cosh Y,\sinh Y)$ and $P=m e(Y_0)$, the continuum is separated, while

```math
 \lim_{T\to\infty} T I_T(P)
 = |F_1(Y_0)|^2 \int_{\mathbb R}|\widehat h(v m e'(Y_0))|^2\,dv .
```

This follows by setting $\theta=Y_0+v/T$ and using Schwartz decay and the nonzero derivative of spatial momentum. For a finite lower bound, take $|\widehat h|\ge1/2$ on $|q|\le\eta$, $|F_1|^2\ge w>0$ and $|p'|\le L$ on $|\theta-Y_0|\le a_0$. Then the line contributes at least $(w/2)\min(a_0,\eta/(LT))$. Dividing the leakage bound by this quantity bounds the conditional impurity at every $T$. No finite scan removes the continuum exactly with this nonzero compact filter, since its entire Fourier transform cannot vanish on the open support. R210's energy-budget obstruction still applies.

At $P=3m e(Y_0)$ the one- and five-or-more-particle sectors are separated. Put $Y=Y_0+v/T$, $\Delta=z/T$ and expand $`p=m\sqrt{9+\Delta}\,e(Y)`$. This gives

```math
 \lim_{T\to\infty} T^{5+d} I_T(P)
 = C_d(Y_0)\int_{\mathbb R}\int_0^\infty
 z^{3+d}\left|\widehat h\left(3mv e'(Y_0)+\tfrac m6 z e(Y_0)\right)\right|^2 dz\,dv .
```

Indeed the two derivative vectors are independent, giving a local lower bound on $|p-P|$ proportional to $|Y-Y_0|+\Delta$. Schwartz decay then dominates the rescaled integral. Outside that patch use the finite-measure bound above. In the interior at a smooth positive two-momentum density the same change of scale gives $T^{-2}$. The scan separates the line, continuum and threshold by their dependence on observation size. It can be centered by scanning trial momenta. It does not supply the individually resolved counts in §3.

## 6 · Conditioning of the phase recovery

The exact continuation is a uniqueness statement with serious finite-data costs. Here is one **conditional** error bound. At fixed $t,u$ compare two candidates for

$$
 H(z)=(2\pi)^2(z-i\pi)^2G(t,t+z,u).
$$

Assume a known chain of centers $c_0,\ldots,c_J=i\pi$ starting on the measured real interval, steps at most $h_0$, and both candidates holomorphic on closed disks of radius $5h_0$ about each center, with their difference bounded by $M$ there. This is extra control on complex arguments. If the difference is at most $\epsilon$ at the $k$ Chebyshev roots scaled to $[c_0-h_0,c_0+h_0]$, then

```math
 E_0=\min\{M,4^{k-1}\epsilon+\tfrac54 M\,2^{-k}\},
 \qquad |W-W'|\le M^{1-2^{-J}} E_0^{2^{-J}}
```

for $M>0$. In units of $h_0$ the monic nodal polynomial is $2^{1-k}T_k$. Its derivative has magnitude at least $k2^{1-k}$ at the roots. On the unit disk each Lagrange numerator is bounded by $2^{k-1}$, giving the first error term after summation. The Cauchy interpolation remainder on the radius-five circle costs at most $5/4$ times $M(2/4)^k$ by comparing the nodal products. The three-circles inequality at radii $1,2,4$ then bounds each next unit disk by the geometric mean of the current bound and $M$. Finally $|S-S'|\le 2|W-W'|/\max(|W|,|W'|)$ for two nonzero coefficients.

A finite bin must include its approximation error in $\epsilon$. For example a bound $L_G$ on the real intensity gradient costs at most $L_G$ times bin diameter before multiplication by the known prefactor. Neither a useful $M$ nor enough triple events for a fixed accuracy are guaranteed by boundedness. Indeed for two distinct $b$ choose odd sources with a common visible rapidity and use the same line-centered filter. After conditioning, the two rapidity laws approach each other in total variation. Both rescaled line densities converge in $L^1$ to the same normalized Fourier profile by §5, and both continuum weights tend to zero. Their scattering phases stay distinct. There is no uniform stability over unrestricted source regions.

The precise gain over an exact shell criterion is that its failure here is compulsory, its size can be controlled, and an ideal resolved part of that failure determines the scattering law. Selecting this field theory from observer assumptions and constructing its complete measuring laboratory remain open.
