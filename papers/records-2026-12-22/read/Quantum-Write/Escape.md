[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Write/Escape.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A quantum gate cannot simply be declared off

[Guide](README.md) · [Propagation through the writer](Write.md) · [Reading the result](Decision.md) · [Bounds](../../collection/Quantum-Write/escape.py)

The classical clock eventually leaves both interaction intervals. The quantum clock has tails on every slice. Replacing the Hamiltonian by its free part at the nominal end of the experiment therefore requires an argument. Here is one that is uniform over **all** later times in the joint limit. It uses the full dynamics of the regulated matter model without declaring that a quantum switch closes sharply.

## 1. Claim and comparison

Use (1) of [Write](Write.md), $b=\pi/N$, $T=101600$, $S=\log T$ and $u=s-S\ge0$. Take $b\to0$, $\eta/b^2\to0$. Let $\Psi_B$ be the actual state at $S$ of either launch, $U$ the actual full propagator from $S$ and $U_f$ the propagator with the target metric set to the identity, **including the continuing expansion**. Then

```math
 \boxed{\displaystyle
 \sup_{u\ge0}\|(U(S+u,S)-U_f(S+u,S))\Psi_B\|\ \longrightarrow\ 0.} \tag{1}
```

We compare at each mesh in the same Hilbert space. This does not say that every fixed finite-action incoming state scatters freely. It does not exchange a finite-time approximation with an infinite-time limit. An estimate uniform in the upper endpoint is needed and is proved below.

Only the clock $C=10^6\chi$ decides whether the coefficients reduce to the identity. Write

```math
 C_*=10^6(\log(100000)+0.014).
```

The target is exactly Euclidean for $`C\ge C_*`$. If all nodes are above $`C_*`$ so are the midpoint coefficients. On test wavefunctions supported strictly there, the full and free Hamiltonians agree, including the ordering terms. We will compare with a cut-off free solution kept strictly in this region. Its residual involves only derivatives of a cutoff under the free Hamiltonian. We keep the argument here that uses a one-sided lower bound on the clock. [The bit proof](Bit.md) uses a two-sided moving interval and also controls the output.

Let bars denote arithmetic averages over sites and use the cell norm of Write. At $S$ the sampled classical clock has

```math
 \bar C^c-C_*>1800,\quad \bar p_C^c>997000,\quad
 |p_{C,i}^c-10^6|\le2440,\quad |(D_b C^c)_i|\le0.024 .
```

These follow from [Lift §§5–6](../Local-Record/Lift.md), including its lower bound on $\chi(T)$. Here $p_C=C_s$ after the classical gate. In particular the combined norm of the nonconstant classical momentum and $T D_b C^c$ is below 7000. Mean values of a free clock advance as $\bar C^c+u\bar p_C^c$.

## 2. A high-probability family of initial clock states

Take real orthonormal eigenvectors of the reflecting difference Laplacian in the cell inner product. Its nonzero spatial frequencies are

```math
 \omega_j=2b^{-1}\sin(j\pi/(2N)),\qquad 1\le j<N .
```

The uniform eigenvector is $1/\sqrt\pi$. In these normal coordinates each pair has commutator $i\eta$. At $S$ translate the clock coordinates and momenta by their sampled classical centres and define the positive auxiliary oscillator energy
$$
 J=\tfrac12\big[(\delta p_0)^2+1000^2(\delta C_0)^2\big]
  +\tfrac12\sum_{j=1}^{N-1}\big[(\delta p_j)^2+T^2\omega_j^2(\delta C_j)^2\big].
$$
The uniform oscillator here only specifies a spectral cutoff on the initial state. It is never a restoring force in the physical model. By (7) of Write, $\langle J\rangle\to0$. Project the state onto $`J\le E_*=5\cdot10^9`$ and call the resulting, possibly unnormalized vector $\psi$. The discarded norm is at most $`\sqrt{\langle J\rangle/E_*}=o(1)`$. No projection is performed in the experiment. Unitarity bounds its cost in (1) by twice this norm. Entanglement with the other three fields is allowed.

A product of $m$ linear clock deviations now has a simple bound. Each application increases the original spectral support by at most $\eta\Omega_{\max}$ with $\Omega_{\max}=\max(1000,2T/b)$, since the deviations are linear combinations of single oscillator creators and annihilators. Free Heisenberg evolution preserves linearity. Use
$$
 m=\lceil16\log(1/(b\eta))\rceil .
$$
For sufficiently small $b$ we have $`(m+4)\eta\Omega_{\max}\le E_*`$. Indeed $(\eta/b)\log(1/(b\eta))\to0$ for $\eta\le b^2$. At each step of any product of at most $m+4$ deviations the root of twice the auxiliary energy bound is at most $`\sqrt{4E_*}<142000`$. All bounds below on such factors are operator bounds **on the enlarged input shell**. Spectral projection onto the shell is applied only once, before evolution. No factor of an unbounded operator acting after a tail projection is inferred from a low tail probability alone.

## 3. Clock profiles under the free evolution

Put $\psi_u=U_f(S+u,S)\psi$. For a nonconstant mode $y$ of the clock, $y_{ss}+t^2\omega_j^2 y=0$, $t=Te^u$. In ordinary area time $`v=\sqrt t\,y`$ obeys $v_{tt}+(\omega_j^2+1/(4t^2))v=0$ and its oscillator energy is nonincreasing. Since $\omega_j\ge2/\pi$,
$$
 \left(\sum_{j>0} |p_j(u)|^2+t^2\omega_j^2 |y_j(u)|^2\right)^{1/2}
 \le 2e^{u/2}
 \left(\sum_{j>0}|p_j(0)|^2+T^2\omega_j^2|y_j(0)|^2\right)^{1/2} .
$$
Both terms in each sum run over $j>0$. To check the factor, pass from $(p_j,t\omega_j y_j)$ to $\sqrt t(v_t,\omega_j v)$ by adding $y_j/2$ in the first entry. The extra energy term gives a third entry $y_j/2$. The two conversions cost at most $`(1+\sqrt2\,\pi/(4T))(1+\pi/(4T))<2`$. This works for vectors in Hilbert space too, by the same sum of squares. It applies separately to classical centres and deviations. At a node $`|f_i-\bar f|\le\sqrt\pi\|D_b f\|_b`$ by summing differences. Thus on the enlarged shell, with the classical centre included,

```math
 \begin{aligned}
 \|(C_i-\bar C)(u)\|_{\rm shell}&\le 6 e^{-u/2},\\
 \|(p_i-\bar p)(u)\|_{\rm shell}&\le 300000\,b^{-1/2} e^{u/2},\\
 \|\bar C(u)-\bar C^c-u\bar p_C^c\|_{\rm shell}&\le81000(0.001+u).
 \end{aligned} \tag{2}
```

The $p_i$ in this paper refer to the clock momentum density. The last line follows from the free uniform evolution and the auxiliary frequency 1000. A scalar centre does not enlarge the spectral support.

Write $D(u)=400(1+u)^{3/4}$. Call the interval $`C_*+2D\le\bar C\le C_*+3D`$ the mean transition. On $`\bar C\le C_*+3D`$ the distance of $\bar C$ from the evolved mean centre exceeds $600+996000u$, using concavity. Equation (2) then gives the following norm bounds by raising the corresponding multiplication operators to the $`m`$th power:

```math
 \begin{aligned}
 \|{\bf1}_{\bar C\le C_*+3D}\psi_u\| &\le 4^{-m},\\
 \|{\bf1}_{|C_i-\bar C|\ge D/2}\psi_u\| &\le e^{-mu/2}4^{-m}.
 \end{aligned} \tag{3}
```

Both follow with room to spare. The second bound holds also with $(p_i-\bar p)\psi_u$ in place of $\psi_u$ and the extra multiplier $300000 b^{-1/2}e^{u/2}$. Apply the momentum first, then the $m$ powers. This ordering is essential. The first bound similarly applies to $`\bar p\,\psi_u`$ with a fixed multiplier, and to the transported initial uniform position deviation acting on $\psi_u$ in place of $\psi_u$, again with a fixed multiplier.

## 4. An integrable residual, including the uniform coordinate

Choose smooth functions taking values in $[0,1]$. Let $\alpha$ be zero up to 2 and one from 3 onwards. Let $\beta$ be zero up to $-1$ and one from $-1/2$ onwards. Multiply the free solution by

```math
 J_u^{\rm cut}=\alpha\big((\bar C-C_*)/D\big)
           \prod_i\beta\big((C_i-\bar C)/D\big).
```

This cutoff is an analytic comparison only. It never drives a physical degree of freedom. On its support every $`C_i\ge C_*+D`$. The difference between the cutoff vector and $\psi_u$ is at most $(N+1)4^{-m}$ by (3). Upon applying the full Schrödinger equation to the cutoff vector, divide the defect by $\eta$. Only $\partial_u J_u^{\rm cut}$ and the commutator with the free clock kinetic term contribute. The spatial potentials are multiplication operators, and all coefficients on the support are free. For any real multiplier $j$ the commutator after division by $\eta$ has terms, up to unit phases,
$$
 \sum_i(\partial_{C_i}j)p_i,\qquad
 \frac{\eta}{2b}\sum_i\partial_{C_i}^2j .
$$
The first derivatives of the mean factor and relative product are orthogonal as vectors in site space. There is no mixed second derivative in the Laplacian. Each factor depending on $C_i-\bar C$ brings $(p_i-\bar p)/D$ in the first term, and the mean factor brings $\bar p/D$.

**Relative coordinates.** A differentiated relative factor is supported in the second tail of (3). Its time derivative is bounded by a constant times $1/(1+u)$, doing the differentiation at fixed configuration. The summed Laplacian is bounded by a constant times $N^2/D^2$ times indicators of differentiated factors, using $|\nabla(C_i-\bar C)|\le1$. Using the ordered momentum bound of §3, the integral over $0\le u<\infty$ of the relative contributions in norm is at most

```math
 C_1\,4^{-m}\big(N+N b^{-1/2}+\eta N^2/b\big)
```

for $m\ge3$. Here and below the constants are independent of $b,\eta$ and the upper endpoint. The growing momentum is offset by the decreasing amplitude of the nonconstant clock field.

**Mean coordinate.** On $0\le u\le1$ the mean contributions are $O((1+\eta)4^{-m})$ by (3). For $u\ge1$ write $I_u$ for the mean transition. The Laplacian of the mean factor brings $\eta/(2\pi D^2)$ times a bounded derivative, integrable even without the tail bound. The explicit time derivative costs $`O(\|{\bf1}_{I_u}\psi_u\|/u)`$. For the gradient commutator use the exact free identity

```math
 \bar p\,\psi_u
 =\frac{\bar C-\bar C^c}{u}\psi_u-
 \frac1u U_f(S+u,S)(\bar C-\bar C^c)\psi .
```

On $I_u$ the first coefficient is bounded by a constant times $D/u$, because $`\bar C^c-C_*`$ is bounded independently of the mesh. The second vector after restriction to the transition has norm $O(4^{-m}/u)$ by the last observation in §3. Thus it remains to control

```math
 \int_1^\infty \|{\bf1}_{I_u}\psi_u\|\,du/u .
```

The bound constant in time in (3) alone would fail. In the normalized uniform coordinate $`\sqrt\pi\,\bar C`$ the free Schrödinger kernel has absolute value $(2\pi\eta u)^{-1/2}$ by Fourier transformation. Regarding the other variables as one Hilbert-space-valued coefficient, the initial $L^1$ norm in this coordinate is bounded independently of the mesh by Cauchy–Schwarz with weight $1+|\sqrt\pi(\bar C-\bar C^c)|^2$ and the auxiliary energy cutoff. The rest evolves unitarily and independently. Integrating the resulting uniform density bound over the transition gives

```math
 \|{\bf1}_{I_u}\psi_u\|\le
       \min\{4^{-m}, C_2\eta^{-1/2}u^{-1/8}\}.
```

Splitting the integral where the two bounds meet gives $O(4^{-m}(1+m+|\log\eta|))$. This is why the transition widens *sublinearly*. It stays behind the escaping clock, its second derivative is integrable, and the probability amplitude in it eventually decays.

All these estimates apply first to the clock oscillator shell tensored with a finite span of Schwartz vectors of the other variables. This is a dense class within the projected shell. The estimates use only the clock variables and the norm of the other state, so they pass by density within the shell to arbitrary entangled inputs. The commutator is formed before taking the tail norm. In particular no bound on the full interaction acting on an unprojected far tail is needed.

## 5. Uniform comparison

Integrate the residual against the actual unitary propagator and bound the initial and final cutoff errors by (3). With constants as above, the right side of (1) before taking the limit is bounded by

```math
 2\sqrt{\langle J\rangle/E_*}+
 C_3\,4^{-m}\big(1+m+|\log\eta|+N+Nb^{-1/2}+\eta N^2/b\big) .
```

This tends to zero under the stated joint scaling. The comparison holds in state norm. In particular probabilities of **all bounded terminal effects** differ by $o(1)$ uniformly in delay. Unbounded stress expectations over unlimited time do not follow from norm convergence. The result does not give a single joint outcome law for incompatible measurements made repeatedly.

The content used in [Decision](Decision.md) is precisely the uniform comparison (1).
