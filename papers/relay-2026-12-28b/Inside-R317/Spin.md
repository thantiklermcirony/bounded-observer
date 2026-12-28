# A two-level face can pay the static cost and cancel the vacuum slope

**Daniel John Murray · Bounded Observer · R317 · Conditional construction for review**

[Guide](README.md) · [Coupled model](Coupled.md) · [Calculation](spin.py) · [Output](spin.txt)

**A linear coupling to a finite spin has the same second-order difficulty as a linear oscillator.** A positive local Hamiltonian with a correlated quadratic term can avoid it. In the layered clock test the long-wave speed then has the prescribed quadratic coefficient and the vacuum energy has zero two-derivative coefficient. The construction costs a tuning. Its effect at nonzero photon frequency survives, and three exact frequency measurements can distinguish a single active gap from several in the stated class.

## 1. One spin per face

Use a periodic cubic lattice of unit spacing with link potential and canonical momentum on the row space of the oriented face curl. This removes gradients and harmonic modes. The magnetic field $B$ on a face is the curl of the potential. Use $\hbar=1$ and half the squared electric momentum on each link multiplied by the arithmetic mean of its two endpoint lapses. All spatial rulers remain fixed.

Take $L>2$, $k=2\pi/L$, $f_j=\sqrt2\cos(kj)$, $N_j=1+P f_j>0$ in layer $j$ along axis 1. For a face spanning adjacent layers write

$$
 n=(N_j+N_{j+1})/2,\quad d=(N_{j+1}-N_j)/2=P c_j,\quad
 h=n-d^2/n,\quad y=dB/n .
$$

The period average of $c_j^2$ is $g=\sin^2(k/2)$. On a face within a layer take $n=N_j,d=0$. For fixed $\Omega>0$, $a>0$ and $\eta=\sqrt{a/(2\Omega)}$ use the following complete magnetic and spin energy per face,

```math
 H_f=\frac{h B^2}{2}I+n\Omega
 \begin{pmatrix}
 \eta^2 y^2 & \eta y\\
 \eta y & 1
 \end{pmatrix}.
```

The last matrix is an outer product. At fixed classical flux $B$ the ground spin is proportional to $(1,-\eta y)$, with gap $n\Omega(1+\eta^2 y^2)$. The minimum energy is exactly $hB^2/2$, where $h$ is the harmonic mean of the two rates. This is a positive operator inequality as well, by diagonalizing $B$. Reversing the layer order is equivalent to changing the sign of the second spin basis vector.

The flat spin energy is $\Omega \Pi_1$ with $\Pi_i=|i\rangle\langle i|$. A common shift of each spin energy by a constant times $n$ changes no quadratic lapse coefficient. The ground-energy convention is fixed for every source. No independent scalar term with a lapse gradient is added.

### Where the extra freedom enters

With Pauli matrix $X$ the same energy is

```math
 H_f=n(B^2 I/2+\Omega\Pi_1)
       +d\sqrt{a\Omega/2}\,B X
       +\frac{d^2B^2}{2n}(a\Pi_0-I).
```

The first two terms alone are affine in the vertex rates. For $a=1$ they suffice for all the second-order spectral coefficients below, since the remaining term acts only on the excited spin. Their minimum at fixed $B$ is

$$
 nB^2/2+n\Omega/2-\sqrt{(n\Omega/2)^2+\Omega d^2 B^2/2}
 \ \ge\ h B^2/2.
$$

It has the same small-flux stiffness. For $a\ne1$ the last term contributes directly in the flat ground state. This takes the construction beyond a strictly affine Hamiltonian. It is a real coupling, observable in excited states too. A field-dependent basis change of the *entire* Hamiltonian would leave the spectrum unchanged and would also transform the electric term. Here the electric term stays fixed.

For related two-level couplings written using field-dependent spin rotations see [Savasta et al., Eqs. 21–25](https://arxiv.org/pdf/2101.00083#page=5). Their vector-potential coupling differs from this curl coupling. The present polynomial matrix also lets the gap vary with flux.

## 2. The vacuum comparison

Use polynomial coefficients of $P^2$ throughout. In the $L^3$ box put

```math
 u(p)_i=2\sin(p_i/2),\quad \omega_p=|u(p)|,\quad
 e_L=\langle\omega_p\rangle,\qquad
 F_L(\Omega)=\frac{\langle\omega_p\Omega/(\omega_p+\Omega)\rangle}{e_L}.
```

Brackets average over the reciprocal grid including zero. The two transverse polarizations give zero-point energy $e_L$ per vertex. Write a face field as $B_f=\sum_b(b_{fb}a_b+\bar b_{fb}a_b^\dagger)$ with $b$ indexing photon modes. For any scalar weight $r$ on positive frequencies,

$$
 \sum_b |b_{fb}|^2 r(\omega_b)=\tfrac13\langle\omega_p r(\omega_p)\rangle .
$$

Indeed the curl of a normalized transverse mode has magnitude $\omega_p$, and its canonical coordinate contributes $1/\sqrt{2\omega_p L^3}$. The squared transverse projections on a given axis sum over polarizations to $1-u_i^2/\omega_p^2$, with cubic average $2/3$ at fixed frequency. Zero modes contribute zero.

Call the vacuum coefficient of the arithmetic Maxwell field alone $-R_L$. The linear magnetic-spin term creates a photon and one face excitation. Different excited faces are orthogonal, and the arithmetic field perturbation excites no spin. Each spanning face contributes a direct term $(a-1)c_j^2 e_L/6$ and a virtual term

$$
 -c_j^2\frac{a\Omega}{2}\sum_b\frac{|b_{fb}|^2}{\Omega+\omega_b}
 =-c_j^2 a F_L(\Omega)e_L/6 .
$$

There are two spanning orientations per vertex. Thus the full coefficient per vertex is

```math
 E_L=-R_L+\frac{2g e_L}{6}\,[a(1-F_L(\Omega))-1].
```

A uniform lapse multiplies the entire flat Hamiltonian, giving zero quadratic coefficient. This is the only uniform subtraction. For a fixed finite box the flat vacuum is isolated. The source terms are quadratic or lower in finitely many photon coordinates and momenta, times bounded spin matrices, with coefficients analytic near zero. They are bounded relative to the flat oscillator Hamiltonian plus identity by the number-basis action of the ladder operators. On a contour about an isolated flat shell the resolvent therefore expands by a convergent geometric series for sufficiently small $P$. Through second order only one virtual application of the linear perturbation on each side is needed, with denominator equal to initial minus intermediate energy.

### Size of the arithmetic remainder

Here are details for the only estimate needed, $0\le R_L=O(k^4\log L)$. The arithmetic linear field term creates pairs of momenta $p,q$ with $q=\pm k e_1-p$, using the indicated lift in the centered link and face phases. For unit transverse polarizations $v,w$, and directions $l=u(p)/\omega_p$, $m=u(q)/\omega_q$, the creation amplitude is proportional to $\sqrt{\omega_p\omega_q}$ times

$$
 v^\top \mathrm{diag}(C,1,1)w+
 (l\times v)^\top\mathrm{diag}(1,C,C)(m\times w),
 \qquad C=\cos(k/2).
$$

This follows by expanding the momentum and curl squares. Both creation coefficients carry a factor of $i$ up to a common sign convention. The half-step averages supply the cosines. At $C=1$ use a common perpendicular and its cross products with each direction as transverse frames. The two diagonal entries are $1+l\cdot m$, with zero cross entries. If $M=\max(\omega_p,\omega_q)$ then $|u(p)+u(q)|\le k$ and $|l+m|\le2k/M$. The whole factor is $O(k^2/M^2)$ since $1-C=O(k^2)$ and the band is bounded. Dividing its squared amplitude by $\omega_p+\omega_q$ gives $O(k^4/M^3)$. Omitting zero frequencies, the normalized sum of $1/\omega_p^3$ is $O(\log L)$ by counting centered integer shells with $O(r^2)$ points and $\omega_p\ge4r/L$ for maximum index $r$.

### A single fixed tuning

Replace the grid averages by Brillouin-zone integrals to define $F_\infty$. For fixed positive gap $`0<F_\infty<1`$, so choose

$$
 \boxed{a=\frac{1}{1-F_\infty(\Omega)}} .
$$

Riemann convergence now gives $E_L=o(k^2)$. The same constant is used at every size. At $a=1$ the coefficient divided by $k^2$ instead tends to $-e_\infty F_\infty/12$. With $\Omega=2$, the [128-point-per-axis estimate](spin.txt) of the required $a$ is approximately $1.81474$. This is one selected parameter, without an independent reason for nature to choose it.

## 3. A finite photon measurement

First compare against a static reference with the same electric term and magnetic stiffness $h$, with no active spins. One may leave decoupled $n\Omega\Pi_1$ terms in the reference. The difference in the Hamiltonians consists of the linear spin exchange and the direct term $a d^2 B^2\Pi_0/(2n)$.

Use a larger periodic cube of side $ML$ repeating the lapse profile, integer $M>2$. Write $\kappa=2\pi/(ML)$ and $\omega=2\sin(\kappa/2)<\Omega$. The lowest positive shell has twelve states, two polarizations for each of six signed axial momenta. No multiphoton state or spin excitation is degenerate with it. Distinct momenta there differ by less than the nonzero texture reciprocal spacing in each direction. Translation by the period forbids mixing between them. The linear field variation has zero mean and no within-shell matrix elements.

For clarity, let a general local exchange be $P c_f B_f X_f$, with independent identical face systems in unique ground states, $\langle X_f\rangle=0$, transition matrix elements $x_r$ and gaps $\Omega_r>\omega$. Here $c_f=c_j$ on spanning faces and zero otherwise. Define $a_r=2|x_r|^2/\Omega_r$. Subtract the ground shift from the one-photon energy shifts. The connected second-order operator from exchange, in shell labels $\alpha,\beta$, is

```math
 -\sum_f c_f^2\bar b_{f\alpha} b_{f\beta}\,\chi(\omega),
 \qquad \chi(\omega)=\sum_r\frac{a_r\Omega_r^2}{\Omega_r^2-\omega^2}.
```

Indeed annihilating the initial photon gives denominator $-(\Omega_r-\omega)$ and recreating it gives the displayed product of amplitudes. Creating a second photon of label $b$ first gives denominator $-(\Omega_r+\omega_b)$. The two ways of removing a photon give a disconnected term $\delta_{\alpha\beta}|b_{fb}|^2$ that cancels the vacuum shift, and an exchange term with $b=\alpha$ and denominator $-(\Omega_r+\omega)$. Adding the two connected fractions proves the formula including the coincident-mode factor. The same two denominators occur for a single mode in [Zueco et al., Eq. 17](https://arxiv.org/pdf/0907.3516#page=3).

In the proposed spin model the direct term relative to the static reference adds $+a$ in place of $-\chi$ because the connected matrix element of $B_f^2$ is $2\bar b_{f\alpha}b_{f\beta}$. For each axial wave choose magnetic polarization along a coordinate direction perpendicular to travel. A matching face has $|b_{f\alpha}|^2=\omega/[2(ML)^3]$. Orthogonal magnetic polarizations have disjoint matching faces. The relative shift of the photon excitation energy at order $P^2$ is therefore

$$
 \boxed{
 \Delta_\omega=-\frac{g\omega^3}{2}\frac{a}{\Omega^2-\omega^2}
 }
$$

for magnetic polarization along 2 or 3, and zero along 1. Here the static reference includes its own finite lattice dispersion. The face spin remains finite. Only the electromagnetic oscillators have unbounded occupation.

### Which speed is recovered?

At fixed $L$, take the quadratic coefficient first, then $M\to\infty$. The correction to the coefficient of squared speed is $2\omega\Delta_\omega/\kappa^2\to0$. For completeness the static reference gives the following slopes. Let $A=\overline N$ and $H=(\overline{1/N})^{-1}$, so $\bar n=A$ and $\overline{1/h}=1/H$.

Use diagonal layer matrices for the scalar weights, the one-layer shift $S$, and $D_\kappa=e^{i\kappa}S-I$. The squared photon frequencies are the nonzero squared singular values of the curl with electric square roots on input and magnetic square roots on output. This follows by eliminating the canonical momenta in Hamilton's equations. For propagation along 1 each polarization uses $\sqrt h D_\kappa\sqrt N$. At zero the right and left null vectors are proportional to $1/\sqrt N$ and $1/\sqrt h$. Compression of the derivative between the normalized null vectors gives modulus $`1/\sqrt{\overline{1/N}\,\overline{1/h}}=H`$. This is the singular slope since the complement is invertible and eliminating it changes the scalar block only at second order.

For propagation along 2, set $s=2\sin(\kappa/2)$. The sector with electric polarization along 3 uses the input square of the weighted curl. The other polarization has magnetic direction 3 and uses its output square. Substituting the two nonzero differences $D_0,e^{i\kappa}-1$ gives respectively

$$
 \sqrt N(D_0^\dagger h D_0+s^2 N)\sqrt N,\qquad
 \sqrt h(D_0 N D_0^\dagger+s^2 n)\sqrt h .
$$

Their zero vectors at $s=0$ are proportional to $1/\sqrt N$ and $1/\sqrt h$. The first coefficients in $s^2$ are the expectations of the displayed perturbations, both $AH$. Direction 3 follows by exchange. These squared-frequency branches come from simple zero eigenvalues within each scalar problem. At fixed period they are analytic near $(\kappa,P)=(0,0)$ by the simple-root condition, so their coefficients may be taken in either order. Since $A=1$ and $H=1-P^2+O(P^3)$, the squared-speed coefficients are $-2$ along 1 and $-1$ along the two other axes.

The spin proof establishes this iterated weak-source result. It does not exchange limits for the interacting infinite system, cover a closing spin gap, or give the full finite-contrast dynamics.

## 4. A way to detect the tuning

For a tangential magnetic polarization plot $Y=-g\omega^3/(2\Delta_\omega)$ against $z=\omega^2$. A single active gap gives

$$
 Y(z)=(\Omega^2-z)/a .
$$

Two exact points determine both parameters. A third can test the one-gap explanation. For several independent transitions with total $A_s=\sum_r a_r$, keep the static reference and match the direct coefficient relative to it to $A_s$. Below all active gaps,

$$
 Y(z)=\left(\sum_r\frac{a_r}{\Omega_r^2-z}\right)^{-1}.
$$

Writing $S_j=\sum_r a_r/(\Omega_r^2-z)^j$ gives $Y''=2(S_2^2-S_1 S_3)/S_1^3\le0$. Cauchy–Schwarz is strict for distinct active gaps. Three collinear exact points thus force a single active gap value in this class. Dark levels and degeneracies remain invisible. The raw shift shrinks as $g\omega^3$, making precise inversion at very low frequency demanding.

A single gap also minimizes the magnitude of this dispersion at fixed total strength and vacuum cancellation. With $x_r=1/\Omega_r$, cancellation requires $\sum_r a_r u(x_r)=1$ where

$$
 u(x)=\frac1{e_\infty}\left\langle\frac{\omega_p^2x}{1+\omega_p x}\right\rangle_\infty .
$$

This function increases strictly and is strictly concave. For the single-gap solution $`u(x_*)=1/A_s`$, Jensen's inequality gives $`\sum_r a_r x_r/A_s\ge x_*`$. Since $x^2/(1-zx^2)$ is increasing and strictly convex below the pole, its weighted average is at least its value at $`x_*`$. This bounds $1/Y$ from below, with equality only at the single gap value.

## 5. Reproduction and limits

The [calculation](spin.py) checks the face eigenvectors, uses real-space curl singular vectors for the spin-dependent vacuum terms at $L=3,4,5$, and constructs the shell matrix through the intermediate occupation states for $L=4$, $M=3,4,5$. It omits spectator modes only after the disconnected cancellation. A separate 54-state example diagonalizes three modes with two degenerate frequencies and one spin at small finite source. It isolates the spin correction relative to the arithmetic field. Occupations zero through two per mode suffice for the second coefficient from one linear application on either side of the resolvent.

The [replay](spin.txt) recovers $a\simeq1.81474$ and $\Omega=2$ from two shell shifts. A control combining gaps 1 and 3 with the same total strength and the same finite-grid cancellation gives a middle inverse response about $0.0008694$ above the chord. These are numerical checks of the model. The tuning addresses two pure-lapse tests. It gives no selection of the microscopic law, response to changing spatial rulers, or physical confirmation.
