# A stored bit after the local wave

**R53 · Analytic bound on disturbing the readout**  
[Quantum model](../Field/Quantum.md) · [Nearby signal](README.md) · [Rational checks](meter.py) · [Transcript](meter.txt)

The nearby phase experiment has a coherent receiver. Can a second register read it while sourcing the very field being tested? In the specified quadratic dynamics we can bound the cost of this last step. The probability of writing a 1 differs from the ideal negative-$`Y`$ probability by less than **0.00000044** for each sender sign. This bound is analytic. The nearby probability contrast to which it applies is numerical.

## 1. Put the reader in the Hamiltonian

Use the broad coherent receiver and the narrower fixed-sign sender of the [visibility calculation](README.md), with nominal $\eta=10^{-7}$ and $\mathcal A=2\pi/(\eta^2 m)$. Their two signs act as controls in the pulse $`1<z<2`$. No sign is read out of the field. A two-state memory starts in $|0\rangle$. When $`2<z<3`$ add a new matter perturbation
$$
 R_C=\frac{\pi}{\mathcal A}h^2 q(z-2) S_A P,\qquad
 q(s)=140s^3(1-s)^3,\qquad
 P=\frac{I-Y_A}2\otimes\frac{I-X_M}2 .
$$
Here $S_A$ is the same broad profile with spatial mean one. Use zero outside this interval. The supports in time do not overlap. The prescribed profile couples coherently to the whole register. This is still an assumption about a spatially extended device. There is no instantaneous exchange between sender and receiver in the Hamiltonian.

The first-order matter energy integrates to $\mathcal A\int v\langle R_C\rangle dt=\pi P$, since $dz=vh^2dt$. The ideal unitary $I-2P$ would write a 1 exactly in the negative-$`Y`$ subspace. Include the extra contact and field drive from the [same quantum model](../Field/Quantum.md).
The actual interaction-picture unitary is

```math
 I-P-P\,e^{i\theta}D(\beta),
```

where $\theta$ is the remaining scalar phase and $\beta$ a displacement. The control is idle for all $z\ge3$. Its stored output probability no longer changes.

## 2. A bound that includes all modes

For a profile $S(x)$ in the same torus convention put
$$
 D_S=\left(\langle |S'|^2\rangle\langle|S''|^2\rangle\right)^{1/4}.
$$
In an orthonormal real harmonic basis, Cauchy–Schwarz and Parseval give $\sum_{k>0} k^3 S_k^2\le D_S^2$, summing both polarities of each frequency. The two polynomial windows give $D_{\rm broad}<181$ and $D_{\rm narrow}<185000$ by [exact integration](meter.py).

For $F=u(t) S$, the magnitude of the force in mode $k$ is $2\mathcal A v a^2 k^2 |u S_k|$. Multiply by the vacuum coordinate amplitude $|g_k|/\sqrt{4\mathcal A C_0 k}$ from [the visibility proof](README.md). The bounds $|g_k|\le1$ and $C_0>1$ apply from the beginning of the signal through the end of the read. Consequently the displacement path length is bounded by

```math
 \int\|\dot\alpha\|dt\ \le\ \sqrt{\mathcal A}\,D_S\int v a^2|u|\,dt .
```

With $F_0=(v+2)f/24$ one has $v a^2 F_0dt=W(v) f dz$ where
$$
 W(v)=\frac{v^{4/3}}{12(v+2)^2}\le W(4)<59/4000.
$$
A signal uses $u=\eta F_0$. Since $\sqrt{\mathcal A}\eta<17$ and $\int|f|=1/8$, each branch of the incoming state has coherent amplitude

```math
 \|\gamma\|\le 17(181+185000)\sup W/8<6000 .
```

This deliberately loose bound holds for either sign of both systems and reduced receiver couplings between zero and one. The control has $u=\pi(v+2)q/(12\mathcal A)$. Its displacement path has length at most

```math
 B=\frac{2\pi\sup W}{\sqrt{\mathcal A}}181<1.1\times10^{-7},\qquad \|\beta\|\le B .
```

The ordered Weyl product contributes absolute phase at most $B^2/2$ by integrating over an ordered pair of times. The explicit quadratic contact on the range of $P$ contributes at most
$$
 \frac{\pi^2}{4\mathcal A}\int q^2\left[\langle S_A^2\rangle+
 \frac{a^2}{K^2}\langle |S_A'|^2\rangle\right]dz .
$$
As $1\le v<7$, $a^2/K^2<2$, $\int q^2<3$. The sum of these bounds gives $|\theta|<2\times10^{-12}$. The contact calculation retains the spatial mean of the source.

## 3. How the error enters a stored probability

For any incoming coherent branch,

```math
 \|(e^{i\theta}D(\beta)-I)|\gamma\rangle\|
 \le |\theta|+2B\|\gamma\|+B .
```

Conjugate by $D(\gamma)$ and use the Weyl product law together with the distance of $D(\beta)|0\rangle$ from vacuum, $`\sqrt{2-2e^{-\|\beta\|^2/2}}\le B`$. Before the control the component $\psi_-$ projected onto negative $Y_A$ is an unnormalized sum of two coherent branches. Each coefficient has modulus $1/2$. The same norm bound therefore holds on $\psi_-$.

The positive-$`Y_A`$ part cannot write a 1. On the negative part the amplitude for a 1 is $(I+e^{i\theta}D(\beta))\psi_-/2$. Thus

```math
 0\le P_{\rm ideal}(1)-P_{\rm stored}(1)
 =\tfrac14\|(I-e^{i\theta}D(\beta))\psi_-\|^2
 <4.4\times10^{-7}.
```

Both losses have the same sign, so the change in binary contrast is bounded by this same amount. This controls only the extra cost of the final read. It leaves the much larger visibility loss of the original interaction intact.

The proof treats the register as initially available, the field in the specified Gaussian state and the scalar theory at quadratic order. It neglects nonlinear gravitation and other possible modes of the material. A locally manufactured coherent profile, a clock coupled to a finite patch and a reset procedure have yet to be supplied.
