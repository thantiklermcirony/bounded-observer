# What does 99.981% agreement test?

**R566 · Independent audit of the third reader's boost calculation**  
[Independent calculation](boost.py) · [Transcript](boost.txt) · [A different dynamical control](../Draft-R565/Transfer.md)

All four checks in the supplied script reproduced, including its reported numbers. Its Python source had SHA-256 35316d3043d98f0e61f900193d83322c7376f572d0fd866d9004ef0899418bba. The source and rerun are retained separately in the private working folder. The accompanying independent implementation uses the permutation identity $`h_i=\mathrm{SWAP}_{i,i+1}/2-I/4`$ and the singular values of the ground-state amplitude matrix.

The result is useful. A finite reduced state of the uniform antiferromagnetic chain is very close to the thermal state of a particular candidate modular Hamiltonian. Three controls distinguish this observation from a dynamical boost test.

## 1. The model and a gapped control

Use an open chain of $N$ spin halves and bonds indexed from zero. Let $J_i=1+\delta(-1)^i$, $H=\sum_i J_i h_i$, $h_i=\boldsymbol\sigma_i\cdot\boldsymbol\sigma_{i+1}/4$. Take the ground state's left half $\rho$, of length $L=N/2$. Compare to $\sigma=\exp(-K)/\mathrm{Tr}\exp(-K)$ with

$$
K=4\sum_{i=0}^{L-2} c_i \frac{N}{\pi}\sin\frac{\pi(L-1-i)}{N}\ h_i .
$$

The trial uses a finite-interval chord profile and coefficient 4 from the supplied uniform-chain velocity $\pi/2$. The open path, exchange sign, coupling scale and equal couplings at $\delta=0$ are physical choices. Invariance under collective spin rotations permits any bond couplings. Nearest-neighbor two-spin rotation invariance fixes the operator form up to scale and a scalar shift on each bond, by splitting into singlet and triplet.

For $\delta=0$, squared Uhlmann fidelity $`F=\|\sqrt\sigma\sqrt\rho\|_1^2`$ grows from 0.999502422 at six sites to 0.999806408 at twelve and 0.999862289 at sixteen in this test. The finite trend is encouraging. The original dimer comparison retained $c_i=1$ even after changing $J_i$. Repeat at $N=10$ using both that prescription and $c_i=J_i$, keeping 4 fixed as a stress test.

| $\delta$ | Uniform operator | Coupling-weighted operator |
| ---: | ---: | ---: |
| $-0.9$ | 0.368365088 | 0.999098267 |
| 0 | 0.999736718 | 0.999736718 |
| $+0.9$ | 0.817129839 | 0.999997460 |
| $+1$ | 0.805560868 | 0.999999052 |

At $+0.9$ the weak bonds are still present. At $+1$ they vanish. In the latter case the vacuum is a product of five independent singlets with gap 2. Its left half contains two intact singlets and a maximally mixed spin. With $w_d=(10/\pi)\sin(\pi d/10)$ the squared fidelity is exactly

```math
F=\prod_{d\in\{4,2\}}\big(1+3e^{-8w_d}\big)^{-1}.
```

Each intact pair contributes its thermal singlet probability with three triplets above it, and the last spin matches exactly. Propagation between distinct dimers is zero at every time. This high score with a known silent control is a direct failure of state fidelity as a sufficient diagnostic of boost dynamics. The coefficient 4 on isolated dimers is deliberately a trial value, with no spinon interpretation. Conversely a bad match to a uniform chord cannot establish absence of relativistic wedge modular flow. The latter property is known even for [classes of massive relativistic theories](https://arxiv.org/abs/hep-th/0101227). For the lattice approximation see [Giudici et al.](https://arxiv.org/abs/1807.01322).

## 2. A two-site probe of the generator

At $N=12,\delta=0$, compare $K_\rho=-\log\rho$ with the chord $K$. Additive constants are irrelevant. In the six-site half, swap the central sites 2 and 3 by $W$. At dimensionless modular time $s$ measure their singlet projector $P=(I-W)/2$. Both interventions commute with collective rotations. Calculate

$$
p_B(s)=\mathrm{Tr}\big[P e^{-isB} W\rho W^\dagger e^{isB}\big].
$$

| $s$ | $B=K_\rho$ | $B=K$ |
| ---: | ---: | ---: |
| 0 | 0.823609 | 0.823609 |
| 1 | 0.583902 | 0.668530 |
| 3 | 0.646649 | 0.686316 |
| 5 | 0.669708 | 0.726582 |
| 9 | 0.789070 | 0.181185 |

A probability difference above **0.60** is possible despite the excellent static fidelity. The intervention can populate initially unlikely sectors, and errors in modular frequencies accumulate. To check sensitivity to the smallest weights, compute the Schmidt singular values directly. At time nine discard all singular values below $10^{-7}$. The omitted post-swap mass $b$ is below 0.0011, the retained contribution is 0.789738, and the unknown remainder changes it by at most $b+2\sqrt b$ by Cauchy–Schwarz. This still puts the first answer above 0.72. Two eigensolver starts agree. These are numerical tests. The times and observable are illustrative, selected during exploration. Modular time is distinct from chain evolution under $H$. A strong local swap probes more than the infrared sector.

There is also an exact warning. For fixed $s>0$ compare diagonal states $(1-2a,a,a)$ and $(1-a-ab,a,ab)$ with $b=e^{-\pi/s}$ and $`0<a<1/3`$. Their fidelity tends to one as $a\to0$. Apply the same unitary to the first state taking its dominant vector to the equal superposition of the last two basis states. The two candidate modular evolutions at time $s$ give relative phases zero and $\pi$ there. Testing the equal superposition yields probabilities $1-2a$ and $a$. Static fidelity alone supplies no uniform guarantee of post-intervention agreement.

## 3. Why four arrival times cannot identify a speed

The original code uses the full Hilbert-space normalized Frobenius norm $`C_r(t)=2^{-N/2}\|[e^{itH}h_0e^{-itH},h_r]\|_F`$. This weights the full spectrum. At uniform coupling, for $1\le r\le N-2$,

```math
C_r(t)=\frac{\sqrt3}{4\,2^{r/2}}\frac{|t|^{r-1}}{(r-1)!}+O(|t|^r).
```

Indeed the first $r-2$ positive orders cannot reach site $r$. At order $r-1$ the only sequence is consecutive outward commutation with $h_1,\dots,h_{r-1}$, followed by the readout commutator with $h_r$. For $r=1$ the two measured bonds already overlap. Each commutation has two nonzero choices of Pauli direction on the new bond and multiplies coefficient magnitude by $1/2$. Starting with three strings of coefficient $1/4$ gives $3\cdot2^r$ final strings. They are distinct because the Pauli axis at the first site and each successive changed axis determine the next chosen axis. Their normalized trace orthogonality gives the stated norm. Thus crossings approach zero at each fixed distance as the threshold decreases. An inverse fitted time slope on finitely many distances can grow without bound.

Using exactly eight spins, the same four bond displacements and grid spacing 0.025 gives reciprocal slopes 7.692 at threshold 0.001, 1.932 at 0.05 and 1.460 at 0.10. The middle value is roughly 23% above $\pi/2$. It passes the script's broad interval from 1 to 2.5. This does not measure a Lieb–Robinson bound or verify equality of velocities.

**A more discriminating test.** Fix an independently measured low-energy velocity, a family of smooth low-momentum interventions and a modular time range before comparing sizes. Test convergence of their modular responses, including evolution of observables near and far from a cut, and check the corresponding physical propagation separately with growing distances and multiple thresholds. A successful chain test would still require a derivation of the tensor chain, its couplings, higher-dimensional locality and gravitational equilibrium in the observer model.
