[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Network/Parity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# All the signs ride on one wave

[Guide](README.md) · [Baseline relay](Relay.md) · [Energy proof](Clock.md) · [Calculation](../../collection/Clock-Network/parity.py) · [Results](../../collection/Clock-Network/parity.txt)

The collector needs just the product of the signs. It can learn that product directly. The short protocol below keeps the primary quantum experiment unchanged. It uses the same independent scalar field, **one** receiving qubit and one memory. On the coarsest listed mesh the sufficient time falls from 1,778,112,070 to 200 units and the sufficient clock dimension falls by a factor exceeding $10^{43}$. Both are upper bounds in a particular construction.

## 1. Focus on a common event

Keep the sites, coding, pulse shapes, controls through time 6 and collector of [Relay](Relay.md). Write $k_0\le K$ for the actual site count. Let transmitter $j$ start at $128-D_j$, so even the earliest transmitter waits until time 10 and the latest finishes by time 122. Start the single collector pulse $B$ at 128. Define $A_j$ and $J_j=-i[A_j,B]$ with these new times. All carriers have the same speed. This alignment is a programmed assumption.

The temporal autocorrelation at lag $r-D_j$ is at least

```math
 \|f\|_2^2-\tfrac12(r-D_j)^2\|f'\|_2^2
 \ge3/8-\pi^2/256 ,
```

by integrating the derivative of the translated function. Since $r\le118.5$, this gives $J_j>1/4500$. The receiving pulse has a better bound than the instantaneous profile. Using $|\widehat u|\le1$, Parseval and Cauchy–Schwarz,

```math
 \|B\|^2\le\frac1{4\pi^2}\int_0^\infty k|\widehat f(k)|^2dk
 \le\frac{\|f\|_2\|f'\|_2}{4\pi}=\frac{\sqrt3}{64}.
```

Set $b=4$ and $a_j b J_j=\pi/2+e_j$, with $e_j=0$ for the intended gains. Allow fixed errors $|e_j|\le1/(4\sqrt K)$, independent of the settings, signs and masks. These give $a_j<2000$ for the quoted meshes. This tolerance concerns phase gains. It does not cover arbitrary temporal distortions or extra channels.

## 2. Exact parity identity

For each stored sign $\sigma_j$ independently prepare a fair sign $u_j$ in advance and give the collector their product $u=\prod u_j$. The masks are independent of the experiment. Use controlled amplitudes $\sigma_j u_j a_j$. Conditional on all signs and masks the source transformation is, up to a phase,
$$
 W\left(\sum_j \sigma_j u_j a_j A_j\right).
$$
The source pulses can overlap, and they need not commute. Their time-ordering commutators are numbers on the given labels. These phases cancel because the label memories are retained, and the only measured system after transmission is the collector. No source knows the other signs.

Start the collector qubit in $|+x\rangle$ and apply the two alternatives $I,W(b B)$. Correct the known self-phase at $[133,134]$. The upper right entry is

```math
 \frac{\eta_0}{2}\exp\!\left[-i\sum_j \sigma_j u_j(\pi/2+e_j)\right],
 \qquad \eta_0=\exp(-8\|B\|^2)>4/5 .
```

The bound uses $e^{-x}\ge1-x+x^2/2-x^3/6$ at $x=7/32$. Read the Pauli quadrature at angle $k_0\pi/2$ in the equatorial plane and multiply the sign by $u$. Each negative input subtracts $\pi$ from the nominal angle. The conditional mean is exactly
$$
 \eta_0\left(\prod_j\sigma_j\right)\cos\left(\sum_j\sigma_j u_j e_j\right).
$$
The independent masks give
$$
 \mathbb E[\text{result}\mid\sigma]=\eta\prod_j\sigma_j,\qquad
 \eta=\eta_0\prod_j\cos e_j
 \ge\eta_0(1-\tfrac12\sum_j e_j^2)>\frac{31}{40}.
$$
Without masks a small common error can accumulate coherently as $k_0 e$, changing the contrast with the actual sign string. Averaging makes the attenuation independent of the string. A single parity measurement writes the chosen result into the final bit at $[136,137]$ using the same involution rule as at the sites. Read anywhere in $[140,150]$. No qubit from either laboratory has to travel to the collector. The additional field itself is quantum, with only diagonal sign controls after the local measurements.

## 3. One finite Hamiltonian and its tests

Replace only the relay and final gate programs of [Clock](Clock.md). Start at $-50$. Take

```math
 T=200,\quad P=400,\quad U=2500N+4Km(2000)+100K ,
 \qquad d=PT(3+2TU)U\,10^6(1+U).
```

The same norm proof applies because each of the at most $K+1$ relay pulses has coefficient and slope bounded by $2m(2000)$, and there are fewer internal gates. Unlike the serial protocol this one does not need timelike commutation between different messages. It uses the stated source-to-collector commutator and the full Weyl product. The zero field at preparation, the hard primary event and the empty comparison windows near both endpoints are unchanged. Hence the clock loss still exceeds $0.016/\ell$ and the absolute probability error due to finite clocks is below $10^{-6}$. All energy bounds are for the reduced stationary Hamiltonian.

| Test | Sufficient decision under the stated error model |
|---|---|
| Entanglement | $p=1/2-\eta q/4$ before clock error. After it the alternative exceeds 0.510226 and the separable ceiling is 0.500001. Use threshold 0.505 in 110,000 independent trials. |
| Tensor or matched scalar at offset 3 | Use one for a positive product. Tensor below 0.462298, scalar above 0.574631 after the allowed errors. Threshold 0.518 in 1,000 independent trials. |
| Angular response | With the same attenuation for the two quadratures at a given geometry, division by the complex modulus removes it. The ideal modulus is above $(31/40)0.37$. Allow statistical error 0.00058 per signed mean plus $2\cdot10^{-6}$ clock error. The angle error is below 0.003 radians. A sufficient simultaneous rule uses 80 million independent trials for each of 416 settings. |

[The arithmetic](../../collection/Clock-Network/parity.txt) bounds each stated one-sided or combined statistical failure probability below $1/200$. It also enumerates every mask and sign string through seven sites. The general product formula follows from independent signs, without extrapolating that enumeration. This is a different device from the [passive scattering model](Reference.md). It requires additional prepared memories, a clock spectrum extending to very high energies and control of the material supports. None of these calculations is experimental data.
