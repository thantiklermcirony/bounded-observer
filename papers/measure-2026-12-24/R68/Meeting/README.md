# Two clocks, one source of gravity, no distant switch

**R68 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Quantum record](../Record/README.md) · [Last reunion](../Return/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Meeting.lean) · [Compiler](Lean-log.txt)

**Question.** Can a pair of physical carriers accumulate a readable joint phase, source an evolving gravitational field and write the result at the same event even if they disagree about elapsed time?

Here is one solution in a hybrid model. Classical streams carry quantum internal states. A local collision launches the code. Each member ages freely. A second collision copies the answer to a pointer. The elapsed proper times in the example differ by over 26%. Both clocks have finite energy. The construction imposes a scattering rule at coincidences and gives the required change in classical momentum. It leaves the microscopic origin of that rule open.

## 1. The approximation and the timing rule

Use $8\pi G_{\rm N}=c=\hbar=1$ and zero cosmological constant. The classical metric and the centres of the streams are dynamical. Each matched pair has a normalized internal state $\psi$, including two one-dimensional quantum clocks, angular variables and a pointer. Between contacts take the variational one-form on the pair

```math
 i\langle\psi|d\psi\rangle-\sum_{i=A,B}
  (\mu_{b,i}+\langle H_i\rangle)\,d\tau_i .
```

The bare masses $\mu_{b,i}$ are positive. The two free internal Hamiltonians act on separate factors. The internal evolution, up to a common phase, is
$$
 \psi(\tau_A,\tau_B)=e^{-i H_A\tau_A} e^{-i H_B\tau_B}\psi(0,0).
$$
The spectral measures commute. Any order of the two proper-time advances gives the same state at the endpoints, including entangled initial conditions. Both expectations are separately constant. With fixed endpoint data the variation of each trajectory therefore has the ordinary free-particle term with constant rest mass $\mu_i=\mu_{b,i}+\langle H_i\rangle$. Metric variation gives the corresponding massive stress. The argument on the finite-energy form domain follows by energy cutoffs for the free evolution. This is an expectation-value source by assumption. Mass fluctuations do not couple to a quantum metric here. For comparison, [Smith and Ahmadi](https://arxiv.org/abs/1904.12390) treat quantum clocks with quantum centre-of-mass motion.

Use a homogeneous measure of pairs with weight $N/L^3$ per coordinate volume. Each launch position labels partners. $N$ normalizes a continuous density, so the geometry is exact for cold kinetic matter. The pointer probability refers to a representative pair. We have neither a finite lattice of point masses nor a construction of independent quantum systems at every real coordinate with a literal finite total count.

The counter-propagating streams begin together on an initial slice. In each stream a passive periodic material label follows the flow. For example along the circle it is $2\pi(x-X_i(t))/L$ modulo $2\pi$, where $X_i$ is that stream's integrated displacement since launch. The local values match when the partners meet. At the first subsequent match the launch mode changes to a retained record. All other crossings are transparent. This idealized contact uses exact matching, a prepared common initial slice and distinguishable streams. Resolving a label with finite tolerance, avoiding false matches and paying for the collision apparatus remain physical requirements. There is no distant control signal commanding the second event.

## 2. A self-consistent expanding launch

Give all three spatial coordinates period $L$ and take
$$
 ds^2=-dt^2+a^2 dx^2+b^2(dy^2+dz^2),\quad a(0)=b(0)=1 .
$$
Assign rest masses $\mu_A=\mu=P/L$, $\mu_B=2\mu$, with spatial covariant momenta $p_A=\mu$, $p_B=-\mu$. The internal preparation below realizes those masses. Translation symmetry and the timelike norm give
$$
 E_i=\sqrt{\mu_i^2+p_i^2/a^2},\qquad
 \dot X_i=p_i/(a^2 E_i),\qquad \dot\tau_i=\mu_i/E_i .
$$
For $V=ab^2$ the momentum density cancels exactly, $\rho=N(E_A+E_B)/(L^3 V)$ and $p_\parallel=N\mu^2(1/E_A+1/E_B)/(L^3 V a^2)$. Transverse pressures vanish. The kinetic energy redshifts as $\dot E_i=-H_a p_i^2/(a^2 E_i)$, giving $\dot\rho=-\Theta\rho-H_a p_\parallel$, with $H_a=\dot a/a$, $H_b=\dot b/b$, $\Theta=H_a+2H_b$.

The homogeneous Einstein equations are
$$
 2H_aH_b+H_b^2=\rho,\qquad
 \dot H_a=-\Theta H_a+(\rho+p_\parallel)/2,\qquad
 \dot H_b=-\Theta H_b+(\rho-p_\parallel)/2 .
$$
The constraint defect obeys $\dot C=-2\Theta C$. Start with $H_a=H_b=\sqrt{\rho_0/3}$. The [tensor argument](../Tensor/README.md) explains how the directional difference records the relative path.

## 3. A short trip with unequal ages

Fix $L=2^{40},P=2^{34},N=2^{32}$ in these units. The dimensionless parameter is
$$
 \delta=L^2\rho_0=NP(\sqrt2+\sqrt5)/L^2\approx0.000222796.
$$
Since $`0<p_\parallel<\rho`$, both rates stay positive by the integrating factor $V$. Density decreases. Each $\dot H_i\le\rho_0$. Thus up to time $L$ both scales obey
$$
 1\le a,b \le \exp(\sqrt{\delta/3}+\delta/2)<1.01.
$$
This bound also keeps the equations regular for the interval in question. The positive relative coordinate speed
$$
 v(a)=\frac1{a\sqrt{a^2+1}}+\frac1{a\sqrt{4a^2+1}}
$$
decreases and lies between 1 and 1.16. Hence $X_A-X_B=L$ first occurs at $`0.85 L<T<L`$. We have

```math
 0.6 L<\tau_A<\tau_B<L,\qquad
 \frac{\dot\tau_B}{\dot\tau_A}
       =2\sqrt{\frac{1+a^2}{1+4a^2}}>1.26.
```

The ideal readout needs only this window. Numerical integration gives $T/L=0.8715693000$, $\tau_A/L=0.6174453832$, $\tau_B/L=0.7801372615$. Neither member has completed a full circuit alone.

## 4. Do we need a universal time to get this answer?

Tilt the coordinate slices by $t'=t+\zeta L\sin(2\pi x/L)/(2\pi)$ with $|\zeta|<1$. They are spacelike for $a\ge1$. Let $k=\zeta\cos(2\pi x/L)$ and $w=dx/dt$. Then $dt'/dt=1+kw>0$ and $w'=w/(1+kw)$. The line element gives
$$
 (d\tau/dt')^2=(1-kw')^2-a^2(w')^2 .
$$
Multiplying by $(1+kw)^2$ recovers $1-a^2 w^2$ exactly. [The calculation](check.py) integrates 16 transformed paths. For one launch position the coordinate durations are $0.954466 L$ and $0.819759 L$ for two tilts. Proper durations and the event agree. This is covariance of this experiment in one solution. The homogeneous matter supplies a distinguished physical rest frame. No general quantum constraint algebra has been derived.

The local physical speed magnitudes $u,v$ of the two oppositely moving streams combine to $(u+v)/(1+uv)$ in their relative frame. This is the same one-axis bounded composition used in UHL. Here Lorentzian kinematics is an input. The coordinate separation rate used to count windings is a different quantity and can exceed one without faster-than-light communication.

## 5. Closing the local energy balance

[The record calculation](../Record/README.md) provides the internal Hamiltonians and the contact. The joint pointer changes each mean mass by a bounded nonnegative amount. Assign a smaller outgoing relative momentum by the two-body mass shells. This preserves both normal energy and momentum at every meeting, so the homogeneous metric and its first time derivatives match across the readout slice. The pressure may jump. The same expanding equations continue with the new constants. This is a well-defined ideal junction under the stated rule, with no resolved finite-duration interaction stress. It is distinct from the [graph experiment](../Front/README.md), where a reader physically travels through a sequence of gates.
