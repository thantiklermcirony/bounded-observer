# A returning material source for the six tidal pulses

[Illustrated guide](Two-Meters.pdf) · [Joint test](Pair.md) · [What the probe measures](Tides.md) · [Which time weights matter](Curl.md) · [Exact checks](Actuator.py) · [Output](Actuator.txt)

Can we actually move positive mass in the pattern required by the tidal calculation? The signed source in Tides has zero total mass. Some of its entries must be negative. **A difference between two positive configurations can do this.** The distinction matters because the time weights of the measured pulse need not be those of the internal forces that produce it.

**[P] Within a specified continuum model.** Two streams of massive carriers moving in opposite directions, three stores and a tensioned support give a conserved perturbation of the tidal form. The entire stress tensor returns to its reference value within a finite time. The only programmed input is at the centre. A specified averaging rule gives exactly the six staggered source columns, with finite gains, including both signs and any fixed finite list of weak time weights. Neither the total weight nor its first time moment has to vanish.

This is a flat-background, classical construction. We assume ideal reversible energy transfer at the stores in the sense of the balance equations below. We have not proved microscopic reversibility of the switches, preparation of the reference state, return of a controller's memory or a self-consistent gravity and matter cycle. The particular averaging rule and the use of structure below one grid cell are extra inputs.

## 1. Why the support must be counted

Use $c=1$. For any spatially confined symmetric conserved stress tensor, two integrations by parts give

```math
 \frac{d^2}{dt^2}\int x_i x_j T^{00}\,d^3x=2\int T^{ij}\,d^3x .
```

If the spatial stress is positive semidefinite at all times, the trace of the second moment is convex. A return of its first derivative requires zero integrated spatial stress throughout the interval. A collection of free massive streams with positive kinetic stresses alone cannot make a nontrivial cycle of this kind. Tension supplies a negative spatial stress while carrying positive energy.

Use a straight line $x=x_c+s w$, $`-R<s<R`$, with a nonzero spatial vector $w$. Densities below are per unit $s$. Embed them in three-space by integration against $`\delta^3(x-x_c-sw)\,ds`$. Two beams move at coordinate speeds $\pm v$, with physical speed $v|w|<1$. A beam of energy density $e_\pm$ contributes
$$
 (T^{00},T^{0i},T^{ij})=(e_\pm,\ \pm v w_i e_\pm,\ v^2 w_i w_j e_\pm).
$$
This is timelike dust. At rest in the laboratory the reference apparatus has two steady counterpropagating beams of density $F>0$ each, reflecting at its ends. At both ends the incident beams deliver momentum per time of magnitude $2F v^2 |w|$. A straight support carries this tension $S=2F v^2 |w|$ and energy per unit physical length $U>S$. Its stress per unit $s$ is $-S w_i w_j/|w|$, exactly cancelling both beams' reference momentum flux. The two energy currents cancel too. Thus even the endpoint terms of the total divergence vanish. The reflectors can carry positive stationary mass. There is no unaccounted external force in this balance.

One explicit elastic law near equilibrium uses dimensionless line density $n$, with rest energy per physical length
$$
 U(n)=S+K/2+\mu n+Kn^2/2,\qquad p(n)=nU'(n)-U(n),
 \quad K,\mu>0 .
$$
Here $p$ is longitudinal pressure from varying the length at fixed material amount. At $n=1$ we have $p=-S$ and $U=S+\mu+K$. For a small longitudinal velocity $b$, continuity and momentum balance give $\partial_t\delta n=-\partial_\ell b$ and $(\mu+K)\partial_t b=-K\partial_\ell\delta n$ with physical arc coordinate $\ell$. The longitudinal squared speed is $K/(\mu+K)$. Transverse displacement $y$ obeys $U\partial_t^2y=S\partial_\ell^2 y$ at linear order. Both speeds are below one, as in [Carter, section 5.1](https://inspirehep.net/files/868405c1020286935f0ba8161f1c2206#page=12). The support is stationary in the exact solution. The pulse never reaches the reflectors. These speed checks concern the ideal support near its operating point, without a general stability claim for the apparatus.

## 2. One local command

Install stores at $s=0,\pm a$ with $`0<a<R`$. Write $T=a/v$ for the flight time to either outer store. Let $q(t)$ be a real, continuously differentiable, compact command with energy units and $h(t)=q'(t)$. At a store, transfer an equal energy rate into each outgoing stream. Positive transfer releases stored energy. Negative transfer collects an equal amount from both streams. Opposite momenta cancel locally. Denote the net rate **per stream** per unit $s$ by
$$
 r(t,s)=[h(t)+h(t-2T)]\delta(s)
       -h(t-T)[\delta(s-a)+\delta(s+a)] .
$$
Use the local equations
$$
 (\partial_t\pm v\partial_s)e_\pm=r,\qquad
 \partial_t M=-2r
$$
where $M$ is the sum of stationary stored energy measures. Equal source terms cancel in momentum balance. The factor of two in the storage law gives energy balance.

The delays need no remote instruction. At the centre demand outgoing flux $vF+h(t)$ on both sides. At each outer store demand outward flux $vF$, collecting or releasing the difference from the incident outward beam and doing the same to the inward beam. A disturbance takes time $T$ to arrive and comes back as a deficit of the same size. The centre then receives $vF-h(t-2T)$ on both sides, precisely accounting for the second term in its rate. This feedback uses the incident streams at each event. It assumes identical travel times, lossless conversion on demand and an ideal point switch. The control program still has to be supplied. Without any trigger or distinct initial controller state a deterministic equilibrium cannot choose a pulse.

For $`0<s<a`$ the explicit solution is
$$
 e_+=F+h(t-s/v)/v,\qquad
 e_-=F-h(t-2T+s/v)/v .
$$
Interchange the two at $-s$ and set both equal to $F$ outside the stores. The changes of the three stored energies are
$$
 \delta M_0=-2[q(t)+q(t-2T)],\qquad
 \delta M_{+a}=\delta M_{-a}=2q(t-T).
$$
Checking the jumps gives exactly $r$. The conditions
$$
 vF>\sup |h|,\qquad M_0^{\rm ref}>4\sup |q|,
 \qquad M_{\pm a}^{\rm ref}>2\sup |q|
$$
keep every stream and store positive. Every part has future causal energy flux for any timelike observer. For the support this follows from $U>|p|$ in its rest frame. For the beams and stores it follows from timelike transport. These facts also hold for their sum. The negative changes are relative to the steady reference.

For carriers of individual energy $\gamma m$, a positive rate $r_0$ at a single store corresponds to releasing $r_0/(\gamma m)$ carriers per unit time in each direction. A store can count their rest mass and the remaining kinetic energy separately with the same signed transfer. This is a continuum stream model. It ignores shot noise and does not specify a microscopic trap. If the command has duration $D$, every stress change is confined to $|s|\le a$ for duration at most $D+2T$.

## 3. What the source couples to

Define

```math
 \psi(s,t)=v\int_{|s|/v}^{2T-|s|/v} q(t-u)\,du
 \quad (|s|\le a),
 \qquad
 f_{ij}(x,t)=w_i w_j\int\psi(s,t)\delta^3(x-x_c-sw)\,ds ,
```

extending $\psi$ by zero outside the two outer stores. Then
$$
 \delta T^{00}=\partial_i\partial_j f_{ij},\qquad
 \delta T^{0i}=-\partial_t\partial_j f_{ij},\qquad
 \delta T^{ij}=\partial_t^2 f_{ij}.
$$
To verify this, $w\cdot\nabla$ on the embedded line amounts to differentiating its density in $s$. For $`0<s<a`$ we have $\partial_s\psi=-q(t-s/v)-q(t-2T+s/v)$. The three jumps of $\partial_s\psi$ equal the three storage changes. Its derivative away from the jumps gives the two beam density changes added together. The mixed and time derivatives give their current and stress. Thus [the tidal source](Tides.md) is exactly the difference of the two full stress tensors in this model.

The total energy, momentum, energy dipole and angular momentum changes vanish by integration by parts and symmetry of $f$. Write $`J(t)=\int\psi(s,t)\,ds`$. The second moment change is $2w_i w_j J(t)$, with

```math
 J(t)=2v^2\int_0^{2T}\min(u,2T-u)\,q(t-u)\,du .
```

Consequently

```math
 \int J\,dt=2a^2\int q\,dt,\qquad
 \int tJ\,dt=2a^2\int (t+T)q(t)\,dt .
```

A single nonnegative command of positive area gives a nonzero total quadrupole pulse. Subtract a delayed copy to cancel the area and retain its first moment. Take a second difference to cancel both. **Returning the stores forces zero net transfer $`\int h\,dt`$. It does not force a zero-area quadrupole.** The two compulsory time derivatives in the stress should not be counted a second time as a high-pass filter on $f$.

The actuator has a checkable frequency and angle dependence. With Fourier factor $e^{i\omega t-iks}$, define $\mathrm{sinc}(u)=\sin(u)/u$ with value one at zero. In three dimensions $k$ is the wave vector dotted with $w$. The frequency multiplier from $q$ to $\psi$ is
$$
 2a^2 e^{i\omega T}
 \mathrm{sinc}\big((\omega-vk)T/2\big)
 \mathrm{sinc}\big((\omega+vk)T/2\big).
$$
Indeed substitute $u=\lambda+\eta,\ s=v(\lambda-\eta)$ in the profile integral. Both new variables independently cover $[0,T]$ with Jacobian $2v$. After removing the centre delay and zero-frequency gain, the departure from one is at most $((\omega T)^2+(ka)^2)/12$, using $|1-\mathrm{sinc}(x)|\le x^2/6$ from the cosine integral. At $k=0$ the first positive zero is $\omega=2\pi/T$. These are predictions of the specified actuator, not universal gravitational constants.

## 4. Exact transfer to the staggered grid under a stated sampling rule

Keep $\tau=1/2$ and unit spatial spacing from [Tides](Tides.md). Use staggered addresses appropriate to each tensor component. In each coordinate of step $b$ define three normalized sampling kernels

```math
 K_0(x)=(b-|x|)_+/b^2,\qquad
 K_1(x)=\mathbf1_{|x|< b/2}/b,\qquad K_2(x)=\delta(x).
```

Sample a stress component by the product of these kernels in the four coordinates. The kernel index in each coordinate is the number of occurrences of that coordinate in the component's two indices. Thus $T^{00}$ uses a time point and three spatial hats. The mixed component $T^{0i}$ uses boxes in time and direction $i$ and two spatial hats. Sample $f_{ij}$ at a time point with the same spatial kernels as $T^{ij}$.

For $j=0,1$ the sample of a derivative using $K_j$ is the centred difference of samples of the undifferentiated quantity using $K_{j+1}$. Integrate by parts for the hat and use the fundamental theorem for the box. Applying this twice gives the exact discrete formulas with $d_0=2$ times the half-step difference and $d_i$ the spatial half-step difference. The line configurations below avoid ambiguous products at singular samples. The time averaging of $T^{ij}$ and the spatial averaging of $T^{00}$ differ. These entries cannot be interpreted as a pointwise stress tensor measured at one event. Causality and positivity have been checked **before** sampling. The weights describe a reporting convention. A measurement using future sample support has to wait until those data arrive.

### One pulse per time slot

Take $v=1/2,\ a=1/8,\ R=1/4$, hence $2T=\tau$. Use $q(t)=g(t/\tau)$ for $g(x)=x^2(1-x)^2$ on $[0,1]$ and zero elsewhere. The peak is $1/16$ and $|q'|\le1/(2\tau)$. The choices $F=3$ and unit reference energies at the stores satisfy the positivity conditions. The support may use $K=\mu=1$. The following vectors keep $v|w|\le1/\sqrt2$.

* For a diagonal port take $w=e_i$ through an integer site. Only its centre is sampled in direction $i$. At the first tick the sole $f$ entry has value
$$
 G_{\rm diag}=\psi(0,\tau)=v\tau/30=1/120.
$$
* For a mixed port take the centre at $(e_i+e_j)/2$ from an integer site. Cross two independent lines $w=e_i+e_j$ and $w=e_i-e_j$ there, commanded by $q/2$ and $-q/2$ respectively. The two boxes encompass the active segments. Diagonal point samples in the corresponding directions miss both segments. The integrated continuum diagonal moments also cancel. The mixed entry at tick one is
$$
 G_{\rm mix}=J(\tau)=11v^2\tau^2/480=11/7680.
$$
Here $`\int_0^1 \min(x,1-x)g(x)\,dx=11/960`$. The mixed entry is counted once as a control and twice in the ordered contraction. The crossing lines and their stores are assumed to be separate interpenetrating species without unwanted interactions.

All other ticks give zero for $f$ since its support in time is $[0,2\tau]$ and both endpoint values vanish. The actual stress needs more than a tick. Taking delayed copies of the command with arbitrary real coefficients implements any fixed finite list at the sampled port, up to the one-tick delay and the indicated gain. Scale the entire command down if required by the positivity bounds. All copies on a given line obey the same local transfer laws. For a spatial array the commands must be set ahead of time or sent causally. The receiver and readout are separate physical problems.

This is an exact map of the **source** under a particular averaging convention. Sampling a continuum retarded solution need not give the solution of the discrete field equation. The clocks, metric, grid, finite-size kernels and response law are inputs. A theory in which each cell is physically indivisible would need another realization.

## 5. Scope and tests

The reference has a static gravitational field. The difference calculation uses a linear field equation on the same background. For weak disturbances of a fixed small device this describes the test-source approximation. In a radiating gravity theory the source cannot supply positive energy to infinity and return the entire isolated system, including its energy supply, to exactly the same state without compensating inflow. Radiation reaction, gravity of the reference apparatus, switching costs, losses, fluctuations and the receiver require independent treatment. The balance above is exact for the stipulated mechanical stress and does not prove a lossless cycle in full gravity.

[Actuator.py](Actuator.py) checks the flux jumps and moments at 49 rational times by exact piecewise polynomial integration. It obtains the staggered stress by integrating the **streams and stores** against the kernels, then compares each of the six columns with the independent double differences in [Tides.py](Tides.py). It checks all 728 nonzero six-tick lists with entries in $`\{-1,0,1\}`$. Fourteen lose both moments. The last 25 angular comparisons use floating-point quadrature. [Transcript](Actuator.txt).

**Following the record through a cycle.** Compare the [real spin readouts](Observed.md), [reversible source](Stores.md), [autonomous clock](EchoClock.md), [tidal time threshold](Window.md) and [reserve test](Reserve.md). The measured data concern the control relation in silicon.
