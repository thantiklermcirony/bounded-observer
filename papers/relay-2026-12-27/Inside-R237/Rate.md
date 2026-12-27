# A gravitating sensor can read a rate when amplitudes disappear

**Daniel John Murray · The Bounded Observer · R237 · Classical counterexample**

[Guide](README.md) · [Checks](rate.py) · [Results](rate.txt)

At any one comoving point, a pair of clock hands can retain a finite phase difference even as the material wave amplitude tends to zero. In this example the effect on the total volume and comoving elapsed time relative to a purely geometric excitation tends to zero too. The price is specific. Matter in the detector propagates at a different speed and the coupling must act on the local rate **before** averaging. A slow hand can integrate the square of a fast motion. Squaring a motion that has already been averaged gives a different answer.

This settles a question about the scope of the R236 signal versus volume bound. Its amplitude coupling matters. A finite bound on energy and a fixed interval of allowed rotor preparations alone do not imply that bound for all classical local detectors. **A different tradeoff holds for a whole class of rate couplings.** The limiting phase measures exactly how the material mode's phase speed changes with the clock's preparation.

## 1 · One change to the action

Use the R236 geometry on $1\le t\le 2$, with signature $+---$, $8\pi G=c=1$ and the same fixed reference units. The three spatial periods are $2\pi,1,1$. For integer $N\ge8$,

```math
 ds^2=e^{2\sigma(t)}(dt^2-dz^2)-t\,d\xi^T M d\xi,\qquad
 M=\cosh(\sqrt2 x)\mathbf1+\sinh(\sqrt2 x)
 \begin{pmatrix}\cos Nz&\sin Nz\\\sin Nz&-\cos Nz\end{pmatrix}.
```

The material map $\Phi=(y(t),Nz)$ has target metric $dy^2+S(y)^2d\theta^2$ with $S(y)=\sinh(\sqrt2 y)/\sqrt2$. A signed radius means normal coordinates $(y\cos Nz,y\sin Nz)$ at the origin. Write $B_{ab}=\langle\partial_a\Phi,\partial_b\Phi\rangle$ in this target metric. The carrier current $J$ contracts into the volume form to give the wedge of three material label differentials. For the comoving labels $(z,\xi^1,\xi^2)$,

$$
 n=\sqrt{J^aJ_a}=e^{-\sigma}/t,\qquad U=J/n=e^{-\sigma}\partial_t .
$$

Use the following total nongravitational Lagrangian per proper volume, replacing the R236 amplitude coupling. Both the fluid and the field are dynamical.

```math
 \begin{aligned}
 \mathcal L&=\tfrac12g^{ab}B_{ab}
 +J^a(I\partial_a\chi+I_r\partial_a\chi_r)-n^2 e_0
 +\tfrac12 f(I)K,\qquad K=B_{ab}U^aU^b,\\
 e_0&=\tfrac14+\tfrac12(I^2+I_r^2),\qquad
 f(I)=1+\sin(I-1/2),\qquad C=1+f(I).
 \end{aligned}
```

This is a **choice of material law** on $n>0$. Its time direction belongs to the medium. The scalar $K$ is the squared proper rate seen by that medium. The coefficients satisfy $0\le f\le2$ and $|f'|\le1$ independent of $N$. We only use constant actions in $[1/4,3/4]$. Their constancy along the flow follows by varying the angles. Varying the actions gives

$$
 U(\chi)=n I-\frac{f'(I)}{2n}K,\qquad U(\chi_r)=n I_r.
$$

Start both hands at zero. The phase left on the pair at a common gate is

```math
 \chi_r(T)-\chi(T)=(I_r-I)\log T+P(T),\qquad
 P(T)=\frac{f'(I)}{2}\int_1^T t\,y'(t)^2\,dt . \tag{1}
```

The second term follows directly from $K=e^{-2\sigma}y'^2$ and $d\tau=e^\sigma dt$. No differentiation of a sequence of measured positions occurs. In canonical variables the kinetic energy is $p_y^2/(2Ct)$ with $p_y=Ct y'$. Its derivative at fixed momentum gives the same minus sign in $\chi'$.

## 2 · Reaction of the field, medium and metric

The angle of the material map has vanishing flux divergence since its only gradient is along $z$ and the coefficients are homogeneous. The radial variation changes the coefficient of the time derivative to $C$. The spatial coefficient remains one. For the label variation at fixed metric, $\delta U$ is orthogonal to $U$. Since $B_{ab}U^b=K U_a$ on these histories, the new term gives zero label force. The remaining current variations pair an exact three-form with the closed one-forms $`I\,d\chi+I_r\,d\chi_r`$ and $`2e_0 n U^\flat=2e_0\,dt/t`$. Thus the comoving labels satisfy their own equations.

For metric variation hold the densitized current fixed. Normalizing this current gives $`\delta U^a=U^a U_c U_d\,\delta g^{cd}/2`$. The new stress is

```math
 T^{\rm int}_{ab}= fK(U_aU_b-g_{ab}/2).
```

It contributes density and pressure $fK/2$. The trace-reversed Einstein source is $B_{ab}+(2n^2 e_0+fK)U_aU_b$. The exact system in this symmetry class is

```math
 \begin{aligned}
 w''+w'/t+\omega^2 S(w)S'(w)&=0,\qquad
 (w,c,\omega)=(x,1,N),\ (y,C,N/\sqrt C),\\
 H_w&=\tfrac t2(w'^2+\omega^2 S(w)^2),\\
 \sigma'&=(e_0-1/4)/t+H_x+C H_y .
 \end{aligned} \tag{2}
```

Here $c$ denotes the kinetic coefficient of a mode. To check the equations, the transverse Ricci block vanishes by the unchanged shape equation in R236 and all mixed components vanish. Differentiation gives

```math
 \begin{aligned}
 \sigma''&=-(e_0-1/4)/t^2+
 [N^2(S(x)^2+S(y)^2)-x'^2-Cy'^2]/2,\\
 R_{tt}&=-\sigma''+\sigma'/t+1/(2t^2)-x'^2=2e_0/t^2+Cy'^2,\\
 R_{zz}&=\sigma''+\sigma'/t-N^2S(x)^2=N^2 S(y)^2 .
 \end{aligned}
```

The interaction stress has time component of divergence $f e^{-2\sigma}y'(y''+y'/t)$. Adding the bare field contribution $e^{-2\sigma}y'(y''+y'/t+N^2 S S')$ gives zero by (2). The bare carrier is separately conserved. The spatial forces vanish.

Normalize by initial total excitation, setting $x(1)=y(1)=\sigma(1)=0$ and

$$
 x'(1)=\sqrt{(1-r)/2},\qquad y'(1)=\sqrt{r/(2C)},\qquad 0\le r\le1 .
$$

The material density including the interaction is initially $e_0+r/4$ and $\sigma'(1)=e_0$ for every share $r$. The initial transverse rates differ. Comparing different kinetic coefficients at fixed incident velocity would change the initial constraint for nonzero material share. Here the detector is present at preparation and throughout the run. The material mode in (2) has limiting phase speed $1/\sqrt C$ relative to light.

## 3 · A uniform bit and a vanishing volume difference

**Claim.** For all the above actions and every $N\ge8$, at any gate $3/2\le T\le2$,

```math
 \boxed{\ \frac r{100}\le P(T)\le\frac{3r}{14}\ },\qquad
 \boxed{\ |\Delta\sigma(T)|\le\frac{45}{64N^2},\qquad
 |\Delta\tau(T)|\le\frac{45}{32N^2}\ }. \tag{3}
```

The deltas compare share $r$ to $0$ at the same actions. They measure the log ratio of spatial volumes $2\pi T e^\sigma$ and the difference of comoving elapsed times $\int_1^T e^\sigma dt$. Their bounds also hold at earlier gates.

**Proof.** For a mode of initial slope $b=w'(1)$, $E=2H_w/t$ satisfies $E'=-2w'^2/t$ and $(t^2 E)'=2t\omega^2 S^2$. Thus

$$
 b^2/t^2\le E\le b^2,\qquad |w|\le b/\omega\le1/(\sqrt2 N),\qquad
 |ww'|\le b^2/(2\omega).
$$

These bounds give regular solutions to $t=2$. For $F=wSS'-S^2$ one has $0\le F\le w^4$. Indeed on $|\sqrt2 w|\le1/8$, $S'\le9/8$ and $|S|\le9|w|/8$. Integrating $(wS'-S)'=2wS$ proves the bound by symmetry. The identity

$$
 2t w'^2=t E+(tww')'+t\omega^2 F
$$

gives $2\int_1^T t w'^2dt\ge b^2(\log T-T/(2\omega))$. For $y$, $7/4\le C\le9/4$, $f'\ge31/32$, $2r/9\le b^2\le2r/7$ and $1/\omega\le3/16$. The bracket exceeds $1/5$. Insert these bounds in (1) and use $\int_1^T t w'^2dt\le3b^2/2$ for the other direction.

For the volume, use $2H_w'=-(ww')'-ww'/t-\omega^2 F$. Integration gives the exact identity

$$
 H_w(t)-b^2/2=-ww'/2-w^2/(4t)
 -\int_1^t\left(\frac{w(s)^2}{4s^2}+\frac{\omega^2 F(w(s))}{2}\right)ds .
$$

Integrating once more turns the first term into $-w(T)^2/4$. The two terms containing $w^2$ after it cost at most $b^2(T-1)/(4\omega^2)$ together, using $1/t+\int_1^t ds/s^2=1$. The final term costs at most $b^4(T-1)^2/(4\omega^2)$. Hence

```math
 0\le\int_1^T (b^2/2-H_w)\,dt\le5b^2/(8\omega^2).
```

Sum with weights $c$, using $\sum c b^2=1/2$ and $1/\omega^2\le9/(4N^2)$. Each history lies below the same curve $`\sigma_*=(e_0-1/4)\log T+(T-1)/4`$ by between zero and $45/(64N^2)$. Since $`e^{\sigma_*}<2`$, the mean value theorem gives the proper time bound. This proves (3).

The comoving matter density is $e^{-2\sigma}(e_0/t^2+C E_y/2)\le e_0+1/4$, the spatial volume is at most $8\pi$ and the carrier density exceeds $1/4$. Thus both the integrated material energy on each slice and the proper rate gain $|f'|/(2n)$ have finite bounds independent of $N$.

Combining the two integrations yields the calibration, with $b=y'(1)$ and $\omega=N/\sqrt C$,

```math
 \left|P(T)-\frac{f'(I)r(T-1)}{8C}\right|
 \le\frac{|f'(I)|b^2}{2}\left(\frac1{2\omega}+\frac1{\omega^2}\right).
```

In particular, at $I=I_r=1/2$, $r=1$, $T=2$ the limiting phase is $1/16$ radian. At $N=512$ the numerical value is $0.062586$ radian. No winding counter is needed.

**Fixed tolerances.** For $I,I_r\in[0.45,0.55]$ gate when $\chi_r$ is between $0.24$ and $0.26$ radian. The entire range gives $`3/2<T<2`$. If $|I-I_r|\le0.001$ and the total additive phase error including initial offsets is at most $0.001$, a threshold of $0.005$ radian separates the pure cases $r=0$ and $r=1$. These tolerances are assumptions on a classical readout. None narrows with $N$.

## 4 · The exact limiting price in wave speed

Replace the two field terms in section 1 by

$$
 \tfrac12 D(I)g^{ab}B_{ab}+\tfrac12[C(I)-D(I)]K ,
 \qquad v(I)=\sqrt{D(I)/C(I)} .
$$

Take positive continuously differentiable $C,D$ on a compact preparation interval. The previous example has $D=1$. The trace-reversed wave source becomes $D B_{ab}+(C-D)K U_aU_b$. Hence the time component still uses $C$, while the spatial component gains the factor $D$. Equation (2) holds with $\omega=Nv$ for $y$ and the same normalized initial slope $b=\sqrt{r/(2C)}$. In particular the log volume error remains uniformly $O(N^{-2})$. The earlier proof uses $|y|\le b/\omega$ and $F\le y^4$ for sufficiently large $N$, with constants now depending on the interval.

To identify the speed independently of the clock, put $`u=\sqrt t\, y`$. Then

```math
 u''+\omega^2 u=-u/(4t^2)-\omega^2\sqrt t\,(S(y)S'(y)-y)=O(N^{-1})
```

since $SS'-y=O(y^3)$. Convolving with the sine kernel divided by $\omega$ gives $u=b\sin(\omega(t-1))/\omega+O(N^{-2})$. Thus the leading target wave $y e^{iNz}$ resolves into two phases $N(z\pm v(t-1))$. The base metric is conformal to $dt^2-dz^2$, so their speed relative to light is $v$. This identifies a phase speed in the prepared family. Characteristics of perturbations that also move the medium are a separate question.

Subtract the bare rotor drift as in (1). Define $L=\int_1^T t y'^2dt$ and $J_s=\int_1^T t(y'^2-\omega^2 S(y)^2)dt$. Action variation gives the exact decomposition

```math
 \begin{aligned}
 2P&=\int_1^T t\left(C' y'^2-D' N^2 S(y)^2\right)dt\\
 &=\left(C'-C D'/D\right)L+(C D'/D)J_s .
 \end{aligned}
```

The virial identity gives $J_s=T y(T)y'(T)+\omega^2\int_1^T t F(y)dt=O(N^{-1})$ and $L=(T-1)b^2/2+O(N^{-1})$ uniformly. Primes on coefficients mean derivatives with respect to the action. Therefore

```math
 \boxed{\displaystyle P(T)=-\frac{r(T-1)}4\,\frac{d\log v}{dI}+O(N^{-1}).} \tag{4}
```

For a nonzero share and a fixed later gate, a nonzero limiting phase is equivalent to a nonstationary speed at that preparation. A medium constrained to $v\le1$ and exactly luminal at an interior setting has zero limiting phase there. If the limiting phase has magnitude at least $p>0$ throughout $[I_1,I_2]$ at fixed $T$, its sign cannot change by continuity. Integration forces

$$
 \left|\log\frac{v(I_2)}{v(I_1)}\right|
 \ge \frac{4p(I_2-I_1)}{r(T-1)} .
$$

This is a cost in the material dispersion law across settings. It survives the disappearance of the volume cost. The gate can be held fixed by fixing $I_r$ and subtracting the known drift. The result applies to this quadratic class with a single rest frame and constant advected actions.

One can even keep the bare R236 initial velocities. Choose $C=1$ and $D=1/(2+\sin(I-1/2))$. The initial spatial gradient vanishes. The entire initial constraint and both initial mode velocities equal their R236 free values. Here the hand reads the spatial gradient squared as it develops. The same $v$ gives the same limiting phase as the time-rate example. In both cases the subsequent motion changes.

## 5 · Which assumption buys this result?

**The contraction matters.** As a control, replace the entire field kinetic term and interaction by $C(I)g^{ab}B_{ab}/2$ with $C(1/2)=C'(1/2)=1$ and $C>0$, for example $C=\exp(I-1/2)$. At nominal actions the unmodified R236 free waves solve this system. The phase now involves the signed integral

```math
 \int_1^T t(y'^2-N^2 S(y)^2)\,dt
 = T y(T)y'(T)+N^2\int_1^T t F(y)\,dt .
```

Its magnitude is at most $b^2/N+3b^4/(2N^2)$. The kinetic and spatial contributions cancel at leading order. Covariance allows both laws. The material rest frame selects the positive rate in (1).

**The order of averaging matters.** If the first operation at a point is a linear filter of the signed velocity, any absolutely continuous kernel $h$ gives

```math
 \left|\int_1^T h(t)y'(t)\,dt\right|
 \le \frac{|h(T)|+\int_1^T |h'(t)|dt}{\sqrt2 N}.
```

This follows by parts since $y(1)=0$. A uniformly bounded family in this norm followed by squaring loses the record. The same bound applies to a proper-time filter after change of variables, using $`dy/d\tau\,d\tau=dy`$. In (1) the nonlinear operation precedes integration. A fixed sensitivity to $K$ still assumes access to arbitrarily short time scales in the interaction law. It is not a uniform bound on sensitivity in the amplitude norm.

**The reaction is real.** Nonnegative $f$ makes the interaction energy nonnegative. If it vanished exactly at an interior preparation, differentiability would give $f'=0$ there. Retaining a linear rotor signal on the *unchanged* bare histories by taking a sign-changing $f$ would give $C<1$ on one side, with a faster material mode. Our positive choice changes the material dynamics explicitly. The small volume difference in (3) says nothing about equality of the microscopic histories.

**Locality has a scope.** The readout uses one worldline in a homogeneous dynamical medium. No spatial sum is required. The medium fills the torus, and the interaction written here requires a timelike current. We have not constructed an isolated finite detector with a vacuum exterior, a microscopic ultraviolet completion or a quantum measurement of a pointwise composite operator. The choice of target, symmetry and material law remain independent inputs. The counterexample concerns classical dynamics under these assumptions.

## 6 · A check on the moving medium

Return to the specific positive coupling in section 1. Freeze coefficients in a comoving orthonormal frame. Write $a=\partial_0\Phi$, $Bv=\sum_i v_i\partial_i\Phi$ for the spatial differential, so $a\cdot Bv=0$ on the solution. In this section $v$ denotes a fluid displacement amplitude. For a plane wave of unit direction $d$, speed $s$ and target amplitude $h$, the nonzero-speed sector has zero action perturbations by advection. The angle terms then give boundary variations. Twice the quadratic principal Lagrangian is

```math
 \begin{aligned}
 &2n^2 e_0(s^2|v|^2-(d\cdot v)^2)+(s^2-1)|h|^2\\
 &\quad+ f\left(|s(h+Bv)-(d\cdot v)a|^2
                 +|a|^2(s^2|v|^2-(d\cdot v)^2)\right).
 \end{aligned}
```

Indeed the label Jacobian for a plane displacement is $`1-\mathrm{div}\,v`$ to first order with zero quadratic determinant term by rank one. The first-order fluid velocity is $-sv$. The unit time component contributes $s^2|v|^2/2$ at quadratic order. The mixed term from differentiating the field along the perturbed velocity is $-2s(d\cdot v)a\cdot h$ inside the interaction bracket. Completing the square gives the expression above.

The coefficient of $s^2$ is positive definite and the constant term is negative semidefinite. Contracting the matrix polynomial with any putative complex eigenvector and its conjugate gives a real quadratic with real roots. For real $|s|>1$ the form is positive definite. Thus this frozen matter sector has no faster characteristic on the background. This calculation leaves the zero-speed sector, general well-posedness and nonlinear stability open.

## Reproduction

Run `python -B rate.py` with standard Python 3. The script checks rational identities for the reduced Einstein equations, exchange, metric variation and the frozen square, then performs step-doubled Runge–Kutta regressions. The analytical bounds above are independent of the numerical runs. These are paper derivations and executable checks. They have no Lean certification here.
