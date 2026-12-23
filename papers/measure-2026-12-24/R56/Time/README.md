# A positive clock can carry away work without resolving a huge sender phase

**R56 · An autonomous implementation of the regulated R55 recorder**  
[Underlying recorder](../Base/Recorder.md) · [Flight lemma](../Base/Arrival/README.md) · [Wave input](../Base/Wave/README.md) · [Clock arithmetic](check.py) · [Numbers](results.txt)

## Result

An internal coordinate travels once through the operating schedule. The Hamiltonian governing the combined device has no external time dependence. For either input sign the probability of **both** a correct final bit **and** positive clock momentum at least $2.06\times10^{18}$ exceeds **0.999524**. A single read at any chosen time in the long exit interval of section 5 suffices. The incoming mean momentum is $2\times10^{18}$, the initial clock position width is $10^{-6}$, and the sender term that could have been mistaken for a required clock energy exceeds $10^{31}$ during part of the pulse. Units are $\hbar=c=1$, time in $H_0^{-1}$, energy in $H_0$.

There is a genuine work transfer. Every momentum component of the reference carriers releases more than $6.77\times10^{16}$ of energy during expansion. The clock absorbs that work, apart from the other energy changes. Conversely, simply adding the huge sender term as a scalar potential to this positive clock prevents it from following the intended trajectory. The distinction can be proved at an intermediate time, without inferring it from the output bit.

This is an existence result with a single global clock, a programmed Hamiltonian, a prescribed expanding background and a particular energy convention for the scalar modes. It does not establish that the clock gravitates consistently, that local clocks can replace it, or that the universe chooses this program. Its momentum and position are unbounded. The clock has finite mean energy and is not reset. The construction uses the three-dimensional **stationary-site** model in the linked recorder. It does not promote the different two-band collision guide to a positive-energy theory.

## 1. The part of the schedule that can be removed

Use $x$ for the clock position, in proper-time units on the programmed interval. On $0\le x\le T$ let
$$
 v=b^3=3e^{3x}-2,\quad z=(v-1+2\log v)/3,\quad z'=v+4+4/v,\quad z(T)=11/2.
$$
Here $T<0.55$, $1\le v<13$, $8\le z'<18$. The sender occupies $`1<z<2`$, the receiver $`2<z<3`$. Put $f(s)=(2s-1)[1-(2s-1)^2]^3$ on the unit interval and zero elsewhere. The positive sender profile $S$ has spatial mean 1. Its patches $S W_j$ sum to $S$. The receiver patches are Laplacians and have zero mean individually. The direct linear signal energy in the full prescribed recorder is
$$
 C(x)Z_B,\qquad C(x)=\frac{23.5\sqrt{\mathcal A}}2 z'f(z-1),\quad
 Z_B=\sum_j\langle SW_j\rangle Z_j,\qquad \sqrt{\mathcal A}=10^{30}.
$$
On the sender window **every other term** commutes with $Z_B$. The labels at these stationary sites are diagonal, control gates are off, and the moving stress acts on orbitals. This is an operator identity even for erroneous label strings. Set

```math
 W(x)=\exp[-i Z_B\int_{-\infty}^x C(y)\,dy].
```

The primitive vanishes before and after the window since $\int_0^1 f=0$. If this term alone is removed, left multiplication of the new propagator by $W(x)$ reproduces the old prescribed propagator from launch. In particular the final joint state is unchanged. **All** couplings to the field, its contact terms and the load remain in the program. Erasing the spatial source itself would erase the transmission.

The argument requires a common program and an exactly vanishing integral. With mobile occupancy masks the coefficient generally fails to commute with the kinetic energy. For a definite sign it acts as a number on a perfectly placed trial packet, which is a weaker fact. A bound on its defect, such as the separate R55 packet calculation, is then needed.

## 2. A time-independent operator

Let $P=-i\partial_x$ on the line and use $|P|$ as the bare clock energy. The positive carrier energy in the orbital band is
$$
 E(x)=\sum_j \sqrt{M^2+|p_j|^2/b(x)^2},\qquad
 M=10^{13},\qquad |p_j|\le1.3M .
$$
This includes the stationary slots at zero momentum. Extend $E$ by its constant endpoint values outside $[0,T]$. Write $N$ for total oscillator occupation. Let $V_I(x)$ denote the full [R55 interaction, section 2](../Base/Recorder.md), in the **free field** picture only, with $C Z_B$ removed and set to zero outside the program. In particular the orbital dynamics have not been transformed away. Use the static operator
$$
 \boxed{K=|P|+E(X)+N+e^{-iXN}V_I(X)e^{iXN}.}
$$
Functions of $X$ multiply a wavefunction of clock position. This chooses the price of each free oscillator quantum in the incoming and outgoing regions to be one. Passing to the $N$ picture for stipulated increasing $x$ recovers the original field-mode functions exactly. This convention specifies an autonomous realization of the record experiment. It does **not** derive the physical free stress of those quanta. No scalar vacuum energy, clock stress or gravitational constraint for $K$ is inferred from it.

The interaction consists of bounded matter terms and linear oscillator forces with uniformly square-summable operator norms in the fixed orbital band. The creation and annihilation bounds in the recorder give a bound by a constant times $`\|(N+1)^{1/2}\psi\|`$ plus a bounded term. Thus the interaction is infinitesimally operator bounded relative to $|P|+N$, and infinitesimally form bounded as well. The standard self-adjoint perturbation theorem gives a self-adjoint Hamiltonian on the free domain, bounded below. A constant can shift the overall energy origin. The **clock** energy itself is positive without such a shift. No numerical estimate of an interacting ground energy is required by the result.

The equivalent kinetic convention $W K W^\dagger$ replaces $|P|$ by $|P+C(X)Z_B|$. It restores the intermediate sender phase by a momentum coupling. Outside the pulse the multiplication $W$ is identity. The memory readout commutes with $W$. The corresponding work observable in that convention is the conjugated momentum. This is different from adding $C(X)Z_B$ outside the absolute value, tested in section 6.

## 3. A translating trial state that retains all orbital phases

Prepare a product of the R55 input with

```math
 g(x)e^{i\Omega x},\qquad
 g(x)=\sqrt{128/(35w)}\,\sin^4(\pi x/w)\,\mathbf1_{[-w,0]}(x),\quad
 w=10^{-6},\quad \Omega=2\times10^{18}.
```

The clock is normalized. Its bare mean energy lies between $\Omega$ and $\Omega+1.3\times10^7$ by the first derivative bound below. Write $r$ for the external parameter of the autonomous unitary $e^{-irK}$, and follow it until $r=T+w$. No gate is switched by $r$.

Use the reference of the recorder. Spin gates are unmasked throughout their finite windows. Load couplings, gate field forces and gate contacts are omitted only from the reference. The signed signals and their contact terms remain, with the sender loop removed. Let $\psi(x)$ be that spin and field trajectory, including the free $N$ rotation. It is constant before launch on the vacuum input, and evolves by $N$ after the last gate. In the joint orbital momentum basis, with initial amplitudes $a_p$, the trial is

```math
 \Phi_r(x,p)=g(x-r)e^{i\Omega(x-r)}a_p
 \exp\left[-i\int_{x-r}^x E_p(y)\,dy\right]\psi(x).
```

It solves exactly the reference equation with the signed clock $P$ in place of $|P|$. It starts in the required product state. The difference of orbital endpoint energies in its spatial phase derivative is
$$
 \Omega+E_p(0)-E_p(x)\ \ge\ \Omega .
$$
The sign follows from the carrier redshift and $x-r\le0$ on support. Bounding both giant orbital phases as errors would lose precisely this work credit.

### How much of the old error budget survives?

The clock delays launch by at most $w$ while the packets continue to fly. The total conformal duration in the packet proof becomes less than $0.332732+w<1/3$. The carrier center shift is at most $w$. At a gate, the localization radius plus nominal travel and delay is less than $0.0000434+0.000005+w<0.00005$. Thus the same packet tail applies uniformly. All 29,472 exchanges remain included. The coherent amplitudes stay below 7000 and the reference bit error amplitude is below 0.0218, by the recorder calculation.

We need the integral over $r$ of a norm over $x$, so an integral bound for each offset separately would be insufficient. Use the supremum on $r-w\le x\le r$. The load drive is bounded pointwise by $5\cdot142\cdot14001\cdot10^{-12}$, the load self terms by $10^{-16}$, and the load-signal term by $10^{-12}(3503\cdot23.5+70)/4$, using $|f|\le1$. Multiply by $0.55+w$.

For a gate of $z$ width $d\ge10^{-5}$, its unit-area proper-time profile $z'q_d$ has maximum at most $18\cdot2.2/d$. Its broadened time support has length at most $d/8+w$. Their product is below 10. Thus multiply the original integrated gate drive, load-gate and direct mask bounds by 10. For the quadratic term bound each broadened pair integral of $z'q_i q_j$ by $10\cdot 2.2/d_{\min}$, safely covered by 100 times the old bound. The [script](check.py) uses rounded-up inputs from the [seven-term budget](../Base/budget.txt). These estimates compare the actual and trial interactions, with no assumption of independent errors.

## 4. Keeping the positive clock on the intended path

The remaining defect is $(|P|-P)\Phi_r$. We give the tail estimate in detail since a bound on clock position or mean energy would not control this defect.

### Removing large oscillations for the estimate only

Let $G(x)$ be the reference spin gate Hamiltonian and $c(x)$ the reference scalar contact on a signal. On the unanimous reference strings each self-contact is the same on both signs. Write $\Phi(v)=a^\dagger(v)+a(v)$ for a linear field operator in this paragraph only. On the sender pulse let $\ell(x)$ be the coherent expectation of its linear force on the reference branch. The sender is a definite sign and the two receiver strings see the same sender field. Set $\ell=0$ elsewhere. Define
$$
 Q=G+(c+\ell)I,\qquad
 B=\Omega I+E(0)-E(x)-Q(x),\qquad
 D=\partial_x-iB.
$$
These subtractions are used to bound derivatives. They make **no modification** to $K$ or to the trial. At each time $B$ commutes with its first three derivatives where defined. All simultaneous spin gates commute and the orbital operators are diagonal. Different times need not commute. In particular a gate and a subsequent signal need not commute.

Here are uniform bounds on each smooth piece, with derivatives in proper time:

```math
 \|Q^{(j)}\|\le10^{14}(10^8)^j\quad (0\le j\le3),\qquad
 B\ge p_* I,\quad p_*=10^{18},\qquad
 \|B^{(j)}\|\le d_j,\quad (d_1,d_2,d_3)=(2\cdot10^{22},2\cdot10^{30},2\cdot10^{38}).
```

Outside the gates and signals $Q=0$. We also use, for $0\le j\le3$,

```math
 \|D^j\Phi_r\|_{L^2_x}\le g_*^j,\qquad
 \|D^j\Phi_r(x)\|\le 2w^{-1/2}g_*^j,\qquad g_*=6.8\times10^7 .
```

**Verification of these constants.** In the field picture the magnitude of the force coefficient on a real spatial mode $k$ for a signal of strength $q$ with profile $P_s$ is obtained from

```math
 v_{I,k}(x)=q\,\frac b{12}\,f(z-j)\,
 k^{3/2}(P_s)_k\,\bar g_k(x)/\sqrt{C_0}.
```

Here $j=1,2$ denotes the sender or receiver, signs are suppressed, and $C_0>1$. The waveform mode solves $`(b^3g'_k)'=-k^2 b^3 a^2g_k`$ with $a^2=2/[b^2(b^3+2)]$. The energy contraction in the wave note gives $|g_k|\le1$ and $|g_k'|\le ka\le k$ during both signals. The equation and one derivative give bounds $2k^2,4k^3$ for orders two and three since $k\ge10\pi$, $|h|\le3$, $|h'|\le18$, $|(a^2)'|\le9$, $h=b'/b$.

For the normalized radial sender $`S\propto(1-|X|^2/r_0^2)_+^6`$, $r_0=1/50$, and receiver $-r_0^2\Delta S$, the script integrates
$`M_j=\sum k^{2j}|(P_s)_k|^2`$ by successive Laplacians and one gradient for odd $j$. The needed derivatives are square integrable across the join. The square root of $`\sum k^{3+2j}|(P_s)_k|^2`$ is at most $(M_{j+1}M_{j+2})^{1/4}$. Applying the product rule, the derivative norms of the field-picture coefficients are bounded by
$$
 v_B:\ (8\cdot10^5,7\cdot10^8,5\cdot10^{11},6\cdot10^{14}),\qquad
 v_A:\ (8,7000,7\cdot10^6).
$$
The script uses $q=23.5$ and $1/200000$. No third derivative of the less smooth receiver force enters.

The reference displacement in this picture has derivative $-iv_I$ on the given branch. Therefore $\ell=2\Re\langle v_I,\gamma_I\rangle$ and its derivatives through order three obey the product rule with the above sender bounds and $`\|\gamma_I\|\le7000`$. Direct substitution into the contact gives
$$
 c=\frac{q^2 f^2}{576}\left[2b(b^3+2)M_1-36 z'M_0\right].
$$
For $G$ sum at most 45000 profiles $\pi z'q_d$ times contractions. The code bounds derivatives through order three of $b,z',f(s)$ and the unit gate polynomial by $(7/3,3,9,135)$, $(18,81,675,20000)$, $(1,14,96,8000)$ and $(3,840,4200,10^6)$ respectively. These follow by differentiation on the stated intervals. For the orbital derivatives use $(\log E_j)'=-h y_j$, $y_j=|p_j|^2/(b^2 E_j^2)$ for an individual slot and $y_j'=-2hy_j(1-y_j)$. With $|h''|\le270$ and total $E<10^{18}$ this verifies the bounds for $B$.

After peeling off the orbital phase, $D$ acts on the spin-field part as $\partial_x+iQ$. In a gate the remaining generator is $N$. On a signal it is $L=N+\Phi(v)-\ell$, with $v=e^{-ix}v_I$ and diagonal signs understood. In the displaced frame at the instant in question, $N$ becomes $`N+\Phi(\gamma)+\|\gamma\|^2`$ and the sender's linear expectation cancels. The receiver's linear expectation is at most $2\cdot8\cdot7000$. On sectors through three excitations the respective bounds for $L,L',L''$ conjugated by that same displacement are
$$
 L_0=5.4\times10^7,\qquad L_1=3\times10^{13},\qquad L_2=3\times10^{16}.
$$
For the derivatives, differentiate **before** displacement and bound each remaining scalar shift separately. Each factor increases excitation number by at most one. Branches are orthogonal in the spin labels on a signal. On a gate the free $N$ acts identically on the spin space. Thus all products needed on the translated vacuum are controlled. $Q$ commutes with the residual generators on each piece. Derivatives of orders one to three after the subtraction cost at most $L_0$, $L_0^2+L_1$ and $L_0^3+3L_0 L_1+L_2$, respectively, each bounded by the corresponding power of $5.5\times10^7$. For the clock envelope, the finite trigonometric expansion of $\sin^4$ gives derivative bounds $(4\pi/w)^j$ in $L^2$ and $2w^{-1/2}(4\pi/w)^j$ pointwise. Its first three derivatives vanish at the joins. The product rule proves the two $D$ estimates.

### Three integrations by parts

At Fourier momentum $-k$, $k>0$, put $R=(k+B)^{-1}$ and $\mathcal T Y=D(RY)$. Integration by parts uses
$$
 \partial_x(e^{ikx} RY)=i e^{ikx}Y+e^{ikx}\mathcal T Y.
$$
Thus the bulk after three integrations involves $\mathcal T^3\Phi_r$. Write $a_j$ for bounds on the derivatives of $R$ after factoring out $`1/(k+p_*)`$. Differentiating the inverse gives

```math
 a_1=d_1/p_*,\qquad
 a_2=2a_1^2+d_2/p_*,\qquad
 a_3=6a_1^3+6a_1 d_2/p_*+d_3/p_*.
```

Using the pointwise commutations and the product rule gives
$$
 \mathcal T^3=R^3 D^3+6R^2 R'D^2+
 [7R(R')^2+4R^2R'']D+
 (R')^3+4RR'R''+R^2 R'''.
$$
Consequently the spatial integral of the norm is at most $`\sqrt w\,U/(k+p_*)^3`$, with

```math
 U=g_*^3+6a_1g_*^2+(7a_1^2+4a_2)g_*+a_1^3+4a_1a_2+a_3 .
```

At gates and signals the joins through order two of the coefficients suffice to cancel all boundary terms. At $0,T$ the orbital derivative can jump, though $B,\Phi_r,D\Phi_r,D^2\Phi_r$ are continuous. At either point the remaining jumps are in $R\mathcal T\Phi_r$ and $R\mathcal T^2\Phi_r$. For the first use $`\|R R'\|\le d_1/(k+p_*)^3`$. For the second use
$$
 R\mathcal T^2=R^3 D^2+3R^2R'D+R(R')^2+R^2R''.
$$
Together they cost at most $`2w^{-1/2}J/(k+p_*)^3`$ at each endpoint, where

```math
 J=2d_1+6a_1g_*+2(a_1^2+a_2).
```

Each endpoint meets the moving support for at most $w$ of the external time $r$. Finally $`\int_0^\infty k^2/(k+p_*)^6\,dk=1/(30p_*^3)`$. With the normalized Fourier transform and multiplier $2k$ the result is

```math
 \int_0^{T+w}\|(|P|-P)\Phi_r\|\,dr
 \le \frac{\sqrt w}{5p_*^{3/2}}\big[(0.55+w)U+4J\big]
 <6.68\times10^{-8}.
```

Only the signed reference solution was used for this estimate. The actual clock is free to reflect or become entangled. Integrating the full Schrödinger defect against the unitary generated by $K$ gives total final norm error below $5.55\times10^{-6}$, including section 3.

## 5. A bit and a detectable gain of clock energy

There are 14736 traveling slots. Each initial packet has $1.24999<|p|/M<1.25001$ on its full momentum support. At $b(T)>2.3$ each of their energies has fallen from above $1.60M$ to below $1.14M$. The resting energies do not change. Hence on the trial support
$$
 \Delta E=E(0)-E(T)>14736\cdot0.46M=6.77856\times10^{16}.
$$
The final trial is entirely past the program. For its joint orbital component $p$ and occupation number $n$, its clock phase slope is $\Omega+\Delta E_p-n$. The free energy credit is reduced by the energy in the field in this convention. The expectation of $P+N+E(T)$ in this trial is exactly the initial expectation of $P+N+E(0)$. This is not a zero-work spin-only calculation.

Project the final trial onto $P<\Omega+6\times10^{16}$. Its norm is at most

```math
 \frac{\|g'\|_2+\|N\psi(T)\|}{6.77856\times10^{16}-6\times10^{16}}
 <10^{-8}.
```

Indeed $P-\Omega-\Delta E$ has absolute value at least the denominator on that joint spectral subspace, and its action on the trial differentiates only the envelope and the free field phase. The incoming momentum was concentrated about $\Omega$ with standard deviation less than $1.3\times10^7$. No initial projective clock measurement is made.

The clock projection commutes with the memory readout. The reference wrong-answer norm is below 0.0218 for either input. The union of the two failure events therefore has actual norm at most $0.0218+10^{-8}+5.55\times10^{-6}$. Squaring and taking the complement proves the joint probability above **0.999524**. This is a probability statement about a final measurement. Norm error alone would not justify a claim about the actual expectation of an unbounded work observable.

### No narrow external read window

The same conclusion holds for a single read at any $r\in[T+w,T+w+10^{16}]$ in the specified constant exit region. There the trial remains a translate with the final memory unchanged. Outside the program its only residual is the positive-clock correction. For $`n\le p_*`$ the momentum slope $\Omega+\Delta E_p-n$ is at least $`p_*`$. A Fourier component of the envelope that reaches negative momentum must therefore have frequency of magnitude at least $`p_*`$. Its negative momentum magnitude is at most that envelope frequency magnitude. The norm cost of the correction on these sectors is bounded by

```math
 2\|g^{(4)}\|_2/p_*^3\le 2(1.3\times10^7)^4/p_*^3.
```

The fourth weak derivative is square integrable because the first three derivatives vanish at the support edges.

For $`n>p_*`$ bound the negative momentum magnitude by $n$ plus the envelope frequency magnitude. Orthogonality in $(p,n)$ gives a cost at most

```math
 2\|N^5\psi(T)\|\left(p_*^{-4}+1.3\times10^7 p_*^{-5}\right).
```

Here $`\|N^5\psi(T)\|\le(5\times10^7)^5`$. After displacement each factor on sectors through four costs at most $7000^2+2\sqrt5\cdot7000+4$. The two spin branches remain orthogonal through the final spin-only controls. The resulting total extra norm error over the stated interval is below $6\times10^{-10}$, inside the same probability margin. This estimate concerns the free exit extension of the device. It assumes that the background program stops changing there. It asserts neither indefinite persistence nor successful repeated monitoring.

## 6. A countertest for a naive clock replacement

Suppose we instead use $K_{\rm bare}=K+C(X) Z_B$. Take the signed translating trial with the original intermediate phase, $W(X)\Phi_r$. Choose $r$ with $z(r)=1.75$ for sign $+1$ and $1.25$ for sign $-1$. At either time the trial is entirely within the sender pulse and the sender string has the definite sign $t$. Write $`c_*=t C(r)>0`$. Then

```math
 c_*\ge (23.5/2)10^{30}\cdot8\cdot(1/2)(3/4)^3,\qquad
 |tC(x)-c_*|\le d=(23.5/2)10^{30}(81+18^2\cdot14)w
```

on the clock support. Put $Y=W(X)\Phi_r$. The momentum of this signed trial has become strongly **negative**. From the spatial derivative of the trial,

```math
 \|(|P|-c_*)Y\|\le\|(P+c_*)Y\|\le d+4\times10^{18}.
```

The first inequality is spectral. The second uses $\Omega$, the carrier credit below $10^{18}$, the envelope derivative and the spin-field derivative bounds. The other terms of $K$ apart from $|P|$ cost less than $2\times10^{18}$ on $Y$, using the same reference and load bounds during the pulse. Hence $`\|(K_{\rm bare}-2c_*)Y\|\le2d+6\times10^{18}`$. The exact bare evolution $\Psi$ preserves $`\|K_{\rm bare}\Psi\|`$, initially below $4\times10^{18}$ since the interaction vanishes on the incoming state. Self-adjointness now gives

```math
 |\langle Y,\Psi(r)\rangle|\le\frac{2d+10^{19}}{2c_*}<0.003 .
```

So the bare positive-clock implementation fails to track that intermediate state. This is a trajectory obstruction for that coupling. It gives no lower bound on the final bit error for every conceivable clock. The successful construction removes the closed phase before choosing the positive kinetic energy.

## Reproduction and scope

Run **python -B check.py**. The [transcript](results.txt) tests the rational bounds for the derivative estimates, reflection integral, launch delay, final projections and failed clock. The reference probability and the seven original error inputs come from the linked R55 calculations, whose replays remain separate. The proof above supplies the operator identities and estimates. This check is neither an integration of the entire quantum computer nor an independent verification of the physical assumptions.

The programmed coordinate drives every laboratory together. The model does not limit clock information to light cones and $|P|$ is nonlocal in clock position. No clock source has been inserted into the scalar stress, and doubling this clock into independent local clocks would be a different problem. The use of a single pass, the external parameter at which one reads the autonomous device, and the initial preparation cost remain explicit assumptions.

