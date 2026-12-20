# Which source paid for the outgoing wave?

[Illustrated guide](When-the-Meter-Returns.pdf) · [Two meters](Pair.md) · [Returning source](Actuator.md) · [Radiation](Radiate.md) · [Checks](Reserve.py) · [Transcript](Reserve.txt)

Start the two instruments together. Run both choices of sign on each. If the two waves reinforce each other, the sources together must supply more energy than when they partly cancel. **At least one instrument must then pay differently depending on the other instrument's sign**, provided these are the only two supplies. A separate check is possible. Change one start time slightly and measure the phases in the two control experiments. Their slopes predict that same difference in energy.

**[P] Scope.** We use the outgoing continuum field, sign controls, vacuum and prescribed coherent displacements of [Pair, sections 2–4](Pair.md). We add explicit energy accounts. Neither a Bell score nor energy conservation by itself selects this model. Sections 4–6 separate three questions.

* How much information about the signs has to be available in finite supplies?
* Can a machine with only sharp energy levels emit this continuum signal under exact conservation?
* What changes if it has a continuous but bounded range of energies?

## 1. One number from two different measurements

Use signs $a,b=\pm1$ and let $f_A,f_B$ be the two single-source displacement vectors of the outgoing field. These vectors include all propagation directions, polarizations and frequencies. The field for fixed signs has displacement $af_A+bf_B$. Write $\Omega$ for multiplication by positive angular frequency on the one-particle space. Subtract the vacuum energy. For a coherent state the mean emitted energy is

```math
 E_{ab}=\langle af_A+bf_B,\hbar\Omega(af_A+bf_B)\rangle
       =E_A+E_B+2ab E_\times,\qquad
 E_\times=\mathrm{Re}\,\langle f_A,\hbar\Omega f_B\rangle .
```

We use inner products linear in the second entry, with energy pairings understood as forms. Let
$$
 \Delta_E=\tfrac12(E_{++}+E_{--}-E_{+-}-E_{-+})=4E_\times .
$$
Any response additive in the two separate signs drops out. A positive $\Delta_E$ means equal signs cost more.

Delay A's entire command by $\delta$, keeping B fixed. The free-field displacement becomes $e^{i\Omega\delta}f_A$. Denote the retarded gains by $u(\delta)$ from B to A and $w(\delta)$ from A to B, using the signs of Pair. The distinction between the two directions also appears for scalar fields in [Hidaka, Iso and Shimada, p. 10](https://arxiv.org/pdf/2211.09441#page=10). With $iL_i=a^\dagger(f_i)-a(f_i)$ for the integrated kicks, the canonical commutator gives

```math
 u(\delta)-w(\delta)=i[L_A(\delta),L_B]
 =-2\mathrm{Im}\,\langle e^{i\Omega\delta} f_A,f_B\rangle .
```

Only the difference removes the time ordering. Finite first energy moments suffice to differentiate by Cauchy–Schwarz.

For the same controls as in Pair measure the second quadrature too. Define
$$
 z_A=\tfrac12\sum_b\left(\langle X_A\rangle_{+,b}
              -i\langle Y_AZ_B\rangle_{+,b}\right)=e^{-2v_A} e^{2iu},
$$
and define $z_B$ by exchange. Here $X_A,Y_A,Z_A$ denote qubit axes. Correct known local phases and take continuous arguments $\phi_i=\arg z_i$ around coincidence. In this model
$$
 \boxed{\quad \Delta_E=\hbar[\phi_A'(0)-\phi_B'(0)] .\quad}
$$
The derivative is with respect to A's delay in both experiments. At the symmetric optimum $u=w=\pi/4$, it is the real quadratures that change to first order. Looking only at the sine contrasts misses the effect. The formula assumes unchanged pulse shape, stationary free propagation and no extra delay-dependent record phases. It tests the complete outgoing field. A selected fraction collected by a receiver need not have the same contrast.

## 2. The size and sign for the two finite sources

Use the cubic spline command of Pair with time scale $T$, centre separation $R$, $x=R/T=1/2$ and $c=1$. Denote its strength by $\Lambda=q^2T/(16\pi\hbar\mu R^5)$ as there. Normalize by the energy of one point source,

```math
 E_*=\frac{q^2}{12\pi\mu T^5}
     =\frac43\Lambda x^5\frac{\hbar}{T}
     =\frac{\Lambda}{24}\frac{\hbar}{T}.
```

The following results concern the continuum command. Its spatial and time averages are taken on amplitudes before squaring.

Let $z$ be the directional cosine along the axis. Summing the two transverse traceless polarizations gives the normalized density $p(z)=15(1-z^2)^2/16$ on $[-1,1]$. For a pair of source elements put $r$ equal to their axial centre separation divided by $T$, including shifts along the active line. Let $U$ be their internal time delay difference plus a projected radial displacement difference, all divided by $T$. Choose the signs so the relative phase at frequency $y=\omega T$ has argument $y(rz+U)$. The radial displacement law is isotropic and independent of the line variables, so $(r,U)$ is independent of $z$. The two entries $r,U$ may be correlated.

For the radial source $r=x$. For the [axial actuator](Actuator.md), use independent uniform variables $l,h$ on $[0,F]$ per source element. The time delay is $l+h$ and the spatial shift is $(l-h)/2$. Here $F=R/50$ and each radial smoothing has radius $d\le R/100$. Thus $0.49\le r\le0.51$ and $\mathbb E r=x$. In the radial example $d\le R/10$. In both, $|rz+U|\le0.6$.

The spectral energy weight of a single point command is $y^6\mathrm{sinc}^8(y/2)$. Its cosine transform, divided by its integral, is especially simple. The autocorrelation polynomial $a$ of Pair gives

```math
 \frac{1}{20\pi}\int_0^\infty y^6\mathrm{sinc}^8(y/2)\cos(ys)\,dy
 =-a^{(6)}(s)/20=1-\tfrac74 |s|\quad (|s|\le1).
```

This follows by six derivatives of the inverse Fourier integral, absolutely convergent at that order. Consequently

```math
 \Gamma=\frac{E_\times}{E_*}=1-\tfrac74\mathbb E|rz+U|.
```

For either self energy replace the centre separation $x$ by zero and keep the two independent copies of the internal variables. Call that argument $V$.

For $|u|\le r$ direct angular integration gives
$$
 \mathbb E_z|rz+u|=\frac{5r}{16}
    +\frac{15}{16}\left(\frac{u^2}{r}-\frac{u^4}{3r^3}
                                  +\frac{u^6}{15r^5}\right).
$$
Indeed the second derivative in $u$ is $2p(u/r)/r$ and the first vanishes at zero. Use $r_{\min}$ as a lower bound on $r$. Each radial projection has variance at most $d^2/3$. With $F=0$ for the pure radial source,
$$
 \mathbb E U^2\le \frac{F^2+2d^2}{3T^2},\qquad
 \mathbb E V^2\le\frac{F^2+2d^2}{3T^2}+\frac{F^2}{84T^2}.
$$
The last term uses $\mathbb E z^2=1/7$. It follows that
$$
 \frac{93}{128}-\frac{105}{64r_{\min}}\mathbb E U^2
 \ \le\ \Gamma\ \le\ \frac{93}{128}.
$$

| Command | Lower bound on $\Gamma$ | Lower bound on $\Delta_E T/\hbar$ |
|---|---:|---:|
| Radial with $\Lambda=1/2$ | $923/1280$ | $0.060$ |
| Axial with the calibrated gain of Pair | $13017/17920$ | $0.054$ |

For the last row, Pair gives $`1.49 < D_* \le 1.57/(0.98)^5`$, so $`0.45 < \Lambda=\pi/(4D_*) < 0.53`$. The bounds do not need the detailed radial density. For a point pulse, differentiating the independent retarded polynomial of Pair gives $-D_{1/2}'(1/2)=31/1024$. This agrees with $\Gamma=93/128$ after restoring its normalization. The checker compares both polynomials with a general axial separation and a symmetrized extra delay.

## 3. A finite timing test

Use central differences at $\delta=\pm h$ for both slopes in section 1. Call the resulting energy estimate $\Delta_h$. The frequency integrand acquires a factor $\mathrm{sinc}(\omega h)$, the characteristic function of a uniform delay in $[-h,h]$. Thus $`\Delta_h/(4E_*)`$ uses the same formula as $\Gamma$ with an independent uniform addition to $U$ of half-width $h/T$. For $h=T/100$ all arguments remain inside the polynomial range. Convexity and the second derivative bound $2p(0)/r_{\min}$ give

```math
 0\le\frac{\Delta_E-\Delta_h}{4E_*}
 \le\frac{105}{64r_{\min}}\frac{h^2}{3T^2}
 < 0.000112 .
```

The phase difference used in the numerator is the argument of $z_A(h)z_B(-h)\overline{z_B(h)z_A(-h)}$. Its magnitude on the intended continuous branch is $`2h|\Delta_h|/\hbar\le8hE_*/\hbar<0.0018`$ radians, since $|\Gamma|\le1$ and $\Lambda<0.53$. Hence the principal argument suffices in this model. The small angle also makes the precision requirement stringent.

This bounds the substitution of finite timing offsets. It gives no estimate of the statistical or instrumental error. Fix the pulse and calibrations before the timing runs. Separately compare the four definite-sign energy accounts, averaged by parity. After subtracting other measured energy transfers, a discrepancy larger than all allowances rejects at least one assumption behind the joint model. This would be a test of its consistency even if the joint Bell score agreed.

## 4. The local reserves cannot both be indifferent to the remote choice

Use a closed energy account between preparation and readout. Label energies are degenerate or unchanged. The initial apparatus energy is common to all four inputs, or has zero parity contrast. Suppose all final energy outside the outgoing field is accounted for by the sum of two apparatus observables $H_A,H_B$ with no residual interaction energy. Include clocks and controls. Any other varying store must be measured separately. Write $R_i(a,b)$ for the final mean of $H_i$. Conservation gives

```math
 \tfrac12\sum_{a,b}ab\,[R_A(a,b)+R_B(a,b)]=-\Delta_E .
```

If $R_A$ depends only on $a$ and $R_B$ only on $b$, the left side vanishes. Even shared random fluctuations with such local marginals cannot pay the bill. In the examples the pulses overlap each other's causal futures. This effect allows ordinary causal exchange.

Let $m_A=\max_a|R_A(a,+)-R_A(a,-)|$ and define $m_B$ with the roles reversed. The triangle inequality gives $m_A+m_B\ge|\Delta_E|$. If the local energy ranges have widths $B_A,B_B$ and $B=B_A+B_B$, at least one pair of local reserve states for a fixed local choice and opposite remote choices has trace distance at least $|\Delta_E|/B$. Indeed a change of mean of an observable of width $B_i$ is bounded by $B_i$ times trace distance. Here trace distance means half the trace norm of the state difference.

**Consequence for coherence.** This also bounds the two single-flip contrasts in Pair. Assume exact label retention and a common quantum channel with pure ancillary inputs after purification. For each sign pair let $e_{ab}$ be the unit vector of all other final systems. For a flip at A holding $b$ fixed, put $t_b=\sqrt{1-|\langle e_{+b},e_{-b}\rangle|^2}$. This is the trace distance of the pure conditional outputs outside the labels. The energy argument applied to the combined supplies gives $B(t_++t_-)/2\ge|\Delta_E|$. The magnitude of the qubit contrast $C_A$ is at most the average of the two absolute overlaps. Concavity and the other direction give
$$
 |C_A|,\ |C_B|\le\sqrt{1-(\Delta_E/B)^2},\qquad
 |S|\le2\sqrt2\sqrt{1-(\Delta_E/B)^2}.
$$
This is for Pair's settings. It uses the actual energy contrast and works with mixed radiation. If each mean field energy differs from the prediction by at most $\epsilon$, replace $|\Delta_E|$ on the right by $\max(0,|\Delta_E^{\rm pred}|-2\epsilon)$. If the inferred contrast exceeds $B$, the energy account is impossible. Do not multiply this visibility bound by the radiation overlap. The two records can be correlated.

## 5. A finite number of sharp levels faces a stronger obstruction

Take the vacuum as the only incoming field state. Suppose the closed operation $V$ intertwines the initial and final **free** energy operators, $H_fV=VH_i$, where $H_f=H_{\rm app,out}+H_{\rm rad}$ is a tensor sum. These are assumptions about endpoints including every switch and timing device. Take the initial occupied energy space to be pure point, meaning spanned by energy eigenvectors. This includes a finite machine prepared in any superposition of its levels.

**Then the outgoing continuum field must be in vacuum.** Every initial eigenvector goes to a final eigenvector of the same energy. In any positive particle sector of a free massless field in infinite volume, energy is multiplication by $\hbar\sum_j|k_j|$. Each level has measure zero in the momentum integrals. Tensoring with an apparatus cannot restore a point eigenvalue there. In its spectral representation, for each fixed apparatus energy the same field level still has measure zero. This proves the assertion by integration, then linearity and closure.

This is why applying a finite energy ladder to a discrete set of oscillators and then declaring an exact continuum output can fail. The conclusion changes if the incident state already has energy width in a continuous spectrum, a timing or recoil degree of freedom was omitted, there is incoming radiation, or the endpoint energy includes an interaction. A decaying system prepared in an interacting state need not be an eigenstate of the total dynamics. A finite box also has a different spectrum.

### A quantitative version for imperfect conservation

Assume finitely many initial occupied levels $E_i$ and final apparatus levels $F_j$. Let $L\ge1$ count distinct differences $E_i-F_j$, keeping even the negative ones if present. On the invariant initial subspace of interest assume the operator norm bound

```math
 \|H_f V-V H_i\|\le\delta .
```

This is stronger than a bound on the difference of two mean energies. For the equal-sign command and either continuum instrument above, the outgoing radiation state $\rho$ must satisfy
$$
 D_{\rm tr}(\rho,|f_A+f_B\rangle\langle f_A+f_B|)
 \ \ge\ 0.093-35L\delta T/\hbar .
$$
Here the ket denotes the coherent state of that displacement. The bound is useful when the right side is positive. At exact conservation the vacuum result gives distance greater than $0.129$.

**Proof of the spectral restriction.** Take windows of half-width $b$ in energy around the $L$ differences. Set
$$
 V_b=\int_{\mathbb R}p_b(s)e^{isH_f}V e^{-isH_i} ds,\qquad
 p_b(s)=\frac{3b}{8\pi}\mathrm{sinc}^4(bs/4).
$$
The variable $s$ has inverse energy units. This is a probability density with characteristic function $b_4(2+2y/b)/b_4(2)$ at energy $y$, using Pair's spline. Its second moment is $12/b^2$ by differentiation at zero. Its transform vanishes outside $[-b,b]$. Hence $V_b$ lands entirely in the radiation energy windows by the spectral theorem. Integrate the derivative of the conjugated operator to bound $`\|V-V_b\|\le\sqrt{12}\delta/b`$. The probability that the actual output lies outside all windows is at most $12\delta^2/b^2$.

**How much of the target lies outside?** Write $g(y)=y^5\mathrm{sinc}^8(y/2)$, $\kappa=\Lambda/(480\pi)$ and $I=\int_0^\infty g=72\log(4/3)$. For the target displacement the expected particle number is

```math
 N_+=2\kappa\int_0^\infty g(y)\,
 \mathbb E[\cos(yV_{\rm self})+\cos(y(rz+U))]\,dy ,
```

where $V_{\rm self}$ denotes the variable called $V$ in section 2. This is the square of the two-source mode amplitude, averaged over all directions. Each spatial and temporal averaging factor has modulus at most one. Using $1-\cos t\le |t|$, $\int yg(y)dy=20\pi$, $\mathbb E|V_{\rm self}|<1/24$ and $\mathbb E|rz+U|<0.16$ gives
$$
 57\kappa < N_+\le 4\kappa I < 0.03,\qquad \kappa>0.000298 .
$$
Thus the exact vacuum distance is $\sqrt{1-e^{-N_+}}>0.129$.

Use just the one-quantum sector of the coherent state. Its density equals $e^{-N_+}$ times the mean occupation density, by expansion in particle number. See also [Laga and Suyama](https://arxiv.org/pdf/2604.20228#page=9). Before the exponential the density is at most $4\kappa g(y)\le128\kappa$, using $g(y)\le\min(y^5,256/y^3)$. With $b=\hbar/(10LT)$ the windows cover total length at most $0.2$ in $y$. The target probability $p$ of one quantum outside them is at least $e^{-N_+}(N_+-25.6\kappa)>0.009$ and less than $0.03$.

Project the target vector onto this event and its complement and normalize the two pieces. The Hermitian operator exchanging them, zero elsewhere, has norm one and target expectation $2\sqrt{p(1-p)}$. Its expectation in the actual output is at most $2\sqrt{12}\delta/b$ by positivity of the two-dimensional compression. The trace distance bound follows. This tests the radiation state itself. A qubit score alone cannot certify it.

## 6. What bounded energy alone permits

A comparison construction isolates the role of a continuous spectrum. **It grants one global operation and supplies Pair's two-qubit phase as an input.** It gives no local mechanism producing that phase. For energy shifts on a discrete reference see [Åberg](https://arxiv.org/pdf/1304.1060#page=1). Here the reservoir is $L^2([0,B])$ with energy acting by multiplication. Its energy width is finite and its dimension infinite. Prepare a uniform amplitude $1/\sqrt B$ on the band and vacuum radiation.

Write $|\psi_s\rangle$ for the target coherent radiation on label pair $s$, and $P_{\le E}$ for the projector onto radiation energies up to $E$. In each total-energy fibre $0\le E\le B$ keep the labels and send the vacuum to
$$
 e^{i\theta_s}\frac{P_{\le E}|\psi_s\rangle}{\sqrt{1-p_s(E)}},
 \qquad p_s(E)=\langle\psi_s|(1-P_{\le E})|\psi_s\rangle .
$$
A field component of energy $e$ in this expression carries reservoir energy $E-e$. Equivalently, change variables from reservoir energy to total energy in the joint spectral integral. The vacuum atom ensures nonzero denominator. These normalized orthogonal label columns extend to a conserving unitary, for instance by a rotation in each span of the vacuum and normalized projected vector followed by the label phase, and identity on unused energies.

The new conditional full output has overlap with the ideal product of unchanged reservoir and target output of

```math
 B^{-1}\int_0^B\sqrt{1-p_s(E)}\,dE\ \ge\ 1-\bar e_s/B,
 \qquad \bar e_s=\langle\psi_s|H_{\rm rad}|\psi_s\rangle .
```

The bound uses $\int_0^B p_s(E)dE\le\bar e_s$. It also works for arbitrary superpositions with a reference by using the largest branch energy. This gives a full output trace distance at most $\sqrt{2\max_s\bar e_s/B}$. A coherent target has arbitrarily high energy tails, so a strict energy cap cannot reproduce it exactly. The actual mean emitted energy can only decrease under the truncation. Its deficit is bounded by $\mathbb E_s[e\min(1,e/B)]$ in the target energy law, since the deficit at fixed $E$ is at most the discarded first moment above $E$. This tends to zero for finite mean. Trace distance alone would not control that mean.

The qubit prediction has a stronger bound. For a pair of labels $s,t$ differing at one lab, the change of their environment overlap at fixed $E$ is at most
$$
 \sqrt{p_sp_t}+1-\sqrt{(1-p_s)(1-p_t)}\ \le\ p_s+p_t .
$$
The first term bounds the discarded inner product and the second bounds renormalization. For the inequality set $A=\sqrt{(1-p_s)(1-p_t)}$, $C=\sqrt{p_sp_t}$. Then $A+C\le1$ by Cauchy–Schwarz and $A^2-C^2=1-p_s-p_t\ge0$. Thus $A-C\ge 1-p_s-p_t$. Here each $p$ is at most the nonvacuum probability, bounded by the occupation $4\kappa I < 0.03$. Averaging over $E$ bounds the change by $(\bar e_s+\bar e_t)/B$. A single flip changes parity, so the two cross energies cancel in this sum. It is at most $`4E_*`$. The assumed phase is unchanged. For $`B=5000E_*`$ the loss per contrast is at most $0.0008$. Even with this allowance the two examples in Pair have $S>2.78$ under this global map.

The distinction matters. A discrete, exactly isolated source cannot supply the outgoing continuum state under the free endpoint assumptions. A continuous bounded supply can approximate it globally. **The open construction is a causal pair of local supplies** with an explicit clock, interaction and recoil, producing both the phase and the required parity-dependent work. Matching just the qubit score leaves that question open.

[Reserve.py](Reserve.py) checks the retarded and angular polynomials, the timing and spectral constants and the score margins using rational arithmetic. A finite two-mode illustration checks the energy sectors and single-flip overlaps numerically. The continuum spectral and unitary arguments are written proofs.

[Two local clocks](Drive.md) generates the pulses autonomously and accounts for both supplies in a finite-time effective model. The internal pointers still need a material realization.
