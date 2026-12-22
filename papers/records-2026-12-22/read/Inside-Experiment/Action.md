[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Experiment/Action.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When the record changes and the trajectory does not

[Guide](README.md) · [Two-stream calculation](../../collection/Inside-Experiment/meeting.py) · [Earlier memory action](../Finite-Memory/Material.md)

**A local classical construction.** In a plane-symmetric Einstein spacetime, massive matter carries an internal clock and records. Null matter carries messages. Each message can change the record at a crossing, and a later crossing can send the record back. A particular family of interactions implements these changes with *zero exchange of four-momentum on the encoded preparations*. The massive carrier, clock and both beams still gravitate. We derive the exchange term for other preparations. It can be nonzero even with a metric-independent interaction.

This is a constitutive choice for internal variables. It supplies an existence test and an obstruction to inferring a unique interaction from gravity and record transfer alone. The internal spins below are scalar phase-space degrees of freedom. They do not represent spacetime angular momentum, Maxwell polarization, or a derived particle spectrum.

## 1. The streams and the stress

Use signature $(-,+,+,+)$, light speed one, oriented four-volume $\varepsilon$, and a plane patch with two transverse angular coordinates of period one. The transverse material labels are $X=x,Y=y$ on this solution. All other fields depend on the two remaining spacetime coordinates. Let $A$ be the longitudinal massive label and $B_i$ the null labels, locally real or locally lifted from a circle. Define the closed current forms
$$
 \iota_J\varepsilon=dA\wedge D,\qquad
 \iota_{J_i}\varepsilon=dB_i\wedge D,\qquad D=dX\wedge dY .
$$
Thus all currents are conserved as identities. Use the regular branch with $J=nU$ future timelike, $n=\sqrt{-J^2}>0$, and nonvanishing future null $J_i$. Set $w_i=U B_i$ and $`\sigma_i=\mathrm{sgn}\,w_i`$. An oriented crossing satisfies
$$
 dB_i\wedge dA\wedge D=n w_i\varepsilon,\qquad
 J_i A=-n w_i .
$$
Take fixed $\sigma_i$ in each regular patch. In a chart with $A=z$ increasing to the right, $\sigma_+=-1$ for a right-going beam and $\sigma_-=+1$ for a left-going one.

Alongside the Einstein action use
$$
 S_{\rm mass}=\int\left[-n M(A,P)+\tfrac12\sum_i\lambda_i J_i^2\right]\varepsilon,
 \qquad M=m_0(A)+P^2/[2I(A)],\qquad m_0,I>0 .
$$
The canonical pair $C,P$ introduced below is the carrier's clock. Varying the multipliers gives $J_i^2=0$. Choose the nonnegative $\lambda_i$ branch after variation. Since the vector densities $J\varepsilon,J_i\varepsilon$ are fixed in a metric variation, the resulting stress is

```math
 T_{\mu\nu}=n M U_\mu U_\nu +\sum_i\lambda_i (J_i)_\mu(J_i)_\nu. \tag{1}
```

For example $\delta J^\mu=-\tfrac12 J^\mu g^{\alpha\beta}\delta g_{\alpha\beta}$, and the extra null trace term vanishes on the constraint. The internal action below contains no metric. The clock's kinetic energy is already in $M$.

For context, [Brown's fluid action](https://arxiv.org/pdf/gr-qc/9304026#page=27) uses material coordinates and a pulled-back number form. [Bičák and Kuchař](https://arxiv.org/abs/gr-qc/9704053) give a general canonical description of null dust using different variables. Here the current choice and shared transverse labels are restricted to a plane construction. We check the equations directly.

## 2. A metric-independent interaction

Let $s$ collect the massive record spins and $t_i$ the internal signal spins. For each unit vector $S$ use the canonical coordinates

```math
 S_z=p/\mathcal J,\qquad
 S_x+iS_y=\sqrt{1-(p/\mathcal J)^2}\,e^{i\phi},\qquad
 \theta=p\,d\phi,\quad \{\phi,p\}=1 .
```

Here $\mathcal J>0$ sets the action scale per label. Thus $`\{S_x,S_y\}=S_z/\mathcal J`$ and cyclically. A chart near the equator suffices. This is the usual [sphere phase space for spin](https://sandman.berkeley.edu/221A/spin.pdf#page=3). Sums of canonical one-forms are implicit for several spins. Let $f_i(B_i)\ge0$ weight the amount of active signal per null label. Denote by $G_i(A,B_i,s,t_i,C,P)$ a local crossing generator, measured in units of action for dimensionless label counts. Use

```math
 \begin{split}
 S_{\rm tag}=\int \bigg[&
    (\theta_s+P\,dC)\wedge dA
       +\sum_i f_i\theta_{t_i}\wedge dB_i\\
       &-\sum_i \sigma_i f_i G_i\,dB_i\wedge dA\bigg]\wedge D . \tag{2}
 \end{split}
```

A change of the spin potential by an exact differential changes the integral only at the boundary, since $df_i\wedge dB_i=0$. The $G_i$ may depend on calibrated labels. Functions of these labels are physical material properties or initial programming. There is no independently prescribed coordinate time in (2).

Let $`\{\cdot,\cdot\}_A`$ denote the bracket on $s,C,P$ only. Variation at fixed labels gives, for any phase-space functions $L(s,C,P)$ and $R(t_i)$,

```math
 \begin{aligned}
 U L &=\{L,M\}_A+\sum_i f_i|w_i|\{L,G_i\}_A,\\
 J_i R &=n |w_i|\{R,G_i\}_{t_i}\qquad(f_i>0).
 \end{aligned} \tag{3}
```

Here the clock rate in the absence of an active $P$ coupling is $UC=P/I$. In particular $UP=-\sum_i f_i|w_i|\partial_C G_i$. Where $f_i=0$, the corresponding spin has no equation or stress and cannot transmit a message through (2). One may continue its transport equation there as an interpolation convention. In (3) the clock, receiver and signal all have equations of motion. The apparent one-sided operation in a prepared example can only be justified by checking the reciprocal equation.

## 3. Which gates require a recoil?

A zero metric variation of (2) does **not** by itself imply that the two stresses in (1) are separately conserved. Define the scalar

```math
 Q_i=\{G_i,M\}_A+
          \sum_j f_j|w_j|\{G_i,G_j\}_A .
```

On the internal equations the exact plane exchange laws are

```math
 \boxed{\begin{aligned}
 \nabla_\mu T_i{}^\mu{}_\nu &=-\sigma_i n f_i Q_i\,\partial_\nu B_i,\\
 \nabla_\mu T_A{}^\mu{}_\nu &=\sum_i\sigma_i n f_i Q_i\,\partial_\nu B_i .
 \end{aligned}} \tag{4}
```

Here $T_i$ denotes the $`i`$th null contribution, and $T_A$ the massive one.

**Derivation.** In the variation of (2) with respect to $B_i$, write $E_{B_i}$ for the coefficient of $\delta B_i$ after dividing by $\varepsilon$. Integrating by parts, all explicit derivatives of $f_i$ cancel. The remaining terms, before wedging with $D$, are

```math
 f_i\,d\theta_{t_i}+
 \sigma_i f_i(dG_i-\partial_{B_i}G_i\,dB_i)\wedge dA.
```

Compute in local coordinates $B_i,A$. Along the signal, $`\partial_A R=-\sigma_i\{R,G_i\}_{t_i}`$ at fixed $B_i$. Hence the $dB_i\wedge dA$ coefficient of $d\theta_{t_i}$ is $-\sigma_i \partial_{t_i}G_i\cdot\partial_{B_i} t_i$, with the partial derivative of the spin field taken at fixed $A$. This cancels the signal-spin derivative of $dG_i$. The massive variables change at fixed $A$ by (3) divided by $w_i$. Thus $E_{B_i}^{\rm tag}=\sigma_i n f_i Q_i$.

For a diffeomorphism-invariant scalar matter action with variation $\tfrac12T^{\mu\nu}\delta g_{\mu\nu}+\sum_q E_q\delta q$ per volume, integration by parts gives $`\nabla_\mu T^\mu{}_\nu=\sum_q E_q\partial_\nu q`$. Apply this to each null term of $S_{\rm mass}$. The multiplier equation holds and the transverse divergence is zero by the plane ansatz. Thus the null label equation gives the first line of (4). Apply the identity to the full action for the second line. Conversely, if (3), the multiplier equations and (4) hold, the null variations vanish by the same identity. The remaining label residuals multiplying $dA,dX,dY$ vanish separately by independence. This checks the omitted label equations, including transverse variations. Contracting the massive equation with $U$ yields $-n U M=n\sum_i f_i |w_i|Q_i$, consistent with antisymmetry of the bracket.

**Transparent case.** If $Q_i=0$ on each active beam, then $UM=0$, $\nabla_U U=0$, and $\nabla_{J_i}(\lambda_i J_i)=0$ on the occupied region. A single crossing generator independent of $C$ gives this behavior automatically for the displayed $M$. Several simultaneously active generators do so when their massive brackets vanish, or when those brackets and the clock terms vanish on the actual preparation.

**Failed extension.** Let two active beams act through $G_1=g S_x$ and $G_2=g S_y$ on the same massive spin, with $S_z\ne0$. Then $Q_1=f_2|w_2|g^2 S_z/\mathcal J$ and $Q_2=-f_1|w_1|g^2 S_z/\mathcal J$. Keeping the null stresses separately geodesic would fail their equations. Similarly, even a single clock-dependent gate has $Q_i=(P/I)\partial_C G_i$ when isolated. Dropping clock recoil works only on data for which the source really vanishes.

## 4. A whole family of writable records

Suppose all interactions vanish identically when every record and signal spin lies on the equator $p=0$, for every value of $C,P$ and the labels. Their derivatives along the angles and clock variables then vanish there too. Equation (3) preserves this entire surface. Every $Q_i$ vanishes there by the canonical form of the bracket, even during overlap. Yet the derivatives normal to the surface, $\partial_p G_i$, can change the angles. This gives a lifting rule. Start with a transparent dust solution and constant clock momentum on each material line. Any smooth gate of this form can be implemented on the equator by solving the resulting angle transports. Conversely, on this surface the stress alone cannot determine those angle transports.

For example a factor $`\mathcal J g\,S_y T_z`$ changes the signal angle in proportion to $g\sin\phi_S$ at a crossing. The corresponding massive derivative generated by the signal's $T_z$ vanishes on the equator. The reciprocal dynamics still exist away from it. In a finite rotor example, $G=g p_2\sin\phi_1$ for unit interaction parameter sends
$$
 (\phi_1,\phi_2,p_1,p_2)\mapsto
 (\phi_1,\phi_2+g\sin\phi_1,p_1-gp_2\cos\phi_1,p_2).
$$
The inverse shear in the conjugate variable is the part lost if one only draws a diagram of the changing angles. The classical equatorial surface with precisely specified angle and momentum has no exact quantum counterpart.

### The four gates of the plane example

Use
$$
 ds^2=-dt^2+a(t,z)^2 dz^2+r(t,z)^2(dx^2+dy^2),\qquad
 A=z,\qquad
 (\partial_t\pm a^{-1}\partial_z)B_\pm=0,\qquad
 \omega_\pm=(\partial_z B_\pm)/a>0 .
$$
Then $U=\partial_t$, $n=1/(ar^2)$ and $J_\pm=(\omega_\pm/r^2)(\partial_t\pm a^{-1}\partial_z)$. In the above convention $w_\pm=\mp\omega_\pm$. A separately conserved choice is $\lambda_\pm=r^2 e_\pm f_\pm(B_\pm)$ with constants $e_\pm>0$. Indeed $\nabla_{\ell_\pm}\ell_\pm=(\dot a/a)\ell_\pm$ and $\ell_\pm\omega_\pm=-(\dot a/a)\omega_\pm$ for $\ell_\pm=\partial_t\pm a^{-1}\partial_z$. Each beam's energy density in the massive frame is $e_\pm f_\pm \omega_\pm^2/r^2$. A compactly supported $f_\pm$ charges exactly the labels carrying information. The auxiliary $B_\pm$ may continue through empty regions without signal or weight there.

Let $S_0,S_1,S_2$ be separate material registers for the initial sign, the intermediate record and the answer. Use signal spins $T_\pm$. For two stations labelled 0 and 1, let $b_0,b_1$ be their nonnegative write profiles each of unit integral in $A$. Use $W_0,W_1$ as receive profiles of height one on the associated controlling region. Put

```math
 \begin{aligned}
 G_+&=\mathcal J g\left(b_0 S_{0y}T_{+z}
                          +W_1 S_{1z}T_{+y}\right),\\
 G_-&=\mathcal J g\left(b_1 S_{1y}T_{-z}
                          +W_0 S_{2z}T_{-y}\right).
 \end{aligned} \tag{5}
```

The $b,W$ functions depend on $A$ only. Let $S_{0y}=\xi=\pm1$ and prepare all other spins along positive internal $x$. Write $\phi_\pm$ for the two signal angles and $\psi_1,\psi_2$ for the two initially blank record angles. Equations (3) become

```math
 \begin{aligned}
 \ell_+\phi_+&=g b_0 \xi/a,&
 \partial_t\psi_1&=g W_1 f_+(B_+)\omega_+\sin\phi_+,\\
 \ell_-\phi_-&=g b_1 \sin\psi_1/a,&
 \partial_t\psi_2&=g W_0 f_-(B_-)\omega_-\sin\phi_- .
 \end{aligned} \tag{6}
```

These are the four internal equations before the clock gate. The [plane calculation](../../collection/Inside-Experiment/meeting.py) includes the phase factor described below. Equations for unoccupied signal labels are continued by the same formula where $f_i=0$. Equation (5) is independent of clock phase. The computation adds a clock window to (5) while retaining the prepared label windows. Its phase is an exact dynamical solution on the equator.

Provided each crossing is complete in the right order and each beam profile integrates to one in its label, the changes use $\ell_\pm A=\pm1/a$ and $\partial_tB_\pm=\mp\omega_\pm$. Thus at the controlling stations the four successive outputs are
$$
 g\xi,\quad g\sin(g\xi),\quad g\sin(g\sin(g\xi)),\quad
 g\sin(g\sin(g\sin(g\xi))).
$$
At $g=\pi/2$ the final $S_{2y}$ is $\xi$. It remains so until a later contact acts. No claim about arrival times follows from the angle equations alone. Focusing, expansion, incomplete crossings or an early return can change the answer.

### A measured energy and duration condition

At either receiving station assume $0\le W\le1$. During any read of proper duration $D_t$ by a material observer define the received beam fluence through its unit coordinate transverse cell as

```math
 \mathcal E_i=\int r^2 T_i(U,U)\,dt
             =e_i\int f_i(B_i)\omega_i^2\,dt.
```

For a single null beam its energy density in the massive observer's rest frame equals the magnitude of its longitudinal flux there. Assume $0\le f_i\le f_{\max}$ and $g\ne0$. The integrated receive equation and Cauchy–Schwarz imply

```math
 |\Delta\psi|\le |g|\int f_i\omega_i\,dt
 \le |g|\sqrt{f_{\max}D_t\,\mathcal E_i/e_i}.
```

Hence to write $|\sin\psi|\ge c>0$ starting at angle zero requires
$$
 \boxed{\mathcal E_i D_t\ \ge\
           \frac{e_i}{f_{\max}}\frac{(\arcsin c)^2}{g^2}.}
$$
This is a comparison within a fixed calibration of the signal label, energy scale and gain. The same inequality holds for the gated receiver below when $0\le F\le1$. Equality in the flux estimate is approached by flat profiles, constant arrival speed and a saturated driving spin. The bound is for the beam crossing the station. It measures neither absorbed heat nor net clock work. It goes to zero with $e_i$. If one allows the independent energy scale per tag to shrink while keeping the interaction fixed, the action supplies no universal positive price for transmitting a sign. A sector with $f_i>0$ and $\lambda_i=0$ would even admit a formally active, stress-free stream on the transparent branch. The restriction $e_i>0$ explicitly avoids that degeneracy.

### A proper clock can also select a gate

For a genuine local time window multiply, for instance, the receive term $W_1 S_{1z}T_{+y}$ in (5) by a smooth function $F(C)$ with a plateau of height one and a region where it vanishes. The equator still makes $\partial_C G_+=0$ there, so $P$ remains constant. For $I$ constant on a material line, $C=C_0+(P/I)t$ in the synchronous frame. The first received angle at a plateau station with a fully written beam is now

```math
 \psi_1=g\sin(g\xi)\int f_+(B_+(t,A))\,\omega_+(t,A)\,
                 F(C_0+(P/I)t)\,dt .
```

Choosing the phase for full overlap reproduces (6). Shifting it so the beam is missed leaves the receiver blank while preserving its stress. This is the clock variant implemented in the numerical run, including a shifted-phase control. For the same calibrated rate $\nu=P/I$, the clock adds $I\nu^2/2$ to the mass per label. It must fit inside any specified rest-mass budget. No finite precision is inferred as $I$ decreases. Conjugate spin errors during a clock ramp can make (4) nonzero.

## 5. Nonempty local Einstein data without balancing a second beam

As an independent check one can use a single left-going stream on a finite open spatial patch. Adopt $K_{ij}=-\dot\gamma_{ij}/2$, zero cosmological constant and the [standard Einstein constraints](https://arxiv.org/abs/gr-qc/0703035). On $t=0$ take $a=r=1$, $A=z$, $B=z$ there, a massive density $\rho=M>0$, and a null density $L>0$ along $\ell=\partial_t-a^{-1}\partial_z$. Use analytic $\rho,L$ and choose

```math
 K^i{}_j=\mathrm{diag}(k,h,h),\qquad
 h'=4\pi G_{\rm N}L,\qquad
 k=\frac{8\pi G_{\rm N}(\rho+L)-h^2}{2h}
```

with $h$ bounded away from zero. Indeed $4kh+2h^2=16\pi G_{\rm N}(\rho+L)$ and $-2h'=8\pi G_{\rm N}(-L)$. This is deliberately local. A strictly positive $L$ cannot give periodic $h$ on this flat initial slice.

For transparent interactions use $\rho=M/(ar^2)$ and the transport equations

```math
 \ell B=0,\qquad
 \partial_t(ar^2L)-\partial_z(r^2L)=-r^2 L\,\partial_t a ,
 \qquad \lambda=L r^4/\omega^2,\qquad \omega=B_z/a .
```

The second equation follows from $\nabla_\mu(L\ell^\mu\ell^\nu)=0$. These equations and the synchronous spatial Einstein evolution have analytic coefficients on $a,r,\omega>0$. Introducing first spatial derivatives of the spatial metric as variables gives a system solved for first time derivatives with only first spatial derivatives on the right. The local analytic Cauchy theorem supplies a solution on a smaller patch. The contracted Bianchi identity and the two matter conservations propagate the constraints. The angle equations are ordinary transport along each characteristic family with smooth locally Lipschitz sources and have a unique local solution by successive integration on a sufficiently short strip. Smooth gate profiles can therefore be imposed on this analytic background without affecting it. No global result past caustics follows.

## 6. What survives as a finite quantum gate

There is a discrete quantum analogue of an individual completed crossing. With a prepared control qubit in an eigenstate of $Y$ of eigenvalue $\xi$ and a target along positive $x$, the unitary

```math
 U=\exp[-i(\pi/4)\,Y_{\rm control}\otimes Z_{\rm target}]
```

rotates the target to the same $Y$ eigenvalue while retaining the control value. Directly, each control sector acts by $\exp[-i\xi\pi Z/4]$ on the target. Successive such gates transmit the binary signs along a chain of fresh qubits. A superposition becomes entangled. The circuit copies the chosen orthogonal alternatives only. With exactly degenerate tag energies the gates commute with the tag Hamiltonian. This circuit grants perfect gates, synchronized label crossings and prepared blanks. It neither quantizes (2) cell by cell nor prices the interaction hardware, clock fluctuations or simultaneous control of a transverse sheet.

**Boundary of the result.** This family supplies a classical counterexample to an inference from identical stress to identical information processing. Set $g=0$ and $g=\pi/2$ in otherwise identical data. Both admit the same trajectories and Einstein geometry on the calibrated branch. The first transmits no sign and the second transmits the full orthogonal code when the crossings fit. The free constitutive function, internal axes, calibrated label profiles and degenerate internal energies are substantive inputs. This construction cannot derive them from boundedness, establish costless computation in matter, or replace the earlier coherent-field discrimination problem with a pair of perfectly distinguishable physical preparations.
