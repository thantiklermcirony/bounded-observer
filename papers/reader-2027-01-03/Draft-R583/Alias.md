# Two different interiors give the same qubit channel at every delay

**Bounded Observer R583 · Exact counterexample and discrimination test**  
[Port observables](Edge.md) · [Work criterion](Contact.md) · [Calculation](aliascase.py) · [Results](aliascase.txt)

Suppose a laboratory can choose **any** input state of a qubit, let it evolve for **any** duration and do complete tomography on the output. Fresh hidden preparations are available every time. Even exact knowledge of this entire family of channels, the mean energy to load the qubit and the number of passive copies can leave the size and interactions of the hidden system ambiguous.

Here a three-level interior and a four-level interior match all those data. Every hidden level participates in the dynamics. Three consecutive transfers **on the same specimen** separate them. Twelve independent repetitions of that three-step test have over 99% power in the ideal example.

## 1. The family

The port has reference probabilities $(2/3,1/3)$. The $D$ hidden populations are $\lambda_k=2^{-k}/\sum_{i=0}^{D-1}2^{-i}$, $k=0,\ldots,D-1$, diagonal in the ladder basis. Write $\sigma$ for that hidden state. The joint reference is a faithful product. Use $\hbar=1$, a common delay $T>0$, frequency $W=\pi/T$ and any integer $m\ge1$.

For total excitation $`1\le j<D`$ order the basis as $|1,j-1\rangle,|0,j\rangle$. Choose $`0<u_j<1`$ and set

```math
 \frac{H_j}{W}=(mj-1)I+
 \begin{pmatrix}
 u_j & \sqrt{u_j(1-u_j)}\\
 \sqrt{u_j(1-u_j)} & 1-u_j
 \end{pmatrix}.
```

The bottom singleton has energy zero and the top singleton has energy $(mD-1)W$. For formulas put $u_0=u_D=0$. The reference has constant population within each block, decreasing as $2^{-j}$. It is stationary.

These systems are passive on $m$ copies even with full control. At total count $s$ their common energy interval is within $[ms-m,ms]W$, ordered across successive counts. At $m+1$ copies a port cycle can extract work. The raising operator $G=|1\rangle\langle0|\otimes I$ sees the gap $(m-1)W$ from vacuum to the low eigenstate of block one. The occupied projector $P=GG^\dagger$ sees both signs of $W$ within a mixed pair. Thus $G\otimes P^{\otimes m}$ has a nonzero component at $-W$ with population ratio $1/2$. Apply the [finite pulse argument](Contact.md). Both systems therefore have precisely the same passive depth even under joint port control.

The extra level cannot be a spectator. The off-diagonal block $\langle0|H|1\rangle$ is a weighted shift $S$ with every link nonzero. The port histories include $[H,G]$ by differentiation in finite dimension. Multiplying by the port-zero projector on the left gives $|0\rangle\langle0|\otimes S$. Port matrix units therefore provide $I\otimes S$ in the generated algebra. The kernel projection of $SS^\dagger$ is the bottom hidden projector, obtainable as a polynomial in $SS^\dagger$. Powers of $S$ and $S^\dagger$ on its two sides give all hidden matrix units. The full history algebra is the entire $2D$ by $2D$ matrix algebra.

## 2. The exact channel for one waiting interval

For an initial port state $\eta$ and fresh $\sigma$, define the output
$`\Phi_t(\eta)=\mathrm{tr}_{\rm hidden}(e^{-itH}(\eta\otimes\sigma)e^{itH})`$.
Set

$$
 L=\sum_{k=0}^{D-1}\lambda_k u_{k+1},\qquad
 J=\sum_{k=0}^{D-1}\lambda_k u_{k+1}^2,\qquad
 C=\sum_{k=0}^{D-1}\lambda_k u_k u_{k+1}.
$$

The probability of emptying a loaded port is $p(t)=4(L-J)\sin^2(Wt/2)$, from the pair transition amplitudes. Stationarity gives the reverse probability $p(t)/2$. Conservation of total count and the diagonal hidden state make the channel covariant under rotations of the port about its occupation axis. Thus population and coherence evolve separately. The full map is fixed by

```math
 \begin{aligned}
 [\Phi_t(\eta)]_{11}&=(1-p(t))\eta_{11}+\tfrac12 p(t)\eta_{00},\\
 [\Phi_t(\eta)]_{10}&=f(t)\eta_{10},\\
 f(t)&=e^{-imWt}
 \big[(1-\tfrac32L+C)e^{iWt}+(\tfrac32L-2C)+C e^{-iWt}\big].
 \end{aligned}
```

To check the last line, from hidden level $k$ the occupied input has upper eigenvalue weight $u_{k+1}$ and the empty input has lower eigenvalue weight $u_k$. Multiplying their same-hidden-level return amplitudes, conjugating the empty one, gives terms at $(m-1)W,mW,(m+1)W$. The highest has weight $u_k u_{k+1}$ and the lowest $(1-u_k)(1-u_{k+1})$. Sum with $\lambda_k$ and use $\sum_k\lambda_k u_k=L/2$. The same convention applies at the two singletons. The local mean energy increment is $\mu=i f'(0)=W(m-1+3L/2)$.

Equality of these formulas gives equality on every qubit matrix unit. Arbitrary independent reference systems entangled with the port, and joint readout with those references, cannot separate these one-interval channels either. An extra operation *during* the waiting interval is a different experiment.

## 3. A pair of exactly matching interiors

For **three levels** the weights are $(4,2,1)/7$ and the tilts are $(1/2,1/2)$. This gives $L=3/7$, $J=3/14$, $C=1/14$.

For **four levels** take $(8,4,2,1)/15$ and let the tilts be $(x,y,z)$. The three equalities needed for the same channel are

$$
 8x+4y+2z=45/7,\qquad
 8x^2+4y^2+2z^2=45/14,\qquad
 4xy+2yz=15/14 .
$$

Set $x=(45/7-4y-15/(14y))/4$ and $z=(15/(14y)-4x)/2$. The first and third equalities hold identically. Subtract the right side of the second from its left side. The residual at $y=0.32$ is $43553/3136000>0$ and at $0.33$ is $-256369/2964500<0$. The [rational checks](aliascase.py) also give opposite signs at $0.32118$ and $0.32119$. Choose a root in that smaller interval. There $x$ increases below $1/2$ and $z$ decreases above $1/2$, both strictly within $(0,1)$. A rounded solution is $(0.4519866073,0.3211812694,0.7639767462)$. Defining the tilts by the root gives exact equality.

Both models have

$$
 p(t)=\tfrac67\sin^2(Wt/2),\qquad
 f(t)=e^{-imWt}\left[\tfrac37 e^{iWt}+\tfrac12+\tfrac1{14}e^{-iWt}\right],
 \qquad \mu/W=m-5/14 .
$$

The total spans are $(3m-1)W$ and $(4m-1)W$. These one-interval measurements therefore do not even fix the total energy span. An independently established upper bound on hidden dimension would change what the measurements imply.

## 4. Keep the specimen and the answer changes

Begin each trial with a fresh hidden reference. Load the port with one, wait $T$, read it and keep the record. Repeat the load and wait twice more on **that same hidden system**. Score a hit only if all three readings say empty. A trial can stop at its first failure. Loading and readout have separate costs. This protocol is a discrimination test outside the unitary work cycles of section 1.

At each successful step the hidden level advances by one with squared amplitude $4u_j(1-u_j)$. Three successes have probability zero for the three-level model. For four levels the hidden system must have started at zero, so the probability is

```math
 P_3=\frac8{15}\prod_{v\in\{x,y,z\}}4v(1-v)
 \in(0.33236,0.33246).
```

The interval follows by monotonicity on the tighter rational bracket. With 12 independent trials the chance of at least one hit under the larger model exceeds $1-(1-0.33236)^{12}>0.992$. A single hit excludes the smaller model under the ideal assumptions. Silence can occur under either.

For a separate design suppose an **independent calibration** bounds the absolute change in the whole three-reading hit probability by 0.01 in either model and trials remain independent on a fixed device. Require at least three hits among 23 trials. The upper binomial tail at 0.01 is below 0.001525. The tail at the conservative alternative probability 0.32 exceeds 0.99046. An error bound per individual readout would need conversion to an error budget for the full sequence.

The [replay](aliascase.txt) uses exact rational tests for the signs and decision bounds. It checks the channel formula on all four matrix units, 81 signed times, four passive depths and two Hamiltonians at each depth. The algebra above supplies the all-time statement. These are constructed examples, with no hardware or experimental data.
