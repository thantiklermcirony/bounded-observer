# Two angular currents and nine quantum records

**R67 · A coupled homogeneous example**  
[Guide](../README.md) · [Recoil checks](check.py) · [Results](results.txt) · [Lean](Angles.lean) · [Compiler transcript](Lean-log.txt)

An instrument can infer a change in an angular kinetic coefficient by moving the angle itself. Give the instrument two ports. Let one port move a reference angle. Let the other move the angle whose kinetic coefficient is unknown. The same clock must give up energy for both motions. The clock slows down and becomes correlated with the instrument. Two pointer coordinates can retain that common factor in a form that permits cancellation after measurement.

**Result.** In the homogeneous quantization below, one state of the clock, geometry, two angles and eighteen pointer coordinates supplies nine paired records. Each port couples linearly to one angular velocity. The readout infers the nine values of the unknown positive kinetic radius to relative precision $0.02h^2$ at spacing $h=\epsilon/12$ with joint success greater than $0.996$. This statement uses one of the three specified radius laws, $0<\epsilon\le1/8$, and a sufficiently large amount of marked material. We retain the full recoil square. A matching inverse-fourth-power dependence on $\epsilon$ for the required material label volume holds at fixed target error in the stated experiment. The prefactors are far apart.

The price includes a restricted homogeneous sector, a specific clock reduction, tuned internal couplings and a collective final measurement. The gravitational degree of freedom participates in the quantum state. Its **mean stress is never substituted** into a classical field equation. Spatial waves, a receiving site, finite gate speeds and local preparation of the collective state are absent. There is an additional obstruction to finite volume moments in this quantization, given in §6.

## 1. A velocity interaction that also drives the angles

Use $8\pi G=c=1$, a flat homogeneous three-torus, positive lapse $N$, vanishing shift and rest labels $Y^i=y^i$. The initial label volume of the torus is $\mathcal V=\int d^3Y$. Let $V=e^x$ be the physical volume per unit label volume, and the scale factor $V^{1/3}$. The zero of $x$ is the chosen unit of volume per label. This is a specified spatial geometry. The curvature being inferred below belongs to a **different** space, that of the fields. Take the scalar metric
$$
                 d\sigma^2+f(\sigma)^2 d\chi_1^2+d\chi_3^2,
       \qquad f=\cosh,\ 1,\ \cos
$$
on a positive patch. Write $u=f^{-2}-1$. Take compact angles with **no spatial winding**. Unlike the [earlier angular comparison](../../../R66/Constraint/README.md), there is also no initial angular kick. The instrument supplies all subsequent angular motion.

Define a material current density by $J^\mu=\varepsilon^{\mu\nu\rho\lambda}\partial_\nu Y^1\partial_\rho Y^2\partial_\lambda Y^3$ with the alternating symbol oriented so that $J^0=1$ at rest. Its scalar density in the material frame is $n=\sqrt{-g_{\mu\nu}J^\mu J^\nu}/\sqrt{-\det g}=1/V$. Use material action density $`-\sqrt{-\det g}\,n^2/8`$. Its rest energy density and pressure are both $n^2/8$, a stiff fluid. This choice makes $x$ cyclic in the rescaled constraint.

For address $j=1,\ldots,9$, introduce canonical pairs $(A_j,a_j)$ and $(B_j,b_j)$ per label, with the lower-case letters the momenta. Add the density
$$
 J^\mu\sum_j\left[
 a_j\partial_\mu A_j+b_j\partial_\mu B_j+
 \epsilon g k_j(\sigma)\big(
       \sqrt{a_j}\partial_\mu\chi_1+
       \sqrt{1-a_j+b_j}\partial_\mu\chi_3\big)\right],\qquad g=\tfrac14 . \tag{1}
$$
Here $g$ as a scalar denotes the coupling. The square roots are functions of **internal momenta**. They divide the two squared strengths into a difference control and a common control. This engineered partition is an input. Neither coupling evaluates $f$, divides by the other port's velocity or queries a curvature label. The earlier [direct comparator](../Exposure/README.md) assumed access to a nonlinear function of the field velocities. This construction moves the calibration into the state and the two physical interaction strengths.

On the prepared support, $1/4\le a_j\le3/4$ and $|b_j|\le1/8$. Outside it extend the two momentum arguments $a_j,b_j$ **inside the square roots only** by smooth saturations into $[0.2,0.8]$ and $[-0.15,0.15]$, agreeing on the prepared intervals. This permits unbounded canonical pointer coordinates and globally defined couplings. There is no bare Hamiltonian of the pointers. Their storage is ideal and degenerate. The material itself has the stated energy.

The density (1) is independent of the spacetime metric. In the homogeneous sector $J^\mu=(1,0,0,0)$, so it is linear in time derivatives. Its label variation vanishes on this sector by spatial homogeneity and the antisymmetry of the current. The material at rest solves its equations there. The total momentum constraints vanish pointwise. All stresses are isotropic. Varying the cyclic pointer coordinates conserves $a_j,b_j$. Variation of their momenta gives the pointer motion, including the reference subtraction. A finite patch or moving spatial modes need separate equations.

Take $h=\epsilon/12$, $s_j=jh$, $d=h/128$, and $k_j(s)=k((s-s_j)/d)$ with $k(t)=(1-t^2)^2$ for $|t|\le1$ and zero elsewhere. These continuously differentiable profiles have disjoint supports and

```math
                      M=\int_{-1}^1 k^2\,dt=256/315 .
```

Read after all nine pulses at $\sigma_f=10h$.

## 2. Exact recoil, including the clock and geometry

Use coordinate-time derivatives temporarily. The gravitational, material and field Lagrangian per label, in addition to (1), is
$$
 -\frac{V\dot x^2}{3N}-\frac{N}{8V}
 +\frac{V}{2N}\big(\dot\sigma^2+f^2\dot\chi_1^2+\dot\chi_3^2\big).
$$
The angular canonical momenta are conserved. Set both to zero. During pulse $j$ the mechanical momenta are then $-\epsilon g k_j\sqrt{a_j}$ and $-\epsilon g k_j\sqrt{1-a_j+b_j}$. They return to zero at each pulse end. The angular **displacements** need not return to zero. Classically the matter current does work on the angular degrees of freedom. The clock provides the energy.

Write $p=-2V\dot x/(3N)$ and $P=V\dot\sigma/N$. Multiplication of the lapse constraint by $V$ gives
$$
 0=-\tfrac34p^2+\tfrac18+\tfrac12 P^2+
    \tfrac12(\epsilon g k_j)^2[1+b_j+a_j u(\sigma)]. \tag{2}
$$
Outside a pulse the final term is zero. In particular both the common and the law-dependent terms from the angular kinetic square are present. The constraint implies that the total homogeneous energy density is $[1/8+\epsilon^2r/2]/V^2$ with $\epsilon^2 r=3p^2/2-1/4$. The pressure equals this density. The clock and both angles share the same stiff equation of state. That is why the division between their energies can change while their sum at fixed $V,p$ stays fixed. The proper-time expansion at fixed $V,p$ is insensitive to the division, while the expansion as a function of the clock reading need not be.

Choose $p<0$ and $0.999\le r\le1.001$. The constraint keeps $p$ constant. On the expanding, increasing-clock branch the generator in $s=\sigma$ is $-P$ with
$$
         P=\epsilon\sqrt{R},\qquad R=r-g^2 k_j(s)^2[1+b_j+a_j u(s)] .
$$
All active $s$ obey $`0<s<0.094`$. For $u=-\tanh^2s,0,\tan^2s$ we have $|u|\le0.01,\ |u'|\le0.22,\ |u''|\le3$ on the pulse supports by direct differentiation, using $\sin s\le s$ and $\cos s\ge1-s^2/2$. Thus $0.927\le R\le1.001$ on the prepared support. Even the saturated continuation stays positive. The proper-time rate of the clock is $P/V$. It changes through every pulse. For the classical trajectories, $dx/ds=-3p/(2P)$, so $0<\Delta x<0.56$ to readout, using $|p|<0.422$. This is less than $\log 2$. It gives a classical expansion factor, without imposing any measurement of initial or final volume.

## 3. What the quantum registers contain

Quantize **after** eliminating the time momentum in (2). This is a choice of reduced quantization. A second-order quantum constraint with a time-dependent frequency would require a separate branch analysis. Use the momentum representation, with effective action unit $\eta=\hbar/\mathcal V$ because the homogeneous action has the overall factor $\mathcal V$. Select the exact zero angular momentum eigenfunctions on the two circles. This leaves no external angular phase reference. On the allowed interval of $p$ and on the full pointer momentum space the Hamiltonian is the real multiplication operator $-P$. All its time slices commute. The unitary from launch through the reading is

```math
                    \Psi_f=\exp\!\left(\frac{i}{\eta}
                        \int_0^{10h}P(s)\,ds\right)\Psi_0 .
```

Except when separable by special choices of parameters, this phase correlates the geometry momentum with the pointer momenta. We never measure $p$. Each pointer position is $i\eta$ times the derivative in its momentum. Its exact Heisenberg increment is minus the corresponding derivative of the integrated $P$.

Suppress $j$ temporarily. Define $I=\epsilon g^2 d M/2$ and denote the normalized increments of $A,B$ in units of $I$ by $X,Y$. Then

```math
    X=\frac{1}{M}\int_{-1}^1\frac{k(t)^2 u(s_j+d\,t)}{\sqrt{R(s_j+d\,t)}}\,dt,\qquad
    Y=\frac{1}{M}\int_{-1}^1\frac{k(t)^2}{\sqrt{R(s_j+d\,t)}}\,dt . \tag{3}
```

The increments are multiplication operators. Equation (3) includes the derivative of the full kinetic square on a dynamical background. The factor common to the two readings is neither known nor replaced by its mean.

The final positions commute with each other since they are conjugated by the same unitary. They need not commute with the increments in (3). To control their **joint outcomes**, bound the norms of combinations of the final positions on the prepared state before applying any nonlinear transformation to the outcomes.

## 4. A finite joint guarantee

Use the product of real, normalized, half-sine packets on each stated momentum interval, including the interval of $p$ determined by $r$. On $[l,l+w]$ the wavefunction is $\sqrt{2/w}\sin(\pi(z-l)/w)$, extended by zero. Its weak derivative has norm $\pi/w$. Hence the initial pointer derivative norms are $2\pi$ and $4\pi$. In particular, no sharp pointer position and momentum are assumed together.

**Theorem.** If
$$
                       \eta\le \frac{I h^2}{65536}, \tag{4}
$$
one common readout yields nine estimates of $f(s_j)$ with simultaneous relative error at most $0.02 h^2$ except with probability below $0.004$. The same operation and preparation work for all three laws. A finite number of position bins suffices.

**Proof of the deterministic increment bounds.** Let $u_j=u(s_j)$. Define a known offset

```math
                     Y_*=\frac1M\int_{-1}^1
                             \frac{k^2}{\sqrt{1-g^2 k^2}}\,dt
                           \in[1,1.04].
```

Since $|R-(1-g^2 k^2)|\le0.001+g^2(1/8+0.75\cdot0.01)$ and the absolute derivative of the inverse square root is below $0.57$ on $[0.927,1.001]$, we have $`|Y-Y_*|<0.006`$.

The variation within an exposure matters. At fixed $|t|$ write
$$
                 w(z)=\big[r-g^2 k(t)^2(1+b_j+a_j z)\big]^{-1/2}.
$$
Then $`0<w\le1.04`$ and $|w'|<0.03$ for $|z|\le0.01$. Pair the points $`s_j\pm d\,t`$ and write $`u_\pm=u(s_j\pm d\,t)`$. Their contribution to the difference in (3) has the factor

```math
 \sum_\pm w(u_\pm)(u_\pm-u_j)
 =w(u_j)(u_++u_- -2u_j)
       +\sum_\pm [w(u_\pm)-w(u_j)]\,(u_\pm-u_j).
```

By the bounds on $u',u''$ the absolute value is at most $(1.04\cdot3+2\cdot0.03\cdot0.22^2)d^2 t^2<4d^2$ away from $d=0$. The two halves of the pulse are equally weighted by $k^2$. Therefore $|X-u_j Y|\le2d^2$. This bound uses the symmetry of the interaction, without assuming a symmetric response of the clock.

**Quantum fluctuations.** Write $\mathsf A,\mathsf B$ for the final position operators divided by $I$, in the Heisenberg representation. Applying the triangle inequality before measuring gives

```math
 \begin{aligned}
 \|(\mathsf A-u_j\mathsf B)\Psi_0\| &\le
   2d^2+(2\pi+0.01\cdot4\pi)\eta/I
   \le 0.00023 h^2,\\
 \|(\mathsf B-Y_*)\Psi_0\| &\le
     0.006+4\pi\eta/I < 0.007 .
 \end{aligned} \tag{5}
```

Neither statement would follow from simply treating $X,Y$ as noiseless outcomes of separately measured momenta.

Let $\alpha,\gamma$ be the measured dimensionless positions. By the spectral second-moment inequality and the union bound, every pair satisfies

```math
                |\alpha-u_j\gamma|\le h^2/64,\qquad
                |\gamma-Y_*|\le0.49
```

except on a set of probability at most
$$
               9\left[(64\cdot0.00023)^2+(0.007/0.49)^2\right]<0.004 .
$$
The nine sites in clock distance do not need statistically independent errors. On this event of joint success $0.51\le\gamma\le1.53$ and $|\alpha|<0.017$. Bin both scaled positions on $[-2,2]$ to absolute rounding error at most $h^2/1024$, with overflow classified as failure. For the rounded numbers $\bar\alpha,\bar\gamma$, let
$$
                 \widehat u_j=\bar\alpha/\bar\gamma,\qquad
                 \widehat f_j=(1+\widehat u_j)^{-1/2}.
$$
Declare failure for invalid denominators. The good event gives $|\widehat u_j-u_j|\le 2(1/64+1.01/1024)h^2<0.034h^2$. Because $|u_j|\le0.01$, differentiating the square-root ratio bounds $|\widehat f_j/f(s_j)-1|<0.02h^2$. This proves the theorem with finite resolution.

For a spacing of $\ell=1,2,3$ steps, compare the average of the two outside values with the middle value wherever the triple fits. The exact ratio is $\cosh(\ell h)$, $1$, or $\cos(\ell h)$. Any of the nine numbers can appear in several triples. All ratios still have absolute error below $0.05h^2$, since the worst relative factor is $(1+0.02h^2)/(1-0.02h^2)$ and $\cosh(3h)<1.01$. In particular, at one step the thresholds $1\pm h^2/4$ identify the correct row. The curved gaps from one are at least $11h^2/24$ by the power series for $`0<h\le1`$. Read the [nine-point recurrence](../../../R66/Return/Nine.md) as a constraint on exact ratios. These noisy records give bands and can be checked for compatibility. They cannot prove exact stationarity or eliminate arbitrary between-sample structure. The three constant-curvature alternatives give explicit regularity and separation bounds here.

## 5. A matching exponent, with its resource defined

Equation (4) is a sufficient bound on the amount of marked matter since $I$ is proportional to $\epsilon^2$. At fixed $\hbar$ it costs $\mathcal V=O(\epsilon^{-4})$ for the stated precision and success target, in the sense that such a choice suffices. For $\hbar=1$ and $\epsilon=1/8$, the displayed sufficient label volume is about $2.34\times10^{15}$. Halving $\epsilon$ multiplies it by 16. No efficient control or optimum coefficient is claimed.

A lower bound holds even for a final collective measurement with access to the geometry in this model. Compare any curved row with the flat one at the same initial state, supported in the stated $p$ and pointer intervals and zero angular momenta. On a pulse, the two positive square roots obey
$$
 |P_f-P_{\rm flat}|=
 \frac{\epsilon g^2 k_j^2|a_j u(s)|}{\sqrt{R_f}+\sqrt{R_{\rm flat}}}
              \le \epsilon^3 ,
$$
since $|u(s)|\le 1.03 s^2$ here and $s<\epsilon$. At other times the generators agree. The clock interval is shorter than $\epsilon$. The norm of the difference of the two unitaries on this support is at most $\epsilon^4/\eta$ by $|e^{ix}-e^{iy}|\le |x-y|$. A purification gives the same bound on the trace distance for arbitrary common initial mixtures with a spectator system, since the pure-state trace distance is at most the vector distance and discarding systems cannot improve discrimination. If a decision is correct with probability at least $1-p_{\rm err}$ on each row, declaring the flat result must differ in probability by at least $1-2p_{\rm err}$. Thus

```math
                  \mathcal V \ge \hbar(1-2p_{\rm err})\,\epsilon^{-4}.
```

Nine estimates at the accuracy above allow that decision. This proves the matching power for fixed error below one half in the stated experiment. For a smaller fixed target error than the displayed sufficient estimate, one can narrow the $b,p$ packets, use a narrower fixed fraction $d/h$, and reduce the fixed prefactor permitted in (4). For clarity, the reference variation from the $a_j u_j$ term is also small as $\epsilon$ decreases. Section 4 alone proves the fixed target $0.004$.

More explicitly, for a target $`0<p_{\rm err}<1/2`$ in the limit $\epsilon\to0$, first choose a small constant $\delta>0$ with $`9[(64\delta)^2+(\delta/0.49)^2]<p_{\rm err}`$. Choose $d/h$ small enough for $2(d/h)^2<\delta/2$. Restrict $|r-1|$ and $|b_j|$ to sufficiently small fixed positive intervals around zero so that $0.57(|r-1|+g^2|b_j|)<\delta/4$. The remaining $0.57g^2|a_j u|$ is below $\delta/4$ for sufficiently small $\epsilon$. Initial pointer derivative norms are now larger finite constants. Decrease $\eta/(I h^2)$ enough that the two packet terms in (5) are each below $\delta h^2/2$. The same argument applies without changing the exponent. No such change is needed for the numerical trial.

## 6. Assumptions that matter physically

- **A clock reading is a conditioning operation.** This calculation uses $\sigma$ as the time coordinate of the quantum reduction and material profiles that switch at prescribed field values. It accounts for the variation in the relation between proper time and this clock. It supplies no independent quantum detector that realizes a perfect clock reading.
- **The label volume is not a bound on physical volume.** It counts the integral of the conserved material current on a slice. In the classical model the proper volume is $\mathcal V e^x$. The quantum packets used here have compact support in $p$. The usual Fourier position readout of $x$ cannot have both $\langle e^x\rangle$ and $\langle e^{-x}\rangle$ finite in such a nonzero state. Indeed finiteness of both makes the wavefunction integrable in norm against $e^{c|x|}$ for $`0<c<1/2`$ by Cauchy–Schwarz. The Fourier transform then extends analytically to a strip. It vanishes on an open real interval outside the prepared support, so must vanish identically. The argument applies to the vector of all remaining variables by taking scalar components. This obstruction also affects simultaneous bounds on the usual volume and the integrated stiff-fluid energy. The reduced Hamiltonian and the probability bounds above remain finite. A physically finite-energy spacetime preparation needs further work.
- **Spatial access is missing.** The angular current coupling is expressed locally before reduction. Its quantum records here are homogeneous modes. A larger initial torus also increases the distance over which a collective mode would have to be prepared or read. A local implementation cannot count the whole torus for free. The [earlier causal analysis](../../../R66/Causal/README.md) addresses this issue for different circuits.
- **Stiff matter and degenerate records are special choices.** The spatial stress at a given volume has no remaining dependence on which homogeneous component paid the kinetic energy. Nonzero gradients or a pressure-sensitive internal memory could invalidate that simplification. The separate numerical checks do not test those degrees of freedom or a laboratory apparatus.

## 7. Check scope

The [Lean file](Angles.lean) checks nine selected algebraic results, including the kinetic cancellation, clock margin, symmetric-pair argument, ratio estimate, variance budget and final scalar implication for distinguishability. The action reduction, operator statements and Fourier obstruction are written derivations.

The [script](check.py) differentiates both phase controls numerically and integrates the exact quantum second moments using the momentum probabilities of the initial packets. Because the initial amplitudes are real, the derivative contribution multiplied by $i$ and the real displacement contribution have zero real cross term. For each record the unaddressed momenta integrate to one, even though all records share the same geometry momentum. The results at two quadrature orders are compared. The quoted finite guarantee follows from (5), without relying on that numerical integration. [Results](results.txt) and [compiler log](Lean-log.txt) are included.
