# A rotating record and an oscillating common phase in the same field

**R47 · Conditional quantum construction**  
[Uniform bound](Bound.md) · [Expansion data](README.md) · [Numerical tests](virial.py) · [What the instruments read](../Scan/README.md)

The free stationary-shell example has the wrong expansion history if it supplies the whole homogeneous source. There is a way to keep the relative records and change the common expansion in the same reduced field. It requires a choice about the potential energy of one phase. The calculation below treats that phase quantum mechanically. It gives a bound on a proposed background and on its dispersion, without assuming that the oscillator commutes with itself at different volumes.

## 1. A specific change of assumptions

Begin with the [free reduction](../Background/Geometry.md). Use the flat torus, the expanding branch, log scale $\alpha=\log(a/a_0)$ and $V=V_0 e^{3\alpha}$. The $s$ relative angles are differences between the two determinant angles of each pair of $U(2)$ blocks in $U(4s)$. The full determinant angle $\phi$ is the sum of all block angles. It is unchanged by the relative motions.

Add a proper rest-energy density $`U_*(1-\cos\phi)`$ with $`U_*>0`$, and a cosmological constant $\Lambda$. The potential selects an absolute determinant reference. It breaks independent full left and right calibration, just as the [earlier proposal](../Background/Repair.md) required. It is not forced by the kinetic composition argument. The force is central, so it preserves the homogeneous block restriction classically. No spatial texture or external pressureless fluid is used here.

On Haar measure quantize after restriction. A unit velocity in the common central direction advances $\phi$ at rate $4s$. The sum direction is orthogonal to every difference direction. Thus on waves of the full determinant and relative characters,
$$
 -\Delta=16s\sum_{j=1}^s n_j^2+16s^2 p^2,
 \qquad p=-i\partial_\phi .
$$
Integer characters in these angles are single valued, and multiplication by $\cos\phi$ preserves their span. This selected sector need not exhaust the restricted quantum theory. Cross terms vanish because one block contributes with each sign. Equivalently, each block angle contributes $8s$ times the square of its own integer coefficient. A pair with coefficients $p+n_j,p-n_j$ gives $16s(p^2+n_j^2)$.

The classical squared expansion momentum is

```math
 \mathcal E^2=\frac{12K}{\kappa}(-\Delta)
       +24KV^2[2K\Lambda+U_*(1-\cos\phi)]
```

with the Laplacian standing for the quantized kinetic square. Choose $\kappa=192s^2K$ for the example, so $\Omega^2=192sK/\kappa=1/s$. Put $q=\sum n_j^2$, $`\mu=V\sqrt{\kappa U_*}/(4s)`$ and $`d=4K\Lambda/U_*`$. The reduced law is
$$
 i\partial_\alpha\Psi=R_q(\alpha)\Psi,\quad
 R_q=\sqrt{A_\mu+d\mu^2+q/s},\quad
 A_\mu=p^2+V_\mu,\quad V_\mu=2\mu^2(1-\cos\phi).
$$
Here $V_\mu$ is a multiplication operator and $V$ is physical volume. Work with $1\le q\le s$ as in the binary arrays. We solved for the expanding generator **before** quantization. Squaring the first-order equation produces an extra $iR_q'$ in $-\partial_\alpha^2\Psi$. The solution does not solve a naively ordered second-order equation without this term. Self-adjoint ordering, positive branch, reduction and the interpretation of instantaneous observables are inputs.

## 2. Why the same relative record survives

Write $Q$ for the relative load operator. Every allowed matched exchange preserves $Q$ and acts trivially on the common phase. Its effects commute with $R(\alpha)$ for every $\alpha$. Hence the exchange sign in [the two-array experiment](../Parity/README.md) is undisturbed even during rapid oscillations. This is exact, including for coherent superpositions of different $q$ and common-phase states. The common-phase evolution can depend on $q$. Within each interfering pair it is the same evolution on both components.

In the reduced model the simultaneous observable identity is

```math
 s\,[R(\alpha)^2-A_\mu-d\mu^2]=Q .
```

At a given volume the three terms admit joint spectral measurements. Comparing geometry and the common load can in principle restore the parity port and the squared phase test. Any term independent of $q$ cancels. A translation of the *full* instantaneous generator alone now has a distribution of frequencies. It need not give the unit visibility of the sharp free example. A finite change of $\alpha$ also entails time ordering. For continuous intervals this is a different operation from applying the instantaneous generator as an interferometric control.

This subtraction is a serious measurement demand. Access to $Q$ is already enough to count matter. A purported derivation using only the detector and no extra input would be circular. Resolving the difference to less than $1/(2s)$ can require precision many orders beyond the control of the mean expansion below. A [controlled reference comparison](../Meter/README.md) avoids direct subtraction at a cost in interaction strength. The reference coupling is still an assumption. The two signs alone do not imply an autonomous measuring apparatus.

## 3. Cosmological scales

Use the shared comoving ruler $r_d$ as unit length, light speed and $\hbar$ equal to one. Let $y=e^{-\alpha}$, $1\le y\le Y=10600$, $A_0=0.00080594$, $C=0.00034124$ and $\Lambda=3A_0$. These coefficients were chosen using the same late distance data in earlier work. They are not predictions of $K$ or of the matter law.

Choose an integer $P\ge10^{90}$, $r=10^{-54}$, and

```math
 12 K V_0\sqrt C=P,\qquad
 \mu_0=P/r,\qquad U_*=12 K C/r^2,\qquad
 \mu=\mu_0/y^3 .
```

The equalities are consistent with the definition of $\mu$ and the chosen $\kappa$. The fiducial physical torus volume can be chosen large enough to contain the tested distances. $P$ and $V_0$ are related and cannot then both be chosen independently of $K$. There is no need to change the empirical gravitational constant to set this dimensionless example.

Define $E=P^2$. Then $d\mu^2=(A_0/C)E/y^6$. The common phase starts today in the normalized state proportional to

```math
 e^{iP\phi}\cos^4\!\left(\frac{\pi\phi}{2\sigma}\right)
 {\bf1}_{|\phi|<\sigma},\qquad\sigma=10^{-64}.
```

It is extremely concentrated compared with typical angular units but broad compared with the inverse momentum. The data at the present volume are evolved backwards by the reduced unitary. Existence of this state at a later volume makes no prediction of its natural formation.

The [bound](Bound.md) gives $\langle A_\mu\rangle\simeq E/y^3$ and $\langle A_\mu^2\rangle\simeq E^2/y^6$ with explicit errors. The geometric estimator $H_{\rm red}=R/(12KV)$ therefore follows

```math
 H_*(y)=\sqrt{A_0+C y^3}.
```

The rms difference is below $`2\times10^{-7}H_*`$ uniformly over the interval. The same estimate holds for the mean by Cauchy–Schwarz. This is a bound at each slice. It does not supply joint classical trajectories at all times or prove that light propagation on the mean metric gives the observed distances. The [distance calculation](README.md) makes that last approximation explicit.

## 4. Energy and preparation costs

For small common oscillations the proper angular frequency is $`m=4s\sqrt{U_*/\kappa}=\sqrt C/r`$. In these units $m r_d\simeq1.847\times10^{52}$. The implied ratio to the inverse gravitational length is $m/\sqrt K=\sqrt C/(r\sqrt K)$ in ruler units. The high oscillation frequency controls the large separation of scales in the proof. It is not an inferred particle mass. The energy at the present volume in harmonic-oscillator units is of order $P r/2$, at least $5\times10^{35}$. A momentum packet of this size is a strong input.

**Why a single quantum would be problematic.** If an isolated oscillator at its first odd level supplied all this effective density, $3m/(2V_0)=6KC$ would require $m=4KCV_0$. At fixed large volume this ties the microscopic mass to the entire energy budget of the region. The packet calculation decouples the frequency from the chosen volume through a high occupation number. Neither a vacuum subtraction nor a particular quantum ground state is responsible for the dust term in this estimate.

The result concerns background scaling and a relative record on a truncated space. It supplies no baryon plasma, perturbation power spectrum, spatial clustering, standard particle content, detector locality or fundamental calibration of the potential. Changing the matter law or quantization can change the conclusion.
