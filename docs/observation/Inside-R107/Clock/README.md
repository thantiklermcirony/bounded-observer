[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R107/Clock/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two stopwatches and a finite source

[R107](../README.md)

**A single local register can keep both elapsed times and a decision.** Let one dial run just before a scalar mark and the other just after. In the expanding history the later reading is four times the earlier one in the calibrated limit. At a symmetric turn the two agree. The machine writes both dial readings and whether the later one exceeds twice the earlier one. It needs neither a radiative probe nor a synchronized array.

There are two results with different physical inputs.

| Input to the device | Sufficient upper bound on the probability of a bad record in one pass |
|---|---:|
| Prescribed local rate on either specified trajectory | $1/4{,}000{,}000$ |
| A finite quantum source generating either rate to controlled accuracy, with conserved total energy and mutual disturbance | $1/400{,}000$ |

The second is an autonomous **simulation of the rate input**. It supplies an energy account for the measurement in that model. Deriving this source or the rate coupling from gravitational dynamics remains open.

## 1. The physical input and the two elapsed times

Take $c=\hbar=1$. Take a single comoving worldline with proper time $\tau$, a scalar reading $s=x$, and two candidate histories with $A>0$.

| History | $L(x)$ | $\tau(x)$ |
|---|---|---|
| E | $Ae^x/2$ | $A(e^x-1)/4$ |
| B | $A\cosh x$ | $A\sinh(x)/2$ |

Let $P$ be the proper period of a calibrated matter dial and $t=\tau/P$. Assume only $0.4\le a=A/P\le0.65$ in choosing the instrument. Put

$$
r(x)=\frac{dt}{dx}=\frac{L(x)}{2P},\qquad
\lambda(t)=\frac{1}{r(x(t))}.
$$

The first model requires a **local material coupling** of strength $\lambda/P=ds/d\tau$ to a trigger. For example, a comoving conserved density in a homogeneous volume proportional to $L$ can supply this dependence given a chosen normalization and interaction. Knowing the existence of a scalar would not by itself give the coupling. A change of variables that also transforms the coupling leaves all predictions intact.

Start at $x_0=-1.6$. The trigger angle $\sigma$ will approximately follow $x+u$ with $|u|\le b=0.02$. Define $h=\log 4$ and the aperture

$$
f_l(v)=\frac{128}{35}\sin^8(\pi v/l),\qquad 0\le v\le l
$$

with zero outside and periodic extension of period $2\pi$. It has integral $l$. Use $f_-(\sigma)=f_h(\sigma+h)$ and $f_+(\sigma)=f_h(\sigma)$. These are positive weights on two adjoining intervals. The dials measure **weighted proper durations**, in turns,

```math
z_\pm(u)=\gamma_\pm\int_{x_0}^{2}r(x) f_\pm(x+u)\,dx,\qquad
0.99\le\gamma_\pm\le1.01.
```

The constants $\gamma_\pm$ are independent calibration factors. The smooth ramps avoid sharp time gates. Set

$$
C=\prod_{j=1}^4\left(1+\frac{h^2}{4\pi^2j^2}\right)^{-1}>0.93,\qquad v=\frac34 a C .
$$

For $\gamma_\pm=1$ the two centers are

| History | $z_-$ | $z_+$ |
|---|---:|---:|
| E | $ve^{-u}/4$ | $ve^{-u}$ |
| B | $v(e^{-u}/4+e^u)$ | $v(e^{-u}+e^u/4)$ |

Indeed $`\int_0^h e^y f_h(y)\,dy=C(e^h-1)`$. Twice integrating by parts for a unit-mean $\sin^{2j}$ weight reduces the power by two and contributes the displayed factor indexed by $j$. Reflection supplies the negative exponential.

The same decision tolerates a further pointwise factor between $0.99$ and $1.01$ multiplying $r$ in the prescribed model. Assume the actual $r$ has maximum and total variation each at most $2.2$ from preparation to readout. The trigger follows the reciprocal of the actual $r$.

**A common readout window.** Wait between $2P$ and $2.1P$ of elapsed proper time after preparation in either history. Both then have $`2<x<3.1`$, even with the additional duration error. Indeed, elapsed time in periods at $x=2$ is at most $1.01(0.65)(\sinh 2+\sinh 1.6)/2<2$. At $x=3.1$ it is at least $0.99(0.4)(e^{3.1}-e^{-1.6})/4>2.1$. The original profiles satisfy the variation assumptions. In E, $r$ grows from below $0.033$ by the elapsed time in periods. In B it decreases from below $0.84$ to $a/2$, then increases to below $1.69$ by $r^2=t^2+(a/2)^2$. Thus its variation is below $0.84+1.69-0.4$. The decision can be retrieved at the same delay without first guessing the geometry.

Using $`0.979<e^{\pm u}<1.022`$ and enclosing each term with factors $0.99^2,1.01^2$ gives

```math
0.067<z_\pm<0.636,\qquad
z_+-2z_->0.128\quad(\mathrm E),\qquad
2z_--z_+>0.306\quad(\mathrm B).
```

For E the common $e^{-u}$ factors out before taking the difference. Thus a circular error below $\delta=0.04$ turns on each dial gives no wrap and changes the comparison by at most $3\delta=0.12$. The ratio comparison removes a common period scale. A coarse range for that scale is still needed to avoid aliasing and resolve the shorter reading.

## 2. A detector with a positive spectrum

All its degrees of freedom are internal at one worldline. Use dimensionless Hamiltonians generating evolution in $t$, so proper energies are divided by $P$. The two dials each have $d=256$ energy labels $n=0,\ldots,d-1$ with number operators $N_\pm$. Their clock Hamiltonian is

$$
W(\sigma)=2\pi\left[\gamma_- f_-(\sigma)N_-+\gamma_+ f_+(\sigma)N_+\right].
$$

Each dial begins in the normalized state with real amplitudes $c_n$ from the coefficients of $(1+y+\cdots+y^{21})^{12}$, padded by zeros. Use the time basis

$$
|j\rangle_{\rm time}=d^{-1/2}\sum_{n=0}^{d-1}e^{-2\pi i n j/d}|n\rangle .
$$

The memory contains two blank bytes and one blank bit, with degenerate bare energies. Let $U$ leave the two time-basis labels unchanged and XOR into those 17 bits the two labels $j_-,j_+$ and the test $j_+>2j_-$. It is a self-adjoint permutation in this basis. Therefore $G=\pi(I-U)/2$ is positive and $e^{-iG}=U$. The copy aperture $g(\sigma)=f_{0.4}(\sigma-1.55)/0.4$ has integral one and starts after both dials have stopped. This is a reversible write in a fixed basis. It preserves the superposition in the joint state.

For the trigger take Fourier momenta $1$ through $2K+1$, $K=2^{18}$, on the circle of $\sigma$. Let $\Pi$ be projection onto this band and use a hat for compression of multiplication. Define the positive matrices

```math
D=P_\sigma+\widehat g\, G,\qquad P_\sigma=\mathrm{diag}(1,\ldots,2K+1),\qquad
H_{\rm det}(t)=\lambda(t)D+\widehat W.
```

Here $`\|D\|\le 2K+31`$ and $`\|W\|<6000`$. Nothing switches at a scheduled proper time. The input rate advances the trigger, which controls both stopwatches and the final write. The prescribed input can exchange energy with the detector.

Initially the trigger is the normalized band projection of $e^{i(K+1)\sigma}\chi(\sigma-x_0)$ where $\chi$ is the normalized compact envelope proportional to $\cos^8(\pi u/(2b))$ on $[-b,b]$. The timing and location of this preparation relative to the proposed turn are assumptions.

## 3. From the ideal readings to the finite record

First use the entire Fourier line of the circle as a comparison. In $x$, the generator is $-i\partial_\sigma+gG+rW$. On each occupied characteristic $\sigma=x+u$ the dials acquire the above phases, then the complete write $U$ acts. Each fixed reading in the common window lies after the write and before wrap since $3.1+b<\pi$. No observer has to know $u$.

For one dial with center $z$, the probability of label $j$ is

$$
\frac{\left|\sum_n c_n e^{-2\pi i n(z-j/d)}\right|^2}{d\sum_n c_n^2}.
$$

Cauchy–Schwarz bounds the denominator below by $22^{24}$. At circular distance at least $\delta$, the geometric sum of length 22 in the numerator before taking powers has modulus at most $1/\sin(\pi\delta)$. Since $\sin(\pi\delta)>3\delta$, the union over both dials and all labels costs at most

$$
2d(22\cdot3\delta)^{-24}<(1/5000)^2.
$$

This bound holds for every occupied offset. Define the good output set for a history by the correct decision and two stored readings within $\delta$ of the predicted centers for *some common allowed offset*. This is a fixed projector on memory, so it also applies when the trigger is in superposition and after projection into the physical band. The decision alone uses only the written bit, with one denoting E.

**Trigger cutoff.** Remove the carrier. Uniformly through the experiment the internal propagator along a characteristic factors into the copy exponential times the exponential of the integrated diagonal $rW$. For the derivatives of their Hermitian exponents in $u$ of order $l=1,\ldots,8$, a bound on the **sum** of the two norms is

$$
27000\cdot63^{l-1}.
$$

To see this, the absolute Fourier coefficient sum of the sine power inside its support is $128/35$. Its first seven derivatives join continuously to zero. The maximum angular frequencies inside each segment are $8\pi/h$ and $8\pi/0.4$, both below 63. The two clock apertures have disjoint interiors. In the integral of $`r\,\partial_u^l W`$, integrate once by parts. The starting boundary vanishes, the current boundary costs at most $\sup r$, and the integral against $dr$ costs at most the total variation. For the copy the derivative is just an endpoint value. The common prefactor is thus bounded by

```math
(2.2+2.2)\,2\pi(1.01)(255)\frac{128}{35}
+\pi\frac{128}{35(0.4)}<27000 .
```

The envelope derivative norms are at most $629^j$ through order eight by Fourier orthogonality on its support, using $4\pi/b<629$. Within each exponential the exponent commutes with its derivatives. Repeated product differentiation therefore bounds the order-$`j`$ derivative norm of the full envelope times propagator by $e_j$, with

$$
e_0=1,\qquad e_j=629e_{j-1}+
\sum_{l=1}^{j}\binom{j-1}{l-1}27000\cdot63^{l-1}e_{j-l}.
$$

Equivalently these are the derivatives at zero of the scalar majorant $\exp(629z+\sum_{l=1}^8 27000\cdot63^{l-1}z^l/l!)$. This product estimate does not require the write generator to commute with the dials.

Parseval bounds the omitted norm by $\epsilon=e_8/(K+1)^8$. Compare the exact band evolution to the band projection of the full solution. The free derivative commutes with the band. The missing input to multiplication costs at most $`\epsilon\int(\|gG\|+r\|W\|)dx`$ in vector norm by unitarity. Here the operator norm of the **multiplication** by $g$ is its supremum, even when the packet has passed the gate. Use the whole length bound $4.7$ in this term. Including initial normalization and restoring the omitted tail, the vector error is bounded by

$$
(2+4.7\cdot30+2.1\cdot6000)\epsilon<1/4000.
$$

Projection onto bad memory outcomes and squaring gives error below $(1/5000+1/4000)^2<1/4{,}000{,}000$.

## 4. Remove the external time dependence in a finite simulator

Here is one explicit way to make both possible rate histories using a single time-independent Hamiltonian and two source preparations. The new coordinates are internal pointer variables. They have no assigned interpretation as physical spatial dimensions.

Use a square torus of side 8 with coordinates $q_1,q_2$, and $N=2^{40}$ Fourier modes numbered $1,\ldots,N$ on each axis. The free generator $H_s=(\pi/4)\mathrm{diag}(1,\ldots,N)$ on the first axis translates $q_1$ at unit speed and leaves $q_2$ fixed. With $\rho$ the torus distance to the origin, compress multiplication by $\Lambda(q)=1/\max(\rho(q),1/50)$ to the source band. Take

$$
\boxed{H_{\rm all}=H_s\otimes I+\widehat\Lambda\otimes D+I\otimes\widehat W.}
$$

Every term is positive semidefinite and the total energy is conserved. Momentum changes, entanglement and changes to the source due to the measurement are included by this generator. No resets or replacements occur.

For each coordinate prepare amplitudes $\sqrt{2/(N+1)}\sin(\pi j/(N+1))$ at Fourier index $j$, with phase $e^{-i\pi j q_{\rm start}/4}$ to center the packet. Choose the starting centers at $x_0$ from these free trajectories,

$$
q_E(t)=(t+a/4,0),\qquad q_B(t)=(t,a/2).
$$

Here $t$ uses the origin $\tau(0)=0$ in the respective history. Only the initial positions differ for fixed $a$. Both paths move at the same constant speed, and neither reaches a coordinate cut. Their distances are $ae^x/4$ and $a\cosh x/2$ respectively, exactly the functions $r(x)$ above. Both exceed $1/50$. Thus one positive coupling to distance can simulate either input. The parameter distinguishing the histories is supplied by the preparation. This is also a concrete non-gravitational way to mimic the record.

**Bound the disturbance.** For the freely translating source packet, the expectation of the cosine of the angular displacement from its center on either axis is $\cos(\pi/(N+1))$. Indeed it is the sum of adjacent products of the real sine amplitudes, found by adding their two neighboring values. For a displacement $|y|\le4$ use $|y|\le4|\sin(\pi y/8)|$. Thus the root mean square torus distance from the moving center in two coordinates is at most $2\sqrt2\pi/(N+1)<9/N$.

For a source point at distance $d_q$ from that center, the reverse triangle inequality and the cap give

$$
|\Lambda(q)-1/r(x)|\le 50 d_q/r(x).
$$

Compression only reduces the resulting norm on a band state. Compare the exact joint evolution with the product of the free source and the prescribed-input finite detector. Their generators differ on that product by at most $`(9/N)(50/r)\|D\|`$ in vector norm. Integrating with $`dt=r\,dx`$ bounds the joint vector error by

$$
\frac{9\cdot50\cdot4.7}{N}(2K+31)<0.00108.
$$

This comparison controls one superposed source packet, without conditioning on a favorable source position. Adding both vector errors to the ideal failure amplitude gives

$$
\Pr(\text{bad record})<
(1/5000+1/4000+0.00108)^2<1/400{,}000.
$$

The bound applies at each fixed time in the stated readout window. It supplies no infinite retention guarantee.

## 5. Separating histories versus identifying a cause

The written bit gives a lower bound on trace distance between the two simulated memory states at the same elapsed time. The difference in the probability of a one exceeds $1-2/400{,}000=0.999995$. Yet for *either* history, the trace distance between the full detector driven by the prescribed rate and the one driven by the simulator is below $0.00108$. Indeed, discarding the source cannot increase trace distance, and the distance of pure states is bounded by their vector norm difference. Even a different final measurement on the whole detector could distinguish these two **origins** with equal-prior success at most $(1+0.00108)/2=0.50054$.

This limitation extends beyond the binary comparison. Suppose a finite apparatus sees the input only through $\lambda(t)D(t)$, with all its other interactions identical in the two realizations and independent of the source coordinates. The same product-state comparison bounds its trace distance by

```math
\frac{450}{N}\int \lambda(t)\|D(t)\|\,dt .
```

Thus any fixed finite integrated sensitivity on these windows can be imitated to arbitrary positive tolerance with a sufficiently large finite source. The required energy bound grows with $N$. A device that also probes another property of the geometry or inspects the source directly tests a different question.

## 6. What is paid for, and what remains external?

The detector has $`(2K+1)d^2\,2^{17}`$ states. The two source coordinates multiply this by $N^2$. The joint state space fits in 133 qubits by dimension alone. That count says nothing about gate complexity or accuracy of the required interactions. The total proper energy is bounded by

$$
\frac{\pi N/4+50(2K+31)+6000}{P}<\frac{10^{12}}{P}.
$$

The initial source mean is $\pi(N+1)/(8P)$ by symmetry. Since the remaining positive terms together are bounded by $34\times10^6/P$, conservation bounds the net change of the source mean by less than $0.00008$ of its initial value. A small fractional change can still cost considerable absolute energy.

The first model is local in the sense of one worldline coupled to a local rate. Its source and metric are prescribed. The second is a finite autonomous quantum system with an explicit positive supply. Neither constructs spatially local matter fields for the internal interactions. The initial alignment with the turn, the clock preparation, the rate law, the coherent comparison and blank memory are inputs. Gravitational loading, the physical origin of these source states, confinement, uncontrolled environmental couplings and resetting the apparatus are outside the calculation. A record of a local rate history alone cannot select its gravitational cause.

Run `python -B check.py` with standard Python. The script uses integer and rational bounds for the margins, derivative recursion, packet tails, energies and errors. The output is in `results.txt`. These are analytic estimates with arithmetic checks. The joint matrix was neither simulated nor verified in Lean.
