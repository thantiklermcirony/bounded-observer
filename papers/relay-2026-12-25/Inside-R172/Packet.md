# What a local clock can exchange before it drifts

**R172 · Classical continuum example and obstruction** · [Guide](README.md) · [Replay](packet.py) · [Numbers](packet.txt)

An exact energy-preserving reflection of three whole scalar fields fails for independent quartic potentials. Can an apparatus still exchange their rapidly varying parts at finite gradient, with its own energy and recoil included? In this example the answer is yes. For a single occupied input the surviving error has a definite signed projection in each port. Repeating the same radial shot eventually moves the clock out of a specified tolerance.

For packets of radius $\epsilon$ the following limits can hold together, with fixed positive coupling and fixed initial clock energy.

| Quantity | Bound or asymptotic result |
|---|---|
| Derivative energy per nonzero fixed profile | Proportional to $\epsilon^3$ |
| Relative error of the calibrated exchange in the wave norm | $O(\epsilon^4)$, attained in order |
| Absolute clock work per shot | $O(\epsilon^9)$ |
| Number of shots $N$ with negligible amortized reserve and vanishing phase drift | $N\epsilon^3\to\infty$ and $N\epsilon^{9/2}\to0$ |
| First exit from the specified phase tolerance for repeated radial inputs | Order $\epsilon^{-9/2}$ shots |

The contrast is a derivative nonlinearity with the same linear wave law. Even granting energy-preserving calibration, its relative error on one family must stay above a positive floor. These are written results about specified models. They address the limit in R171 Packets, §4 and retain the [whole-field obstruction](Loop.md).

## 1. A spatially local Hamiltonian

Take a flat periodic cube of side $L=6$ in dimensionless units. Use three copies of a real wave with unit speed and independent quartic potentials. Let $A x=(1,1,1)\times x/\sqrt3$, $R(b)=\exp(bA)$, and $M=R(\pi)=2\mathbf1\mathbf1^T/3-\mathrm{Id}$, where $\mathbf1=(1,1,1)^T$. Let $\theta$ be a circle-valued clock field with a lift of zero spatial winding. On one period define

$$
 z=\min(1,\max(0,\theta/\pi-1/2)),\qquad
 G(\theta)=\pi z-\tfrac12\sin(2\pi z),\qquad g=G'.
$$

Extend $G$ by adding $\pi$ per turn. The periodic $g$ vanishes around the readout and obeys $0\le g\le2$, $|g'|\le2$. For $\lambda,I>0$ use the density

```math
 \mathcal H=\frac{|p|^2}{2}
 +\frac12\sum_i|\partial_i\phi-g A\phi\,\partial_i\theta|^2
 +\frac{\lambda}{4}\sum_a\phi_a^4
 +\frac{(\pi_\theta+g p^T A\phi)^2}{2I}
 +\frac I2|\nabla\theta|^2 .
```

The density is nonnegative, autonomous and invariant under simultaneous reversal of both momenta. All products occur at the same point. The gradient term specifies an engineered coupling at the packet edge as well as in its interior. Omitting it changes the proof.

Start the clock once at $\theta=0$, $\dot\theta=2\pi$ everywhere. Write $\theta=2\pi t+\eta$. On shot $t=j+s$, $0\le s\le1$, use $b=G(\theta-2\pi j)$ and set

$$
 \phi=R(b)\psi,\qquad p=R(b)P,\qquad r=\pi_\theta+g p^T A\phi.
$$

Indeed $`p\cdot d\phi+\pi_\theta d\theta=P\cdot d\psi+r\,d\theta`$. In this chart $P=\dot\psi$, $r=I\dot\theta$. With $\Box=\partial_t^2-\Delta$ the equations are

```math
 \Box\psi=-\partial_\psi W,\qquad
 \Box\eta=F=-\partial_\theta W/I,\qquad
 W=\tfrac{\lambda}{4}\sum_a(R(b)\psi)_a^4 .
```

The forces have magnitudes at most $\lambda|\psi|^3$ and $2\lambda|\psi|^4/I$. The second force is the physical back reaction. It survives the change of coordinates. Local solutions follow by iteration of the wave integral equations on short intervals with locally Lipschitz forces. The bounds below prevent amplitude blowup. Differentiation once in space gives linear equations with bounded coefficients on each finite interval, or equivalently one may use difference quotients for the energy estimates.

As long as $|\eta|<\pi/4$, the readout arcs $s\le1/8$ and $s\ge7/8$ have $g=0$, with $b=0,\pi$ respectively. At integer times allow replacement of all three signals by a fresh input, retaining the clock untouched. A simultaneous permutation with identical uncoupled registers at this section preserves the full endpoint energy and spatial momentum, including the nonlinearity. This is an assumed loading operation. Its scheduling, preparation of fresh states and storage of outputs have no autonomous mechanism here. Initial clock energy is $E_c=I L^3(2\pi)^2/2$.

## 2. The signal estimate

Use data $Z_\epsilon=(\epsilon u(x/\epsilon),v(x/\epsilon))$ with smooth profiles supported in the unit ball and common positive bound $U_0$ on $`\|u\|_\infty+\|Du\|_\infty+\|v\|_\infty`$. Use the Frobenius norm for $Du$. Each shot can have different data. Write $S_\lambda(s)$ for uncoupled propagation with the same quartic law and $S_0$ for free propagation. Measure errors in the seminorm

```math
 \|(f,p)\|_E^2=\int(|\nabla f|^2+|p|^2)\,d^3x .
```

For $\epsilon<1/8$ put $C=4U_0$, $B=2C$, $c=\sqrt{4\pi/3}$. The free displacement satisfies $|\psi_0(s)|\le C\epsilon/(1+s/\epsilon)$. In coordinates rescaled by $\epsilon$, the three-dimensional wave formula averages $`u+\tau Du\,\omega+\tau v`$ over directions $\omega$ at radius $\tau=s/\epsilon$. For $\tau\ge1$ the contributing fraction is at most $\tau^{-2}$ by the spherical cap of chord radius $2/\tau$ about any contributing direction. For $\tau\le1$ the full average suffices. Periodic images cannot meet this cone.

Assume provisionally $|\psi|\le B\epsilon/(1+s/\epsilon)$. The positive wave kernel at time $s-r$ has mass $s-r$, so the nonlinear displacement correction is bounded by

```math
 \lambda B^3\epsilon^3\int_0^s(s-r)(1+r/\epsilon)^{-3}\,dr
 \le \lambda B^3\epsilon^4 s/2 .
```

For $\lambda B^2\epsilon^2(1+\epsilon)<1$ this strictly improves the provisional bound. The same argument applies to the target $S_\lambda(s)MZ_\epsilon$. Support stays within radius $s+\epsilon$, including every cutoff gradient. The signal forcing in spatial $L^2$ is at most $c\lambda B^3\epsilon^6(s+\epsilon)^{-3/2}$. Its time integral bounds the wave norm of the correction by $2c\lambda B^3\epsilon^{11/2}$. Both outputs compare with the same free propagation after rotation. Thus

```math
 e=Z_{\rm out}-S_\lambda(1)MZ_\epsilon,\qquad
 \|e\|_E\le4c\lambda B^3\epsilon^{11/2}.
```

The same order holds for the reconstructed input labels. Let $y$ solve the uncoupled quartic equation backwards from $Z_{\rm out}$. Its displacement differs from $M\psi$ by a wave with zero final data. While $|y|\le2B\epsilon$, the backward wave kernel bounds that difference by $9\lambda B^3\epsilon^3/2$. For small enough $\epsilon$ this closes the bound and gives existence throughout the shot. Compare $y$ with the target trajectory $S_\lambda(s)MZ_\epsilon$. Their displacement difference $d$ is supported within radius $2+\epsilon$, so $`\|d\|_2\le C_P\|\nabla d\|_2`$ with a fixed Poincaré constant. Their force difference has norm at most $`12\lambda B^2\epsilon^2\|d\|_2`$. The backward energy estimate and Grönwall's inequality therefore give

```math
 \|S_\lambda(-1)Z_{\rm out}-MZ_\epsilon-S_0(-1)e\|_E
 \le(\exp(12 C_P\lambda B^2\epsilon^2)-1)\|e\|_E .
```

This inverse is an energy-preserving mathematical calibration. No energy for physically undoing a second of propagation has been credited. For a nonzero fixed profile the input norm scales as $\epsilon^{3/2}$ while its momenta or gradients retain finite pointwise amplitude.

## 3. The clock estimate over many shots

Under the phase tolerance, $F$ can act only where $s\ge1/8$ and hence $|\psi|\le 8B\epsilon^2$. The free pulse at these times lives on a shell of thickness $2\epsilon$, volume at most $32\pi\epsilon$. Outside it the displacement correction bound in §2 still holds. Thus

```math
 \|F\|_\infty\le D\epsilon^8,\qquad \|F\|_1\le D_1\epsilon^9,
```

$$
 D=\frac{2\lambda}{I}(8B)^4,\qquad
 D_1=\frac{2\lambda}{I}\left(32\pi(8B)^4+L^3(\lambda B^3/2)^4\epsilon^7\right).
$$

Denote the spatial average by a bar. On $0\le t\le N$ integrate the mean equation and use the forced wave energy estimate to obtain

```math
 |\bar\eta(t)|\le D_1\epsilon^9t^2/(2L^3),\qquad
 \|(\dot\eta,\nabla\eta)\|_2\le L^{3/2}D\epsilon^8t.
```

For pointwise control of the nonuniform part put

$$
 E=c(U_0+2\lambda B^3),\quad
 D_g=8\lambda(8B)^3 E/I,\quad D_h=18\lambda(8B)^4/I .
$$

The bound $`\|\nabla\psi\|_2\le E\epsilon^{3/2}`$ uses the initial wave norm and the forcing integral. Differentiating $`F=-(\lambda/I)g\sum_a\phi_a^3(A\phi)_a`$ in the chart gives

```math
 \|\nabla F\|_2\le D_g\epsilon^{15/2}+D_h\epsilon^8\|\nabla\eta\|_2 .
```

The coefficients use $4g\le8$ and $|g'|+4g^2\le18$. Apply the wave energy estimate to $\nabla\eta$, then bound nonconstant Fourier modes by Cauchy–Schwarz. With $K_L=\sqrt{26 L\pi^2/6}/(2\pi)^2$,

```math
 \|\eta-\bar\eta\|_\infty\le K_L\|\Delta\eta\|_2
 \le K_L\left(D_g\epsilon^{15/2}t+D_hL^{3/2}D\epsilon^{16}t^2/2\right).
```

Here the integer shell of maximum coordinate magnitude $m$ has $24m^2+2$ points, so $\sum_{n\ne0}|n|^{-4}\le26\pi^2/6$. If the mean and fluctuation bounds at $N$ sum to less than $\pi/4$, continuity closes the phase estimate through all $N$ shots. This holds for $N=o(\epsilon^{-9/2})$ and also for a sufficiently small fixed multiple of $\epsilon^{-9/2}$.

Use the clock energy $I\int(\dot\theta^2+|\nabla\theta|^2)/2$ in the canonical chart. Its derivative is $I\int(2\pi+\dot\eta)F$. Integrated absolute work in this partition on any shot is bounded by

$$
 I\left(2\pi D_1\epsilon^9+L^3D^2\epsilon^{16}N\right).
$$

The momentum derivative for the clock is $I\int F\nabla\eta$ up to sign, bounded by the second term alone. At readouts the chart agrees with the physical clock and total translation momentum is conserved. Thus the bounds include net endpoint exchanges even though one could partition the interaction energy differently during the shot. Taking $N=\lfloor\epsilon^{-4}\rfloor$ makes both work and $E_c/N$ negligible relative to $\epsilon^3$. The apparatus uses a synchronized field of fixed total initial energy and increasingly fine spatial resolution.

## 4. A signed remnant of the interaction

Take $u=U e_1$, $v=0$ with nonzero real $U$, where $e_1$ is the first port basis vector. Let $Z=(U,0)$ and $Z_\epsilon^{(1)}$ be its single-port scaled data. Put $a=Me_1=(-1,2,2)^T/3$. Write $e^{(i)}$ for port $i$ of the output error from §2. The following three projections have a limit independent of the profile.

```math
 \frac{\langle e^{(i)},S_0(1) Z_\epsilon^{(1)}\rangle_E}
 {\lambda\epsilon^7\int U^4}
 \longrightarrow \frac{a_i-a_i^3}{4}
 =\left(-\frac{2}{27},\frac{5}{54},\frac{5}{54}\right)_i .
```

To prove this, undo free propagation mathematically, then rescale by $\mathcal D_\epsilon(f,p)=(f(\epsilon y)/\epsilon,p(\epsilon y))$. Support after this inverse propagation fits inside radius $2+\epsilon$ before rescaling. In the unit-profile coordinates the cubic force acquires a factor $\epsilon^4$. For fixed rescaled time $\tau$, the gate is still on its initial flat arc as $\epsilon\to0$. The actual and target displacements in their respective charts converge to $e_1 w$ and $a w$, where $w$ is the free displacement of $Z$ on ordinary three-space. Duhamel's formula therefore gives in the energy norm

```math
 \epsilon^{-4}\mathcal D_\epsilon S_0(-1)e
 \longrightarrow\lambda(a^{\circ3}-a)\int_0^\infty S_0(-\tau)(0,w^3)\,d\tau .
```

Here the cube acts componentwise. Extending the integrands by zero past $1/\epsilon$, the rescaled forcing bound from §2 gives an integrable majorant $2c\lambda B^3(1+\tau)^{-3/2}$. Pairing the integral with $Z$ gives $`\int w^3\dot w\,d^3y\,d\tau=-\int U^4/4`$ by free decay. Undoing the energy scaling proves the projection. In particular the order of the norm error in §2 is sharp. The dot product of the three coefficients with $a$ is $4/27$, exactly the quartic energy missing from the ideal reflection in units of $\lambda\epsilon^7\int U^4$. The signal carries this correction while the clock work is smaller.

## 5. Why one cannot simply repeat forever

Now take $U$ radial and repeat the same input. Until the phase tolerance is reached and for times up to any fixed multiple of $\epsilon^{-9/2}$, §3 gives $\eta(j+s,x)=d_j+o(1)$ uniformly with $d_j=\bar\eta(j)$. This follows from the fluctuation bound and $|\dot{\bar\eta}|\le D_1\epsilon^9t/L^3$. Write

```math
 Q=\frac{\pi}{2}\int_0^1 y^4 U(y)^4\,dy,\quad
 K_d(s)=\sum_a (R(G(2\pi s+d))e_1)_a^4
 =\frac{19+8\cos(3G(2\pi s+d))}{27}.
```

On the active interval the free radial displacement is $\epsilon(r-s)U(|r-s|/\epsilon)/(2r)$ on the shell. Hence its fourth power integrates to $\epsilon^9(Q/s^2+o(1))$. The displacement correction is $O(\epsilon^4)$ uniformly, giving $o(\epsilon^9)$ error in this integral even with bounded angular weights. The integrated clock impulse on a complete shot is consequently

```math
 \epsilon^{-9}\int_j^{j+1}\!\!\int F\,d^3x\,dt
 =-\frac{\lambda Q}{8\pi I}\int_0^1\frac{K_{d_j}'(s)}{s^2}\,ds+o(1)
 =\frac{\lambda Q}{8\pi I}
 \left(\frac{16}{27}+2\int_0^1\frac{1-K_{d_j}(s)}{s^3}\,ds\right)+o(1).
```

The last equality integrates by parts after subtracting one. For $|d_j|\le\pi/4$ the start is flat, the final fourth-power sum is $11/27$ and $K_{d_j}\le1$. Thus the mean velocity gains at least $k\epsilon^9$ per completed shot for some fixed $k>0$. Intra-shot variations of mean velocity are at most $D_1\epsilon^9/L^3$. If the tolerance held through $N$ shots, the mean phase would be at least $k\epsilon^9N(N-1)/2-N D_1\epsilon^9/L^3$. For a sufficiently large fixed multiple of $\epsilon^{-9/2}$ this contradicts the tolerance. Together with §3 this proves the stated first-exit order. Crossing $\pi/4$ measures loss of a chosen timing margin. It does not establish the first failed readout or exclude active resynchronization.

## 6. A competing derivative law fails the same test

Consider instead the per-copy density

$$
 H(q,k)=\sqrt{(1+q^2)(1+|k|^2)}-1 .
$$

It has the same vacuum Hessian and $H_q H_k=qk$. Prepare $q=v(x/\epsilon)$ in one port with every gradient zero, thus at zero momentum. With $f(r)=\sqrt{1+r}-1$, the ideal reflection raises energy by $\epsilon^3 c_v$ where

```math
 c_v=\int\left(\sum_i f(a_i^2v^2)-f(v^2)\right)\,d^3y>0
```

for nonzero $v$, by strict concavity and $\sum a_i^2=1$. To quantify the error, use $H(q,k)\ge h(q)=\sqrt{1+q^2}-1$. This last function is convex. Its tangent at the ideal output gives the global bound

$$
 H(q_i,k_i)\ge h(a_i v)+d_i(v)(q_i-a_i v),\qquad
 d_i(v)=\frac{a_i v}{\sqrt{1+a_i^2 v^2}}.
$$

Allow any calibration preserving that energy. Suppose reconstructed output momenta are within $`\delta\epsilon^{3/2}\|v\|_2`$ in joint $L^2$ of the ideal labels on each shot. Integrate the tangent bound using Cauchy–Schwarz, then sum with a total available auxiliary supply $B_0$. Necessarily

```math
 c_v\le\frac{B_0}{N\epsilon^3}+\delta\|v\|_2\|d(v)\|_2 .
```

For $0\le v\le V$ equal to $V>0$ on the ball of radius $\rho<1$ and supported in the unit ball, the numerator gains at least the contribution of this plateau. The two norms are at most $\sqrt{4\pi/3}$ times their peak magnitudes. At fixed reserve and $N\epsilon^3\to\infty$,

```math
 \liminf\delta\ge\rho^3\frac{\sum_i h(a_i V)-h(V)}{V\,|d(V)|}.
```

At $V=1$, $\rho=0.995$ the numerator inside the fraction is $(\sqrt{10}+2\sqrt{13})/3-2-\sqrt2$ and $|d(1)|=\sqrt{1/10+8/13}$. This forces **over 5% relative momentum error**. Arbitrarily small fixed nonzero loads give a smaller positive floor. A paid external drive or a different transfer rule changes the question.

There is even a sharp worst-case value for this energy constraint alone if all finite amplitudes are admitted. First take the packet limit with each profile fixed. Then let $\rho\uparrow1$ and $V\to\infty$. The lower bound tends to $(\sum_i|a_i|-1)/\sqrt3=2/(3\sqrt3)$, about **38.49%**. Conversely the substitute momenta $(-1,4,4)v/9$ with zero gradients attain that relative error for every profile. Their absolute shares sum to one, so convexity of $h$ and $h(0)=0$ bound their total energy by the input pointwise. This proves sharpness of the one-sided energy budget on this input family. The substitute labels need not implement a reversible device or preserve additional charges.

## 7. Replay and scope

Run **python packet.py** with NumPy. The [saved output](packet.txt) checks a conservative analytic window and separately solves one radial shot with $\lambda=I=1$, $`U=(1-r^2)_+^4`$. It evolves the two signal corrections and the clock, multiplying by radius to use the odd one-dimensional wave equation. Subtracting the analytic free wave before stepping avoids cancellation. The two mesh widths and three packet sizes illustrate convergence of the signed residual and integrated torque. The moderate sizes in this numerical illustration do not satisfy every conservative sufficient inequality. No many-shot simulation or Lean verification is claimed.

This construction assumes a background geometry, identical principal wave operators, the tuned local clock coupling, classical continuum resolution and access to calibrated signals. It shows how finite gradients can coexist with a genuine potential interaction and a nearly returning device. It leaves open a physical observer's ability to prepare, resolve and reload these packets at the required costs. In particular, quantum bandwidth, gravitational constraints, a fixed spatial cutoff or a nonvanishing charge for each switch could invalidate the limit. Existence of this apparatus in nature remains an independent premise.
