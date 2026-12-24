[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R105/Material/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Can fields supply the two pulses and the writing gate?

[R105](../README.md) · [Unmodulated fields](../Fields/README.md) · [Finite quantum model](../Clock/README.md) · [Calculation](../../../../papers/observation-2026-12-24/Inside-R105/Material/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R105/Material/results.txt)

**One way to realize the classical source terms.** This section joins two calculations. In Fields the light and rest energy are continuously present. Clock requires controlled changes of those energies, followed by a memory interaction. An extra interaction with the gradient of the scalar clock gives a local classical action with these terms on the Einstein side. It changes signal speeds. That is a physical cost.

## 1. Specify the matter

Work with signature $(-,+,+,+)$ and $6\pi G_{\rm N}=1$. Keep the Einstein action and use scalar Lagrangian $-(\partial s)^2/4$, so the homogeneous kinetic energy is $P_{\rm kin}^2/V$ with $P_{\rm kin}=V\dot s/2$ in proper time. Work where the scalar derivative is future increasing and timelike. Set

```math
n_\mu=-\partial_\mu s/\sqrt{-g^{\alpha\beta}\partial_\alpha s\,\partial_\beta s}.
```

Use a unit complex internal vector $z$ of dimension 16 carried by the [dust current](../Fields/README.md) $J^\mu$. Its components label two binary probes and two binary records. Here it is a **classical** internal phase space. For the positive pulse matrices $F_1,F_{2/3}$ and copy matrix $R$ of Clock, put
$$
\lambda_a(s,z)=(1+z^\dagger F_a(s) z)/\Lambda,\quad \Lambda=1024.
$$
The profiles are periodic in $s$. Their bounds give $1/1024\le\lambda_a<0.59$ for all admissible controls. Choose the internal part of the matter action to be

```math
\begin{aligned}
S_{\rm mat}&=\int d^4x\,J^\mu\left[\partial_\mu\alpha+R_m\partial_\mu Q_m
+\frac{i}{2}(z^\dagger\partial_\mu z-\partial_\mu z^\dagger z)
-z^\dagger R(s) z\,\partial_\mu s\right]\\
&\quad-\int d^4x\,|J|\lambda_1(s,z)\frac{R_m^2+m^2 Q_m^2}{2} .
\end{aligned}
```

Use variations on the unit sphere, equivalently include a multiplier imposing $z^\dagger z=1$ with the ordinary volume measure. A local phase change of $z$ can be absorbed in $\alpha$. The norm is $|J|=\sqrt{-g_{\mu\nu}J^\mu J^\nu}$. The current density is conserved. In the homogeneous patch set $J^0=1,J^i=0$ on a unit torus. The temporal current equation fixes $\dot\alpha$ and the spatial equations vanish. The quadratures rotate at $\lambda_1 m$. Their action $N=(R_m^2+m^2Q_m^2)/(2m)$ is constant even during switching. The current derivative terms contribute no direct metric stress.

Give each of the three Abelian fields in Fields the ordinary Maxwell action with **one common modified metric**
$$
\widetilde g_{\mu\nu}=g_{\mu\nu}+(1-\lambda_{2/3}^2)n_\mu n_\nu .
$$
This metric is Lorentzian. On slices of constant $s$ the lapse is multiplied by $\lambda_{2/3}$, with the same shift and spatial metric. In a homogeneous solution the three fields have Maxwell conformal time increment $\lambda_{2/3} d\tau/a_{\rm space}$ with $a_{\rm space}=V^{1/3}$. Their characteristic speed at fixed scalar and selector is $\lambda_{2/3}$ relative to the Einstein metric. This is an extra material law. It does not follow from observer boundedness.

## 2. Check the full classical equations on the chosen sector

Use the balanced waves and uniform field of Fields in the modified conformal time. The same phase cancellation and pressure balance hold point by point. At fixed scalar slicing the Maxwell Hamiltonian constraint is multiplied by $\lambda_{2/3}$ because the lapse enters linearly. The spatial momentum is unchanged and sums to zero. The scale stress at fixed $s,z$ acquires the same multiplier. Thus the energy and pressure seen by the Einstein equations are
$$
\rho_{\rm light}=\lambda_{2/3} kJ_{\rm rad}/V^{4/3},\qquad
p_{\rm light}=\rho_{\rm light}/3.
$$
Here $kJ_{\rm rad}$ is the total conserved conformal energy of the balanced Maxwell modes. Variation of the normalized normal $n$ at fixed metric is orthogonal to $n$. In the metric variation of the Maxwell action induced by changing $n$, this variation contracts with the **summed energy flux**, which vanishes. The explicit scalar and selector dependence of $\lambda_{2/3}$ contributes a source proportional to the conformal energy density. That density is homogeneous, so it drives no inhomogeneous selector or scalar equation. The dust gives $\rho_{\rm rest}=\lambda_1 mN/V$ and zero pressure. These checks matter because imposing homogeneity directly in an action could otherwise hide a missing equation.

Fix $mN=\Lambda$ and $kJ_{\rm rad}=\Lambda p_0^{1/3}$. The copy current shifts the canonical scalar momentum to $P=P_{\rm kin}-z^\dagger R(s)z$. The reduced classical constraint becomes
$$
\boxed{
C=\frac{(P+z^\dagger R z)^2}{V}
+1+z^\dagger F_1 z
+p_0^{1/3}(1+z^\dagger F_{2/3}z)V^{-1/3}-Vp^2 .
}
$$
The two energy contributions come from their respective fields. They exchange work with the scalar during the interaction. The total is a single Hamiltonian constraint. There is no externally timed pulse in proper time.

During the first three pulses, both selector operators are diagonal in the computational basis, and probabilities in that basis stay fixed. The relative phase rates for a change of label are the appropriate differences of the two energies. With $F_1=F_{2/3}=0$ at the copy mark the selector equation instead contains $`\dot s\,R(s)`$, up to an irrelevant multiple of the identity. Integration in $s$ gives exactly the intended controlled flips. This coupling stores a relative phase in the chosen internal basis. It is reversible. Reading these internal states by a further observer still requires access to them.

## 3. Independent integration in the scalar variable

The [check](../../../../papers/observation-2026-12-24/Inside-R105/Material/check.py) takes the uniform superposition during the phase experiment. Use the expectations $M,K$ of the positive energy coefficients, including their baselines. Set $W=-Vp>0$ and $P_{\rm kin}=\sqrt{W^2-MV-KV^{2/3}}$. Einstein's equations yield
$$
\frac{d\log V}{ds}=\frac{W}{P_{\rm kin}},\qquad
\frac{dW}{ds}=\frac{V M+(2/3)V^{2/3}K}{2 P_{\rm kin}}.
$$
The relative phases advance by the energy differences times $V/(2P_{\rm kin})$. Independently, the scalar equation is $dP_{\rm kin}/ds=-(V M_s+V^{2/3}K_s)/(2P_{\rm kin})$ during the phase pulses. The check integrates that equation too and compares the first integral. We start at $s=x=-1$ with $V=L_E W$ and kinetic charge $p_0$. Increasing $p_0$ at fixed pulse areas reduces the relative perturbation. The computation checks the loaded classical dynamics, not an ensemble interpretation of the quantum evolution.

## 4. Boundary of the claim

This construction adds a preferred matter frame through a timelike scalar and tunes two response functions. The coupling uses the field **energies**. It does not directly couple to a prescribed optical phase. The unmodulated proper rates of Fields apply there, while here the rest and wave phases advance with their respective multipliers. The modified Maxwell cone is a serious difference from a model imposing a single principal speed for every field. No general stability analysis of disturbances of the coupled scalar, dust and wave solution has been carried out. The sector is classical, uses a smooth dust flow and homogeneous control, and does not explain how to synchronize that preparation on a large region.

One can assign a finite quantum register to the reduced internal vector by replacing functions $z^\dagger A z$ linear in the rank-one projector by matrices $A$. Products and roots still require an ordering. [Clock](../Clock/README.md) makes one explicit choice after reduction on the same energy law. This is not a unique quantization, a proof that quantizing before reduction gives it, or a local quantum theory of all the fields. The gravitational B rival remains a separate homogeneous hypothesis. Here the material and control coupling is supplied on the Einstein side, and the scalar clock energy participates in the solution.
