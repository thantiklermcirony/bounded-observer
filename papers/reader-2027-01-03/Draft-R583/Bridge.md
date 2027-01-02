# One-site evidence of work accessible through that site

**Bounded Observer R583 · Finite-system deduction and proposed test**  
[Port pulse theorem](Contact.md) · [Earlier delay experiment](Edge.md) · [Numerical control](bridge.py) · [Results](bridge.txt)

The 291-trial test in [Edge](Edge.md) can reach further. The hidden system may have arbitrary finite dimension and internal correlations. The generator need not conserve total qubit count. Even the work criterion can be restricted to controls at the observed port. Under the following assumptions, **the same observations on single specimens can witness that a work-yielding cycle exists through the ports of at most three copies**. The experiment does not itself extract that work.

## 1. Assumptions and consequence

Write $G=|1\rangle\langle0|\otimes I$, $P=GG^\dagger$, $Q=I-P$. Assume a fixed finite-dimensional Hamiltonian $H$ in angular units and a faithful resting preparation

```math
 \rho=\mathrm{diag}(1-q,q)\otimes\sigma,
 \qquad 0<q<1/2,\qquad [H,\rho]=0.
```

Only the observed qubit is assumed independent of the remainder. Use the operation class in [Contact](Contact.md). In a proposed work cycle on $m$ independent copies one may wait freely and apply arbitrary joint pulses to their $m$ ports. Work is the decrease in mean total energy at the end of a cycle. Each laboratory trial for the statistical test is instead a fresh one-copy experiment with a local reset and readout.

Write $O(t)=e^{itH}Oe^{-itH}$. Let $\nu$ be the largest absolute frequency in $P(t)$ and $a_0$ the least signed frequency in $G(t)$. If no such cycle on $m$ copies yields work, then

$$
 a_0\ \ge\ (m-1)\nu.
$$

Indeed $G\otimes P^{\otimes(m-1)}$ has a nonzero component at $a_0-(m-1)\nu$ and has population ratio $q/(1-q)<1$. A negative frequency would give a work cycle by the finite pulse construction in [Contact, section 2](Contact.md).

Let $p(t)=\mathrm{tr}[(|1\rangle\langle1|\otimes\sigma)Q(t)]$. This is the probability that the qubit is empty after it was loaded to one. We claim

$$
 2\arcsin\sqrt{p(t)}\ \le\ \nu t,\qquad t\ge0 .
$$

Consequently no work through the pooled ports implies

$$
 \boxed{a_0 t\ge 2(m-1)\arcsin\sqrt{p(t)}} .
$$

The derivation uses neither a decomposition by excitation count nor the global energy span.

## 2. Why the rate of change is bounded

The probability starts at zero, takes values in $[0,1]$ for all times, and its frequencies have magnitude at most $\nu$. The trigonometric comparison below is the integrated form at an extremum of the classical Bernstein–Szegő bound. See [Bernstein-type inequalities, section 2](https://publicatio.bibl.u-szeged.hu/3240/1/2150364.pdf). We include the proof to handle arbitrary incommensurate gaps.

First let $z(x)$ be a real trigonometric polynomial of degree at most $k\ge1$, with $|z|\le1$ and $z(0)=1$. Then $z(s)\ge\cos(ks)$ for $0\le s\le\pi/k$. Otherwise choose an interior $s$ with strict reverse inequality. For sufficiently small $\epsilon>0$ and sufficiently small $0<\eta<1/\cos(k\epsilon)-1$, subtract $(1+\eta)\cos(k(x+\epsilon))$ from $z(x)$. The signs of the difference at $-\epsilon,0,s,\pi/k-\epsilon$ are respectively negative, positive, negative, positive. They then alternate at the remaining extrema of the subtracted cosine. This gives more than $2k$ distinct zeros per period. Multiplication by $e^{ikx}$ turns the difference into a nonzero polynomial of degree at most $2k$ in $e^{ix}$, a contradiction.

Fix an energy eigenbasis. Round all energies down to multiples of $\delta>0$, keeping the eigenvectors fixed. The rounded evolution still gives a genuine probability $p_\delta(t)$ starting at zero. No new matrix entry of $P$ appears. Each energy difference at an existing entry changes by at most $\delta$. Thus $z(x)=1-2p_\delta(x/\delta)$ has degree at most $k=\lfloor\nu/\delta\rfloor+1$. The comparison implies $2\arcsin\sqrt{p_\delta(t)}\le k\delta t$, trivially also when $k\delta t\ge\pi$. Let $\delta\downarrow0$. The rounded matrices converge at each fixed time, proving the claim even for $\nu=0$.

## 3. Which frequencies a phase experiment really sees

Prepare $\rho_+=|+\rangle\langle+|\otimes\sigma$ locally. The complex qubit response obeys

```math
 f(t)=2\,\mathrm{tr}(\rho_+G^\dagger(t))
 =\frac{\mathrm{tr}(\rho G^\dagger(t)G)}{1-q}
 =\sum_\omega \frac{\mathrm{tr}(\rho G_\omega^\dagger G_\omega)}{1-q}\,e^{-i\omega t},
```

where $[H,G_\omega]=\omega G_\omega$. To see why, put $r=q/(1-q)$ and use

$$
 2\rho_+=Q\rho/(1-q)+P\rho/q+(G\rho+\rho G^\dagger)/(1-q).
$$

Stationarity preserves $\rho G=rG\rho$ under translation, so $G^\dagger(t)$ has ratio $r^{-1}$. Ratios multiply. An operator $D$ of ratio $s\ne1$ has $\mathrm{tr}(\rho D)=0$ by cyclicity. This removes the diagonal and double-lowering contributions in the expansion. Distinct energy components are orthogonal under the stationary trace. The remaining weights are positive on all nonzero lines and sum to one. Internal coherences are allowed. Independence of the observed qubit was essential here.

## 4. The same thresholds now test access to work

Fix $T_0>0$ in advance. Use independent fresh preparations with fixed dynamics. Require **both** of these outcomes to reject the hypothesis of no work via three ports.

* At least **62 empties in 155** loaded trials at $`t_*=2T_0/3`$.
* At least **89 hits in 136** phase trials. Use independent delays with continuous density $2(1-t/L)/L$ on $[0,L]$ for $L=16T_0$. A hit projects the qubit onto $(|0\rangle+e^{-i\omega_0 t}|1\rangle)/\sqrt2$ for $\omega_0=\pi/T_0$.

If $`p(t_*)\le\sin^2(3\pi/16)`$, the first binomial tail is below 0.009852. Otherwise section 1 forces $a_0\ge9\pi/(8T_0)$ under the hypothesis. Each line in section 3 is at least $\pi/(8T_0)$ above $\omega_0$. Integrating the cosine response over the triangular density gives squared sinc at $(\omega-\omega_0)L/2$, where $\mathrm{sinc}(x)=\sin(x)/x$. Its absolute argument is at least $\pi$, so the hit probability is at most $(1+\pi^{-2})/2$. The second tail is below 0.008981. Thus 0.009852 bounds the probability of a false rejection over the entire stated null class.

This is a test of a conjunction. The interpretation as a port work witness requires independently justified stationarity, the cut product, the control model, accurate preparations and phase tracking, and the physical delay law. Discretizing that law can reintroduce unbounded frequency aliases. The test gives neither the pulse times needed to extract work nor a uniform lower bound on the gain.

## 5. A control with internal correlations and no physical count conservation

Use $T_0=\pi$, $\tau=\mathrm{diag}(2,1)/3$, $\eta=\mathrm{diag}(4,1)/5$. In an auxiliary basis put the port and a second qubit in $\tau\otimes\tau$, the third in $\eta$. On the first two let $N_{12}$ count occupied qubits, $\psi=(|01\rangle-|10\rangle)/\sqrt2$ and

```math
 H^{(m)}_{\rm pair}=mN_{12}-|\psi\rangle\langle\psi|-|11\rangle\langle11|.
```

On the hidden pair transform by $`V=\mathrm{CNOT}_{2\to3}(R_y(\pi/3)\otimes I)`$, with the controlled bit flip applied last. In the laboratory basis take $\sigma=V(\tau\otimes\eta)V^\dagger$ and $`H=(I\otimes V)(H^{(m)}_{\rm pair}\otimes I)(I\otimes V^\dagger)`$. The state is stationary and the two hidden qubits have occupations $5/12$ and $9/20$ with a non-product joint state. The generator fails to commute with the ordinary three-qubit count. Its encoded pair count is conserved. The hidden basis change leaves every port observation and port pulse sequence invariant.

For $m=2,\ldots,6$ the pair accounts for all work accessible to the port. Its state is passive on $m$ copies by [R582](../Draft-R582/Transfer.md). The inert spectator cannot affect such controls. The local raising lines are $m-1,m$ and the largest neutral frequency is 1. Thus $m+1$ copies yield a negative extreme line and admit a port work cycle. In contrast, a global unitary already gains work on one copy. A vacuum with the less probable spectator label has population $4/45$ at zero energy. A one-excitation vector with the more probable spectator label has population $8/45$ at positive energy. They can be exchanged only with broader access than these ports supply.

At $m=2$ the free loss and phase hit probabilities are $1/2$ and $3/4$ respectively, giving joint power 0.990266. At the other four depths they are both $1/2$. The [calculation](bridge.py) checks these values directly in the laboratory basis. It verifies the lines, count commutators and reduced states, and checks the rational binomial tails. These are model tests. They show why the resource statement must identify exactly who is allowed to act.
