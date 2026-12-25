# A restored quantum device can move at zero total momentum

**R173 · Autonomous countermodels and a restriction from time reversal** · [Guide](README.md) · [Replay](quantum.py) · [Numbers](quantum.txt)

Give two bodies opposite momenta in every component of their joint quantum state. Put a clock and a two-state orientation inside the first body. Start both bodies at rest in the sense of zero **mean** current. Can the first body shift relative to the second and restore its clock, orientation, energy and momentum distribution?

**Yes.** In the first example, after one cycle, a measurement of relative position sees the initial probability profile shifted through one third of a circle. One can make the initial and shifted profiles distinguishable with probability arbitrarily close to one. The clock and all internal correlations with position return exactly. A second example has a finite spectrum and short-range hopping.

There is a price. The initial orientation remembers which way round time to run. A time-reversal invariant Hamiltonian permits this. A time-reversal invariant **preparation** rules out a directed exact translation. That distinction survives imperfect measurements.

## 1. What time reversal actually excludes

Let $U(t)$ be the autonomous evolution, $S_a$ the translation of one body through $a$ relative to a free reference and $\Theta$ time reversal. Assume $S_a$ commutes with $U(t)$ and with $\Theta$, while $\Theta U(t)\Theta^{-1}=U(-t)$. Let $D$ denote trace distance, with pure states identified with their projectors. Define

$$
 \epsilon=D(U(T)\psi,S_a\psi),\qquad
 \delta=D(\psi,\Theta\psi).
$$

Then

$$
 \boxed{D(S_a\psi,S_{-a}\psi)\le 2(\epsilon+\delta).}
$$

Indeed, applying $U(-T)S_{-a}$ to the first comparison puts the backward evolution within $\epsilon$ of the opposite shift. Taking its time reverse puts $U(-T)\Theta\psi$ within $\epsilon$ of $S_a\Theta\psi$ by reversing the original forward comparison. The triangle inequality and isometry of all transformations give the bound. In particular an exact shift starting from $\Theta\psi=\psi$ is indistinguishable from its inverse. A half turn on a ring can have this property.

One also has a bound for circulation. Let $J$ be a bounded current, translation invariant and odd under time reversal. Then

```math
 \left|\frac1T\int_0^T\langle J\rangle_t\,dt\right|
 \le \|J\|(\delta+\epsilon).
```

The backward interval mean differs from the forward one by at most $`2\epsilon\|J\|`$, by the backward comparison at $-T$ followed by forward evolution. Its sum with the forward mean has magnitude at most $`2\delta\|J\|`$ by time reversal. Add the two inequalities and divide by two. The same argument works on an invariant finite momentum support when the compressed current is bounded and the support admits the symmetries.

This result concerns a prescribed translated state, including correlations. Merely observing the same clock reading twice does not verify $\epsilon=0$. A real Hamiltonian and an expectation value of zero momentum do not imply $\delta=0$.

### An exactly reusable direction must be perfectly distinguishable

There is a stronger constraint for a packet $\phi$ invariant under time reversal, with an independently prepared pure internal state $\chi$. Write $\psi=\phi\otimes\chi$ and $\Theta\psi=\phi\otimes\bar\chi$ after fixing the spatial phase. Let $c=|\langle\chi,\bar\chi\rangle|$. The translation acts on the spatial factor. If the shift and its inverse give different packet rays, an exact restored translation forces **$c=0$**. The two choices of direction must be distinguishable with certainty, even when the spatial displacement is very small.

To prove this, $U(T)$ sends the two launches to $S_a\phi\otimes\chi$ and $S_{-a}\phi\otimes\bar\chi$ up to phase, by reversing the motion. Their overlap magnitude before evolution is $c$ and afterwards it is $c|\langle S_a\phi,S_{-a}\phi\rangle|$. Unitarity requires equality. This uses preservation of the entire internal state, including all correlations.

A quantitative version holds on the finite spectral supports used here. Align the phase so the forward vector norm error is $\eta=\sqrt{2-2\sqrt{1-\epsilon^2}}$. Reversing the comparison and applying $U(T)S_{-a}$ gives the inverse-shift comparison for $\Theta\psi$ with the **same** phase and norm error. For translation eigenvalue $\lambda$ of $S_a$, denote the squared packet weight by $p_\lambda$ and the two vector errors projected onto that sector by their norms $e_\lambda,f_\lambda$. Since evolution commutes with translation, it preserves the overlap in each sector. Comparing the two output inner products there gives

```math
 |1-\lambda^2|\,c p_\lambda\le\sqrt{p_\lambda}(e_\lambda+f_\lambda).
```

Divide by $\sqrt{p_\lambda}$ on occupied sectors and take the Euclidean norm over sectors. The resulting test is

```math
 c\,\|S_a\phi-S_{-a}\phi\|\le 2\eta.
```

For the orthogonal translated packets below, this bounds $c$ by $\sqrt2\eta$. Neither an energy reading nor the body's initial mean velocity can certify this internal direction. The proof also explains why exact operation on two distinct settings need not work on their coherent superposition. That superposition can leave a correlation between the internal settings and the two locations.

## 2. An exact local differential model

Use $\hbar=1$ and dimensionless units. Put the carriage and a separate free reference on a circle of circumference $2\pi R$. Their ordinary canonical momenta are $p=-i\partial_x$ and $q=-i\partial_y$. The two internal qubits have Pauli matrices $X,Y,Z$ for the clock and $S=\sigma_y$ for orientation. Products between qubits denote tensor products. Let $`0<r<1`$ and $b=\sqrt{1-r^2}$. Use

$$
 H=H_A(p)+H_B(q),\qquad H_B=2q^2,
$$

```math
 H_A(p)=(2+3p^2)I+(1-p^2)X+2p\,[rS(I+Z)+bY].
```

All couplings are constant in time. These are local differential operators of order at most two. The matrix Fourier multiplier defines a self-adjoint operator on the periodic second-derivative domain of the joint system. Its principal quadratic coefficients are positive. The Hamiltonian is invariant under ordinary complex conjugation in position and the displayed Pauli basis since $p,q,Y,S$ are all odd. It commutes with both momenta separately.

Prepare the clock in $Z=-1$ and orientation in $S=s=\pm1$. Conjugation exchanges the two orientations. The compressed launch Hamiltonian of the carriage is simply $2+3p^2$. In particular the term proportional to $rS(I+Z)$ annihilates the launch. The clock does move because of the $X,Y$ terms. For $p=0$ it flips with certainty at $t=\pi/2$. An even momentum distribution has zero mean velocity initially for each body.

In the orientation sector the traceless clock matrix has components

```math
 h_s(p)=(1-p^2,\,2bp,\,2srp),\qquad |h_s(p)|=1+p^2 .
```

The two carriage energies are $1+2p^2+2srp$ and $3+4p^2+2srp$. Both are bounded below by $1-r^2/2$. The model has an unbounded high-energy spectrum, and each experiment below needs only finitely many active modes.

### Revival and relative motion

Take any positive integer $R$, put $T=\pi R^2$ and write $p=j/R$. The quadratic phase of each band is an integer multiple of $2\pi$ at $T$. The same holds for the reference. Both odd constant terms give the same sign. Thus on the entire orientation sector

```math
 e^{-iTH}=(-1)^R\,e^{-i(2srT)p}\,I_{\rm clock}.
```

This is a translation of the carriage alone. With $r=1/3$ and $R$ congruent to one modulo three, its displacement modulo the circumference is $`s\,2\pi R/3`$. With $r=0$ the entire operation gives only a common phase. The reversal test is not evaded. Opposite orientations are orthogonal and give opposite shifts.

Take a coherent superposition of pairs $|p\rangle_A|-p\rangle_B$. It lies **exactly** in total momentum zero, with no spread of that sum. A single body's position distribution is uniform throughout. The displacement is a change of the distribution of $x-y$, invariant under simultaneous translations. Relative position can be read by comparing the two positions on a single run. Assess different times on fresh runs. A measuring environment writing a permanent record has not been included in the reset.

For a quantitative example take $M$ consecutive centered modes, with $M$ odd and divisible by three, and equal positive amplitudes. The initial packet and its two translations are orthogonal by summing cube roots of unity. The density in the relative angle $\theta=(x-y)/R$ is

$$
 \frac{1}{2\pi M}\left(\frac{\sin(M\theta/2)}{\sin(\theta/2)}\right)^2.
$$

The probability outside $|\theta|<\pi/3$ is at most $2\sqrt3/(\pi M)$ by replacing the squared numerator by one and integrating. The corresponding three disjoint arcs therefore separate the alternatives with vanishing error. For $M=129$ the exact arc probability is about $0.99573$. Taking $R=M^2+1$ also sends the individual momentum spread to zero with fixed Hamiltonian coefficients. The wait grows as $\pi R^2$, and the motion can include many circuits. For a single traversal of one third of a circle choose $r=1/(3R)$ instead. This second sequence retunes the coupling.

### A translated profile and an integrated current measure different things

For the velocity use $\partial_pH_A$. In one orientation block the expectation averaged over the revival interval discards the off-diagonal terms between the two bands, whose relative phase completes an integer number of cycles. The population imbalance in the clock launch is $-2srp/(1+p^2)$. Multiplying the two band derivatives by those populations gives

$$
 \overline v_A(p)=6p+2sr\frac{1-p^2}{1+p^2}.
$$

The reference mean velocity is zero for an even packet. For $R=1$ and three modes the integrated carriage current is $2srT/3$. The profile shifts by $2srT$ modulo the circumference. On a ring the integral includes circulation across a cut, and a broad profile need not travel rigidly in between. In the low-momentum family the mean velocity tends to $2sr$ in relative terms. The mean current at the two endpoints is zero. A zero instantaneous velocity in every microscopic component is a stronger demand.

## 3. Finite spectrum and a moving clock on a lattice

Now use a ring of $N$ cells. A right shift acts as $e^{-ik}$ on the Bloch vector with amplitudes $e^{ikx}/\sqrt N$. Momentum here is crystal momentum modulo $2\pi$. Prepare only opposite pairs $(k,-k)$. The joint translation eigenvalue is exactly one. Let the reference dispersion be $2(1-\cos k)$ and take the carriage matrix

```math
 h(k)=(4-2\cos k)I+\cos k\,X+
 \sin k\,[rS(I+Z)+bY].
```

An optional local change during the design of the device is useful. Write $P_\pm=(I\pm Z)/2$ and let $Z_o$ be the orientation Pauli $z$ matrix. Use the physical carriage Hamiltonian

$$
 H_A(k)=V(k)h(k)V(k)^\dagger,\qquad
 V(k)=P_-+P_+e^{-ik Z_o}.
$$

In position space $V$ moves excited clock components by one cell in opposite directions depending on their orientation basis label. It fixes the entire home clock subspace. This is a definition of one time-independent Hamiltonian. There are no extra pulses. The physical position is the ordinary cell label. All matrix entries in the position basis are real and no term connects cells more than three steps apart. Without this design change the hopping range is one. Both choices have the same launch, return and spatial displacement.

In the transformed basis and orientation $s$ the clock vector is $(\cos k,b\sin k,sr\sin k)$ of unit length. The carriage spectrum is within $[1-r,7+r]$ and the reference adds at most four. At $T=\pi$ the clock propagator from the traceless part is $-I$. From the home launch the entire joint evolution on opposite momenta thus gives the scalar

$$
 -\exp[-i\pi(2+4(1-\cos k)+sr\sin k)].
$$

**Exact finite example.** Choose $N=6$, $r=4/(3\sqrt3)$, and equal amplitudes at $k=0,\pm\pi/3$. The even part of the phase is an integer multiple of $2\pi$. The odd part is $2sk$. The initial relative packet shifts by $2s$ cells and both internal qubits return. The initial relative probabilities are $(9,4,0,1,0,4)/18$. Right and left shifts have total variation $2/3$ under position readout. The three pure relative packets are mutually orthogonal. The [replay](quantum.py) diagonalizes the full 144-dimensional matrix in position space and tests both shifts and the zero-coupling control.

For the net cell current differentiate the hopping matrix with respect to a uniform phase per step, equivalently take $\partial_k H_A(k)$. This counts signed hop lengths in the lifted lattice defined by the hopping terms. On a small ring the choice of route for a hop halfway round must be specified. The phase convention here follows the displayed trigonometric polynomial. The observed endpoint probabilities do not require that convention.

At fixed $k$, rotating the initial clock vector $(0,0,-1)$ about $(\cos k,b\sin k,sr\sin k)$ by $2t$ gives

```math
 \langle J_A\rangle_{k,t}
 =2\sin k+sr\cos k\,(1-\cos 2t)+b\sin 2t .
```

Differentiating the $V$ factors adds the time derivative of $\langle P_+ Z_o\rangle$ in the undressed motion. This expectation vanishes since the orientation remains an eigenstate of $S$ in those coordinates. The mean current for an even packet vanishes at launch and return. For the three modes the integral is $2\pi sr/3$, about $\pm1.61227$ cells. The script checks the instantaneous current independently by differentiating the full position-space Hamiltonian by Fourier interpolation.

**Where the orientation is stored.** The design with $V$ retains a conserved quantity $VSV^\dagger$ involving neighboring cells. There is no nonconstant matrix on the two internal qubits alone commuting with every momentum block of this local rule on the infinite lattice. To see this, at $k=0$ a commuting matrix must have clock blocks $`\bigl(\begin{smallmatrix}D&E\\E&D\end{smallmatrix}\bigr)`$. In the derivative of $H_A$ at zero, the upper right block is $-i(bI+Z_o)$ and the lower diagonal block is zero. The bottom-right block of the commutator forces $E$ to anticommute with $bI+Z_o$. No two eigenvalues sum to zero for $`0<b<1`$. Thus $E=0$. The other blocks give commutation of $D$ with $Z_o$ and $S$, so $D$ is scalar. This moves the conserved orientation into spatial coherence. It does not eliminate it.

### A growing separation without winding around the ring

A rigid shift at every momentum would be too much to ask of a fixed lattice device, as §4 shows. Here is a controlled approximation. Keep $r=2/\pi$ fixed, choose an integer $L\ge 2$, run $n=L^4$ periods and set

$$
 m=2n,\qquad M=10L+1,\qquad N=2L^3 M,\qquad \kappa=\pi/(2L^3).
$$

Load uniform amplitudes at $k=2\pi j/N$, $-5L\le j\le5L$. Thus $|k|<\kappa$. All clock and orientation degrees return exactly after each period on this preparation. After $n$ periods the norm error from a shift by $sm$ cells, allowing the global phase, is at most

$$
 e=2\pi n\kappa^2+m\kappa^3/6 .
$$

Use $1-\cos k\le k^2/2$ and $|\sin k-k|\le |k|^3/6$ in the phase formula. The first term includes the free reference's spreading. The result tends to zero. The two target positions and the start are separated by many initial packet widths and are well within a circumference. Their ideal packets are orthogonal by summing $M$ roots with winding $L$ or $2L$.

For an ideal packet the probability at circular distance $x>0$ from its center is at most $N/(4Mx^2)$ by the finite geometric sum and $\sin(\pi x/N)\ge 2x/N$ up to half the circumference. Thus an actual relative position readout within $m/2$ of its predicted center succeeds with probability at least

$$
 1-\frac{N}{2M(m/2-1)}-e .
$$

This uses the two tails of the squared inverse-distance bound and the fact that the change in an event probability is at most the norm error for unit vectors. At $L=32$ the bound is about $0.9536$ and the calculated probability is about $0.9937$. The large-size calculations use just the occupied Fourier components and their autocorrelation. The full matrix simulation is only for the six-cell device.

## 4. Why exact packet translation can fail

Let a continuous-time lattice Hamiltonian on a line be translation invariant with finite hopping range $R_h$ and finite internal dimension $D$. This includes the relative-motion fiber at zero total momentum of two independent such bodies. Its Hermitian Bloch matrix $H(k)$ is a finite trigonometric polynomial. Suppose some normalized packet translates by a nonzero integer $m$ in time $T$, restoring its entire internal state and allowing a common phase $e^{-i\alpha}$.

At every occupied momentum, up to measure zero, some eigenvalue of $TH(k)$ must equal $\alpha+mk+2\pi j$. On a Brillouin interval only finitely many integers $j$ are possible because the spectrum is bounded. At least one determinant

$$
 F_j(k)=\det[TH(k)-(\alpha+mk+2\pi j)I]
$$

therefore vanishes on a set of positive measure. This real analytic function must vanish identically on the real line, which is impossible because the matrix part stays bounded and $mk$ does not. The argument allows arbitrary momentum-dependent internal preparations.

On the continuum line the same argument works for a finite matrix polynomial in momentum with positive definite leading coefficient of even degree at least two. Use a bounded interval carrying nonzero packet weight. At large real momentum all eigenvalues outrun the required straight line. Neither statement excludes a finite circle, a time-dependent drive, or approximation with controlled dispersion.

### A finite ring estimate

An explicit, loose bound distinguishes a few tuned momenta from an exact translation of a sharply localized packet. Suppose the spectral width over the ring momenta is $W$ and write $B=R_h D$. Then the number of distinct occupied momentum values allowing an exact translation by $m\ne0$ is at most

$$
 \left(1+\left\lfloor\frac{TW}{2\pi}+|m|\right\rfloor\right)
 \big[D+2(D+1)B(B+2)\big].
$$

Indeed the first factor bounds the number of possible integers $j$. Each determinant is a sum of complex exponentials of integer frequencies from $-B$ to $B$ with polynomial coefficients of degree at most $D$. Only frequency zero has a degree-$`D`$ term, with coefficient $(-m)^D$. Apply $(\partial_k^2+\ell^2)$ exactly $D+1$ times for each positive frequency $\ell\le B$. This kills both signs of that frequency and leaves a nonzero degree-$`D`$ polynomial after all frequencies are removed.

Each application costs at most $2(2\ell+1)$ distinct real zeros on an interval of length $2\pi$. Divide the interval into $2\ell+1$ pieces of length strictly less than $\pi/\ell$. On each piece take a strictly positive solution $u$ of $u''+\ell^2u=0$. Then $f''+\ell^2 f=(u^2(f/u)')'/u$. Rolle's theorem twice leaves at least the original number of zeros on that piece minus two, with the new zeros in its interior. Sum over the pieces and all applications. The count follows since $\sum_{\ell=1}^B(2\ell+1)=B(B+2)$.

For support on $s_0$ relative position cells each normalized Fourier component has squared norm at most $s_0/N$ by Cauchy–Schwarz. At least $N/s_0$ momenta are needed. Fixed resources and a fixed nonzero shift therefore cannot give exact internal restoration and rigid translation of uniformly localized packets as the ring grows. The finite estimate is intentionally conservative. For $D=4$, $R_h=3$, $m=2$, $T=\pi$ and $W\le12$ the upper bound is 15,156 momentum values.

## 5. What the examples establish

The countermodels conserve energy and momentum, have reciprocal time evolution, and restore internal states on the chosen launches. The translationally invariant relative observation is operationally different after the cycle. This rules out inferring a general zero-displacement principle from those conditions alone.

The Hamiltonians contain an engineered coupling between an orientation and momentum. They allow preferred-frame dynamics. The orientation is a reusable time-odd preparation. There is no free energy gain, no creation of net momentum, no demonstration of a microscopic two-speed converter, and no proof that such motion occurs in nature. The compact continuum uses exact spectral revivals. The lattice uses crystal momentum and a specified local hopping law. A measurement that keeps a record requires additional degrees of freedom. The examples describe autonomous propagation up to that reading.

For a physical route test, identify the orientation, any hidden currents, and the conversion mechanisms in the proposed matter model. Restricting every experiment to a time-symmetric launch can remove the directed motion for kinematic reasons alone. Such a restriction would also remove many of the oriented comparisons needed to infer a propagation law. Zero-drift claims for **directed**, internally restored cycles need an independent physical justification.

Run **python -B quantum.py** with NumPy. The [transcript](quantum.txt) reports direct diagonalization of active differential blocks and the full small lattice model, analytic momentum sums for the large packets and an evaluation of the finite root bound. The general arguments above are written proofs. This study contains no experimental observations or Lean formalization.
