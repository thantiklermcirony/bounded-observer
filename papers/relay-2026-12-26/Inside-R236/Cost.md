# The reference action needed to distinguish the two waves

**Daniel John Murray · The Bounded Observer · R236 · Necessary resource bound**

[Guide](README.md) · [Construction meeting the rate](Record.md) · [Internal clock](Latch.md)

Suppose a detector learns about the wave only through the square of its material amplitude. Allow the wave to react during the experiment and take the rest of the apparatus to include a quantum memory. A detector giving a fixed advantage at arbitrarily high wave number needs a growing resource in this class. The proof uses mean energy. It places no upper bound on quantum fluctuations of the wave.

## 1 · Access model

Take the reduced sector of [the binary experiment](Record.md), including the area momentum $b>0$. Write $\epsilon=\hbar/V$ in the chosen units. Let the sensitive term of the Hamiltonian **per volume** be

```math
 W(t)=\frac{y^2}{2tb}K(t),\qquad \|K(t)\|\le\kappa .
```

Here $K$ is self-adjoint and acts on the apparatus, commuting with the displayed wave coordinate and $b$. The common evolution with $W$ absent may include baseline gravity, a normalizable geometry state, internal controls and memory. The detector's reduced output in that comparison must be the same for both inputs. This excludes reading an answer already supplied by another channel. The two incident states themselves can be very different. For the rotor realization the bound applies on the two retained sectors. On the unrestricted rotor space the squared action is unbounded. Any additional controls must respect the stated sensitivity bound throughout. Common intermediate unitary controls can be included, with feedback registers retained as parts of the apparatus, provided the access assumption and energy bounds continue to hold.

For each possible input compare the active evolution $\psi_1$ with the same initial state evolved without $W$, denoted $\psi_0$. Take a common purification of that input if needed. Define the nonnegative material energy scale

```math
 E_j(t)=\left\langle\psi_j,\frac{tN^2y^2}{2b}\psi_j\right\rangle,\qquad
 \mathcal E=\max_{\rm inputs}\int_1^2\frac{E_0(t)+E_1(t)}{2t^2}\,dt.
```

This is a bound on the time-integrated expectation of a specific part of the reduced Hamiltonian. The inequality $U(y)\ge y^2/2$ makes this quantity no greater than the corresponding contribution of the full hyperbolic spatial potential. It is normalized by the reference volume.

## 2 · Lower bound

For either input the two evolutions have unit overlap initially. Their overlap has derivative of magnitude at most

$$
 \frac1\epsilon|\langle\psi_0,W\psi_1\rangle|
 \le \frac{\kappa}{\epsilon N^2 t^2}\sqrt{E_0E_1}.
$$

To get the last bound apply Cauchy–Schwarz after putting one factor $y/\sqrt b$ on each vector. Differential statements here require a common form domain and its weak overlap identity, which holds for the two sectors in the construction. Integration gives

$$
 |1-\langle\psi_0(T),\psi_1(T)\rangle|
 \le R,\qquad R=\kappa\mathcal E/(\epsilon N^2).
$$

Thus the two vectors differ in norm by at most $\sqrt{2R}$. No final detector event probability changes by more than this, including after tracing out the field and geometry. The insensitive detector has identical output statistics on G and M. The triangle inequality gives an upper bound on any equal-prior decision using only the detector,

```math
 P_{\rm succ}\le\min\{1,\tfrac12+\sqrt{2R}\}.
```

In particular, for $\kappa\mathcal E>0$,

$$
 \boxed{\displaystyle
 P_{\rm succ}\ge3/4 \quad\Longrightarrow\quad
 \frac{V}{\hbar}\ge\frac{N^2}{32\kappa\mathcal E}.}
$$

This inequality charges all trials. If an observer discards ambiguous outcomes, the probability of retaining a trial must also be included. Calling failure to produce a bit a fair coin toss gives a decision to which this bound applies.

### Sharper for the passive two-sector detector

Write $u_J$ for the overlap of its two branch states for input $J$. Here use $\mathcal E$ for the maximum of the branch-pair energy integrals, with the baseline sector and the sensitive sector each normalized separately. The overlap estimate gives $|1-u_J|\le R$. Both detector density matrices have diagonals $1/2$ and off-diagonal entries $u_J/2$ up to conjugation. Their trace distance is $|u_G-u_M|/2$. Consequently $P_{\rm succ}\le1/2+R/2$ and the necessary bound at 75 percent becomes $V/\hbar\ge N^2/(2\kappa\mathcal E)$ in this passive comparison.

## 3 · The example has a bounded energy scale

In [the construction](Record.md) $|b-1|\le1/N$ with $N\ge256$. Write $h$ for the positive internal part of the branch Hamiltonian before division by $b$, including the carrier. The explicit powers of $t$ in the kinetic, spatial potential and carrier terms give $\partial_t h\le h/t$ as a quadratic-form inequality. At fixed time $h$ commutes with the branch Hamiltonian. Equivalently $H_s/t$ has nonpositive partial derivative as a form, so the total expectation of $H_s(t)$ is at most $t$ times its initial value. For the smooth initial state these energy estimates follow by differentiating the expectation, or by the usual time-sliced form estimate.

The initial expectation of the kinetic part is $A^2/2+1/(2N)$, and the two potentials contribute together

$$
 \frac{N^2}{4}\big(e^{2/N^3}-1\big),
$$

by the Gaussian variance $1/(2N^3)$. The sensitive term contributes at most $\kappa/(4N^3)$. With $e_0=1/2$ or the slightly spread internal clock of [the extension](Latch.md), and $\kappa=16\pi$, even the full initial Hamiltonian per volume including $b/4$ has expectation below 2. Therefore $\mathcal E\le2\log2$. This constant is independent of $N$. The construction spends $V/\hbar=N^2$ and approaches perfect decision probability. The lower and upper powers match. No optimality of the numerical coefficient is asserted.

## 4 · Boundary of the conclusion

The cost grows with the number of action units of the reference system at fixed normalization, sensitivity and energy per reference volume. Changing the coupling with frequency can move this cost. Direct access to a momentum, a gravitational rate, a derivative, an independent measurement of the incident state, or a freely supplied initial record changes the problem. The proof does not apply to arbitrary instruments in arbitrary universes. In particular it establishes no universal lower bound on a person's memory or on what can be known about a high-frequency wave by measuring its source.
