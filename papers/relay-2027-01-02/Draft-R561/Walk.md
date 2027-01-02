# Reading the short-wave operator by returning home

**R561 · A coherent interaction model · Written proof and partial Lean formalization**

[Matrix tests](coherent.py) · [Transcript](coherent.txt) · [Ring identities](ReturnSignal.lean) · [Lean report](ReturnSignal-log.txt)

The earlier model priced short waves through a matrix constructed from the doors. Can a reader inside that model ever measure it? With one specified local scattering rule, **the same matrix controls a return signal exactly**, even when the doors fail to commute. A coherent version of the cyclic reader also works on this walk. We do not assume the paths have been measured or that they have a classical probability distribution.

## 1. A local rule and its price

There are two blocks connected by $D$ ports. A signal reaching either block is scattered among its ports. Each trip from B to A through $i$ applies $Q_i$ to the signal. A trip in the opposite direction applies $Q_i^\dagger$. The reader can distinguish visits to its home side. We use the earlier matter representation $Q_i=U_i\otimes\bar U_i$. This is independent of the separate scalar phases of the $U_i$. A coherent controlled choice of direct fundamental gates would depend on those phases. Physically supplying the paired representation is an assumption.

Let $s=D^{-1/2}(1,\ldots,1)^T$ and $G=2ss^\dagger-I$. This is the Grover scattering matrix. An unmarked unitary scatterer on one amplitude per port commutes with every permutation. All its diagonal entries are equal and all its off-diagonal entries are equal. It therefore has one phase on $s$ and one on $s^\perp$. If scattering twice is scalar, those phases are equal or opposite. Excluding no mixing leaves $G$ up to a common phase. The extra condition is significant. Permutation symmetry alone allows a continuous family.

With $E x=s\otimes x$, $p=EE^\dagger$, $S=\mathrm{diag}(Q_1,\ldots,Q_D)$ and $p'=SpS^\dagger$, the round trip starting before the home scattering event is

$$
 C=S(G\otimes I)S^\dagger(G\otimes I)=(2p'-I)(2p-I).
$$

This is the two-step restriction of a time-homogeneous walk. From home apply the home scatterer and $S^\dagger$, then switch to B. From B apply its scatterer and $S$, then switch to home. The full one-event matrix is off diagonal in the two block labels, with these unitary off-diagonal blocks. No external program of route choices is used. We assume a discrete update law, initial preparation, identical port sets and a final read event. This does not derive physical time.

## 2. The exact identity

Write $X=E^\dagger S E=D^{-1}\sum_i Q_i$. Since $(2p-I)E=E$,

$$
 E^\dagger C E=2XX^\dagger-I=I-2W_A,\qquad W_A=I-XX^\dagger.
$$

The [earlier sign matrix](../Draft-R560/Spectrum.md) uses the diagonal block $3W_A-I$ at five doors. Starting at the other block gives $W_B=I-X^\dagger X$. This is an exact link between the proposed short-wave penalty and a return amplitude. A return **probability** alone can lose the sign. For the expectation of $C$ in $E x$, one can use interference with a known reference. For paired doors the normalized vector of the identity matrix, denoted $\Omega$, is fixed by every $Q_i$. Then $E\Omega$ is a reference fixed by $C$. Coherent preparation and comparison of this branch and the test branch are additional resources.

For every integer $n\ge0$,

$$
 E^\dagger C^n E=T_n(I-2W_A),
$$

where $T_n$ is the first-kind Chebyshev polynomial. Indeed $p(C+C^{-1})=2p(2p'-I)p$. Multiply by $C^{n+1}p$ and use $p^2=p$. The [Lean proof](ReturnSignal.lean) verifies the compressed initial step and recurrence in an arbitrary unital ring from just the two idempotent identities. The physical identification, extraction of $E$ and spectral interpretation are on paper.

For a singular value $\sigma$ of $X$, the two reflections have eigenangles $\pm 2\arccos\sigma$ on the associated nondegenerate plane. At degeneracy use the compressed recurrence, which also covers $\sigma=0,1$. In a commuting scalar sector put $z_i=e^{i\theta_i}$. The gauge expression from the [pair calculation](../Draft-R560/Crossover.md) obeys

$$
 K=D^2-\left|\sum_i z_i\right|^2=D^2\sin^2(\omega/2).
$$

This argument is an application of [Szegedy's product-of-reflections theorem](https://arxiv.org/abs/quant-ph/0401053) and related [spectral mapping for Grover walks](https://arxiv.org/abs/1401.0154). The spectral technique is established. The check here is the identification with the specific operator already in this project.

## 3. The reader rides the same walk

Take $Q_i=e^{i\epsilon H_i}$ with $H_i=Y_i\otimes I-I\otimes\bar Y_i$ for the relative links. A common site transformation has been removed by fixing the fifth link. In each meter branch put the [cyclic apparatus](Carrier.md) before and after the home-to-home walk $C$. This requires no path label. Unpreparing the previous probe, performing the shift and preparing the next probe are the same local gate at every home visit. The first preparation and final unpreparation are boundary conditions. All coherent routes in $C$ remain present.

For branch $a$, set $k_i=\langle\psi_a,H_i\psi_a\rangle$, $Z=\mathrm{diag}(e^{i\epsilon k_i})$ and

$$
 C_a^{\rm ideal}=ZGZ^\dagger G.
$$

The home amplitude now takes values in the port space. The corresponding compressed block of $C$ and $C_a^{\rm ideal}$ agree at zero and in first derivative. Both second derivatives in a unit interpolation parameter have norm at most $h^2$ with $`h=2\epsilon\max_i\|H_i\|`$, by the product rule on the outward and inward factors. The couplings from home to its complement and back have norm at most $h$ since $C(0)=I$. Applying the same energy argument to **vectors of port amplitudes** proves the same trace-distance bound for the joint meter and port after ignoring the probe and slot. No error estimate is multiplied by the number of possible routes.

For one branch use $\Omega$ with all $k_i=0$, and for the other a chosen $\psi$. Start in $s$ with a balanced meter. For $R$ cycles the ideal probability of seeing the minus outcome is

$$
 P_-=\frac{1-\cos(R\omega)}{2},\qquad
 \omega=2\arccos\left|D^{-1}\sum_i e^{i\epsilon k_i}\right|.
$$

This follows from the compressed recurrence applied to the two port reflections. The conditional meter interaction in general changes the walk. The bare response in section 2 and the probe-compressed response here are different experiments.

At $R\epsilon\to T$ and increasing slot count,

```math
 P_-\longrightarrow \sin^2\!\left(T\sqrt{D^{-1}\sum_i(k_i-\bar k)^2}\right).
```

The quadratic form follows from the symmetric port average. No spatial metric was used. It is a variance on the $D-1$ independent **phase differences**. This response does not choose five ports, infer the signature of spacetime or show a Lorentz-invariant propagation law.

## 4. Which variation did the probe miss?

There is a measurable leading difference between the two experiments. With $\bar H=D^{-1}\sum H_i$ and normalized $\psi$,

```math
 \lim_{\epsilon\to0}\frac{\langle\psi,W_A\psi\rangle}{\epsilon^2}
 =\frac1D\sum_i\langle\psi,(H_i-\bar H)^2\psi\rangle
 =\mathrm{Var}_i(k_i)+\frac1D\sum_i
 \|(I-|\psi\rangle\langle\psi|)(H_i-\bar H)\psi\|^2 .
```

The first equality follows by multiplying the two power series for $X$ and $X^\dagger$. The second splits each vector along the probe ray and its perpendicular. The missed part is nonnegative. Equality of the two sensitivities requires the probe to be a common eigenvector of all centered generators. If one generator is zero this is equivalent to a common eigenvector of all generators. For generic noncommuting fundamental generators in the paired representation, the invariant identity vector gives equality but no signal.

## 5. A test that can fail

[The reference implementation](coherent.py) tests 432 compressed powers across 24 noncommuting examples with 3 through 6 doors. It then uses five paired links from three-state generators and a two-branch reader. Taking $\psi=|0\rangle\otimes|\bar 2\rangle$ gives $k=(1,0,0,0,0)$ and standard deviation $0.4$. Choosing $T=\pi/0.8$ makes the limiting minus probability one.

At 1,024 returns the computed minus probability is **0.986243 with 32 slots**. With one slot it is 0.470206. Those are probabilities in a constructed finite circuit, obtained by direct state evolution. The [transcript](coherent.txt) retains every size tested.

Finally replace both local reflections by the permutation-symmetric unitary with phase $i$ on $s$ and one on its orthogonal space. At zero angle the round trip has separated phases $-1$ on $s$ and $+1$ elsewhere. For the scalar port test its first-order phase shift on $s$ vanishes by the commutator form of the derivative. The perturbed isolated eigenvector differs by $O(\epsilon)$, so starting at $s$ the probability of leaving that ray is $O(\epsilon^2)$ uniformly in the number of steps. The test compares this control with a reflection tuned for near-complete transfer. The unmarked control has essentially zero transfer at 1,024 returns. This example shows that symmetry alone cannot select the visible response.
