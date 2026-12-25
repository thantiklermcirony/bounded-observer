# Two crossings and a correlation between them

**Daniel John Murray · Bounded Observer · R185 · An explicit finite test**

[Guide](README.md) · [Constraint](Main.md) · [Preparation and readout](Readout.md) · [Exact arithmetic](certificate.py) · [Transcript](certificate.txt)

Compare two alternatives of one system. Suppose a pulse can mix them without borrowing energy at launch and again at readout. Can their energies differ along the way? Yes, but two distinct power laws for the energy cannot do this. Three suffice.

We give the matter action, prepare two such systems, and compare the results of applying the same gravitational constraint to the full energy distribution or to a common classical expansion trajectory. The parameters are chosen to make the separation large. They are not fitted to observations of our universe.

## 1. A minimum count for two crossings

Let the energy difference be $d_M(a)=\sum_{i=1}^r c_i a^{-\beta_i}$ with distinct real exponents. If this is not identically zero it has at most $r-1$ distinct positive zeros. In $s=\log a$ divide through by one exponential. The derivative removes one term, and Rolle's theorem proves the assertion by induction. Thus equality at two different scales and a nonzero gap in between require at least three terms. Higher-order crossings obey the same multiplicity bound.

The requirement is energy equality **within each system**, so the initial superposition and final local basis changes are permitted by its instantaneous energy conservation. Under these premises there is no two-power alternative to the following construction. Other profiles and reference systems giving up energy are outside this count.

## 2. Where the three terms come from

Use homogeneous compact scalar angles $\vartheta$ of period $2\pi$. Let $v=\dot\vartheta/N$ in a time parameter with lapse $N$, and choose the kinetic Lagrangian
$$
 L=N V a^3 c |v|^{2s},\qquad c>0,\qquad s=(1+3/q)/2,\qquad q=1,2,3 .
$$
The integer $q$ in this section labels a species. This is a homogeneous reduction of a timelike, shift-symmetric scalar with a power of its kinetic invariant. On a positive momentum branch,
$$
 p=2s V a^3 c v^{2s-1},\qquad
 M_q=(2s-1)(2s)^{-r}(Vc)^{1-r}p^r a^{-q},\qquad
 r=\frac{2s}{2s-1}=1+\frac q3 .
$$
The expression is the Legendre transform divided by $N$. The three chosen powers of the kinetic term therefore produce the three different redshifts. For fixed momentum, pressure from volume differentiation is $(q/3)$ times energy density. The kinetic curvature is positive on the occupied branch. See [purely kinetic scalar descriptions of barotropic fluids](https://arxiv.org/abs/2009.08680) for context. The species and their coefficients are choices. We make no claim about continuation to arbitrary spacelike gradients or a preferred microscopic theory.

Quantize the homogeneous angles on a circle, so $p=\hbar n$ with integer $n$. Use two modes per species with a common coefficient. Consider only the two momentum pairs
$$
 \ell=(9^3,10^3),\qquad h=(1^3,12^3).
$$
Their equal sum is 1729. The point of these numbers is to conserve the total shift charge while giving different **integer** values of the two-mode energy numerator $n_1^r+n_2^r$. They also avoid zero momenta. The well-known equal sums are a convenience, with no physical significance assigned to 1729.

| $q$ | Power $s$ | Low numerator | High numerator | Difference | Desired gap coefficient $b_q$ |
|---|---:|---:|---:|---:|---:|
| 1 | 2 | 16561 | 20737 | 4176 | 1 |
| 2 | 5/4 | 159049 | 248833 | 89784 | 3 |
| 3 | 1 | 1531441 | 2985985 | 1454544 | 2 |

Choose $c$ for each species so the numerator is multiplied by $g b_q$ divided by the corresponding difference, with the same energy unit $g>0$. This is possible since the power $1-r$ of $c$ is negative. Keep all the common energy in the constraint. Each register uses six modes, one pair per species, with logical states
$$
 |0\rangle=|\ell,h,\ell\rangle,\qquad
 |1\rangle=|h,\ell,h\rangle .
$$
Any mixing within the code preserves the three pair sums. It does exchange momentum between members of a pair. The free Hamiltonian alone supplies no such mixing. We allow the specified preparation and readout couplings to break the individual shift symmetries while preserving each diagonal one.

## 3. The two prescriptions on exactly the same energy levels

Take two identical registers. On an input with $l=0,1,2$ logical ones the additive energy is $M_l(a)=g q_l(a)/a$ with

```math
 \begin{aligned}
 q_0(a)&=2\left(\frac{16561}{4176}+\frac{159049}{29928a}
                      +\frac{1531441}{727272a^2}\right)+\frac6a,\\
 d(a)&=1-3/a+2/a^2=(a-1)(a-2)/a^2,\qquad
 q_l(a)=q_0(a)+l d(a).
 \end{aligned}                                                        \tag{1}
```

All four states have the same total matter energy and the same expanding momentum at $a=1$ and $a=2$. Each individual register has a degenerate local Hamiltonian at both ends. On the open interval $d<0$.

Use [Main (2)](Main.md) and launch $|+\rangle|+\rangle$ with $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Define

```math
 \lambda=\frac{2\sqrt g}{\hbar\sqrt\alpha},\qquad
 \Phi_l=\lambda\int_1^2\sqrt{q_l(a)}\,da,\qquad
 L=\Phi_1-\Phi_0,\qquad \Delta=2\Phi_1-\Phi_0-\Phi_2 .
```

After removing the common phase the output amplitudes in binary order are
$$
 \frac12(1,\ e^{-iL},\ e^{-iL},\ e^{-2iL+i\Delta}).                  \tag{2}
$$
The determinant of the two-by-two amplitude table has magnitude $|\sin(\Delta/2)|/2$. It is nonzero exactly when the state is entangled. Strict concavity makes $\Delta$ positive before reduction modulo $2\pi$. In contrast, the mean-source evolution uses the same scalar factor multiplying both local Hamiltonians. Its mixed phase is zero on every realization and it leaves the launch product separable.

Choose $\lambda=165325$. The [rational certificate](certificate.txt) gives

```math
 0.2817<L+448\pi<0.2818,\qquad
 |\Delta-\pi|<0.00001 .
```

These numbers are dimensionless. A different choice of physical cell volume, normalization of the matter terms or gravitational constant changes them. The integer is chosen for a visible signal. It is not a derived constant of nature.

## 4. A test using only recorded bits

Use Pauli observables $X,Y,Z$ in the logical basis. Use one fair joint choice, independent of the prepared pair and of previous trials, to measure $X\otimes Z$ or $Z\otimes X$. Each trial uses a fresh pair. Record a win if the two signs agree. A separable pair has
$$
 \langle X\otimes Z+Z\otimes X\rangle\le1,\qquad
 p_{\rm win}\le3/4 .                                                   \tag{3}
$$
On a product the sum is a dot product of two Bloch-vector projections of lengths at most one. Average over classical mixtures. The bound assumes the same prepared pair for either setting, an independent choice of the joint setting, known complementary observables and no interaction allowing one readout to learn or alter the other. This is a trusted entanglement witness. It is not a Bell test.

On (2) the two correlations coincide,
$$
 c_X=\frac{\cos L-\cos(L-\Delta)}2,\qquad
 p_{\rm win}=(1+c_X)/2>0.98 .
$$
If the local phase origins are uncertain but stable, also measure $Y\otimes Z$ and $Z\otimes Y$. The two transverse lengths
$$
 \sqrt{\langle XZ\rangle^2+\langle YZ\rangle^2}
 +\sqrt{\langle ZX\rangle^2+\langle ZY\rangle^2}
$$
sum to at most one on separable inputs, by the same two-vector argument with transverse lengths and absolute longitudinal components, then convexity. They sum to $2|\sin(\Delta/2)|$ on the predicted state. This tolerates independent unknown constant local phase rotations. The length estimate from finite samples needs its own confidence analysis. It is separate from the fixed two-setting decision rule.

## 5. One predeclared decision rule

On 40 independently prepared pairs, choose one of the two settings uniformly and privately after preparation. Reject the separable model for **36 or more wins**. Count omissions as losses. If all systematic effects together can raise the separable win probability by at most 0.01, the false-rejection probability is at most the binomial upper tail at 0.76, less than 0.0225. If actual success is at least 0.97, the power exceeds 0.993. Both bounds use exact fractions. Both statements use independent trials with the stated per-trial bounds. They also hold when the respective bounds apply conditionally on every past history, by coupling to independent uniform draws. The two sites receive correlated settings.

The systematic allowance has to be established separately. Preparation-dependent clock selection, crossed control wires, a common quantum interaction during readout or tuning the settings after inspecting the trials can defeat the inference. [Readout](Readout.md) gives an internal model of the controls and explains why their calibration matters. [Order](Order.md) tests a second quantization of the free interval. The counts above are design targets. No laboratory data have been collected.

## 6. Checking the phases without floating-point quadrature

For $p\in[0,2]$, put $h=\sqrt{q_0+p d}$. The rational coefficients in (1) have the form $A+B/a+C/a^2$ with $`0<B<17`$, $`0<C<9`$, $`4<h<6`$ on this interval of evolution. For $1\le m\le4$, bound the absolute derivative of the radicand by $m![17+9(m+1)]$. Differentiating $h^2$ gives bounds $H_m$ for the derivatives of $h$ recursively, dividing by $2h\ge8$. Differentiating $h(1/h)=1$ similarly bounds the reciprocal derivatives. The [certificate](certificate.py) uses these to control the integrands here and in [Forget §4](Forget.md).

Composite Simpson quadrature uses 2048 equal subintervals. On each pair expand about the midpoint through the cubic term, integrated exactly. If the fourth derivative is bounded by $M$, the integrated remainder plus its two endpoint contributions is at most $M(1/60+1/36)/2048^5$. Summing gives a conservative $M/(45\cdot2048^4)$ bound on the unit interval. The program encloses every square root with integer arithmetic and encloses $\pi$ by the alternating arctangent series in Machin's formula. It proves bounds on the displayed intervals, without attaching significance to the last digit of a floating-point evaluation.
