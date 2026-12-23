# Building one receiver out of many stations

**R54 · A conditional construction at finite spatial resolution**  
[Guide](README.md) · [Wave certificate](Wave/README.md) · [Arrival theorem](Cone/README.md) · [Arithmetic](hardware.py) · [Output](hardware.txt) · [Lean](Assembly.lean)

**Result.** Give each laboratory 4,913 two-state systems, a small central interaction region, independent channels carrying those systems along timelike paths and sufficiently accurate local clocks. Couple two separated balls through the [quadratic field](Wave/README.md). The sender finishes before the receiver begins. At the design values, one stationary memory in the receiving laboratory recovers either sign with probability above **99.9519%**. All four control windows source the same scalar field. The field is never read out, reset or postselected.

This is a finite-register experiment coupled to a continuum. A single qubit no longer has to control the whole ball. Each qubit has a specified small interaction region. We show how to make the allowed region arbitrarily small in a family of designs. The transport law, the existence and initial states of the carriers, and the quadratic field are inputs. The main bound does not include the gravitational effect of a propulsion system. A [separate mechanical calculation](Transport/README.md) gives a useful alternative and identifies its own open term.

## 1. Stage the experiment

Use the variables and units of the [wave calculation](Wave/README.md). The period is $1/5$, the radius $r=1/50$, and the center separation $1/20$. Denote the sender by $B$ and receiver by $A$. The time coordinate $z$ is a monotone function of the volume ratio, with $z=0$ at launch. The source law is specified as a function of material volume. In the perturbation calculation it is evaluated about the given background. The reference Gaussian state is specified at $z=1$ and propagated freely back to launch to give the initial state. Both choices of bit have the same field input.

| Interval in $z$ | Sender | Receiver |
|---|---|---|
| 0 to 1/8 | Encode one chosen sign on the carriers | Hold one positive-$`X`$ seed and blanks |
| 1/8 to 1/4 | Wait | Distribute the two branches of the seed at the hub |
| 1/4 to 1 | Travel out | Travel out |
| 1 to 2 | Drive the scalar wave | Hold the distributed state |
| 2 to 3 | Decouple | Sense the transmitted wave |
| 3 to 5 | Remain idle | Return all shares to the hub |
| 5 to 5¼ | Remain idle | Undo the encoding |
| 5¼ to 5½ | Remain idle | Write a binary memory |
| Later | No action | Keep the recorded answer |

All source profiles vanish at the joins along with the first two temporal derivatives. The schedule has no measurement-dependent trigger. Channels carry a qubit's state intact in a calibrated local basis, with any common motion independent of the bit. They never connect the two laboratories. No sender result is forwarded to the receiver through them.

### The actual flight bound

At each hub place one initially stationary central qubit and the other qubits at the same origin. Index destination stations by $`j\in\{-m,\ldots,m\}^3`$ with $m=8$, spacing $\ell=r/m$ and centers $\ell j$ relative to the hub. The count is $N=17^3$. Even sites having no sensing weight carry their assigned share in this version. They can be omitted **before** encoding in a different design.

Along either flight, let $u$ be the fraction of available **conformal** travel distance elapsed. Move on the straight segment through fraction $3u^2-2u^3$. End velocities vanish. The speed in units of light speed is at most $3/2$ times the segment length divided by the available distance, since $6u(1-u)\le 3/2$. Paths are timelike in the stipulated background. Indeed
$$
 \frac{d\mathcal D}{dz}=\frac{v^{2/3}}{(v+2)^2}
$$
decreases for $v\ge1$. With $v(1)<7/3$ and $v(5)<12$ this gives outward distance above $0.0675$ and inward above $0.0534$, against maximum length $\sqrt3/50$. The peak speed is below $0.98$. The [rational replay](hardware.py) checks these margins using bounds on the logarithm. A light-speed **upper** bound alone would be insufficient. The protocol assumes private routes actually attaining the prescribed speeds, including acceleration and braking. There is no communication between the routes during flight.

## 2. Why local pieces give the certified field exactly

Take $H(u)=1-10u^3+15u^4-6u^5$ on $[0,1]$ and set it to zero above one. Then $H\ge0$ and $H(u)+H(1-u)=1$. With coordinates relative to the appropriate center put
$$
 W_j(\mathbf x)=\prod_{i=1}^3 H(|x_i/\ell-j_i|),\qquad
 S_j=S W_j .
$$
The radial $S$ vanishes outside its ball. Inside it, $\sum W_j=1$ since in each dimension only two adjacent centers are needed. Thus $\sum_j S_j=S$. The profiles are twice continuously differentiable with square-integrable second derivatives. A single share touches only points within $\sqrt3\ell<0.004375$ of its station. These patches overlap. Their cross terms must be retained.

Use $\sum_j S_j Z_j$ where the [field calculation](Wave/README.md) uses a signed profile. Prepare the two-dimensional code spanned by $|0_L\rangle=|0\rangle^{\otimes N}$ and $|1_L\rangle=|1\rangle^{\otimes N}$. Each $Z_j$ restricts to the same logical sign there. The field couples diagonally and preserves this space. It sees **exactly** $S$ times the logical sign, including the gradients, the squared source and the displacement. Thus the calculation with one signed profile is a restriction of this hardware's evolution. No approximation by independent station probabilities or truncation to long waves is used.

This statement concerns locality at the size of the patches. A single sign still acts over one patch. For instance a sharp change of a coupling within it cannot be granted the status of a point event. During sensing all sign operators are conserved. The field equation depends only on the pre-existing signs, so overlap cannot update a sign and relay it along a chain of neighbors during the pulse. A change of a sign affects the field through its own support and its future sound cone. The phase at another station can sample the field over the latter's support. Neither statement would automatically hold for arbitrary additional noncommuting gates on overlapping sites.

## 3. How one observer gets the result

The encoding at either hub applies a controlled flip from the central seed to every blank. On a computational basis state this makes all signs agree. On the positive-$`X`$ seed it makes a superposition of the two unanimous strings, a GHZ state. This does not clone an unknown qubit. At the receiver the inverse circuit brings both strings to the central sign with all other qubits blank. The field remains entangled with that sign.

In the ideal circuit its density matrix, after tracing the field, is

```math
 \rho_t=\tfrac12\begin{pmatrix}1&Ve^{itd}\\Ve^{-itd}&1\end{pmatrix}.
```

The mean Pauli $Y$ is $-tV\sin d$. With the negative $d$ in this design, store a 1 for positive $Y$ and guess the positive sender sign on a 1. This has the same conditional probability of success for either sign.

The apparatus pays a price for the global phase. Tracing out **any** one unreturned qubit sets the two off-diagonal terms to zero. In the ideal code, even an arbitrary joint measurement of the other 4,912 shares has success exactly $1/2$ for a fair input. This statement excludes fresh access to the radiated field and alternative communication channels. It remains true even if the missing qubit carried zero weight. That fragility is a property of this encoding.

The [arrival proof](Cone/README.md) shows that a different protocol, local quadrature measurements followed by classical parity, reaches the same ideal limit. Our energy calculation below uses the coherent return and a central read. It does not assume a free measurement at each station. The use of GHZ correlations to share information has a long history, including [Hillery, Bužek and Berthiaume](https://arxiv.org/abs/quant-ph/9806063).

## 4. Account for the gates

For a gate window of width $w$ starting at $`z_*`$ put $`s=(z-z_*)/w`$ and $q_w(z)=140s^3(1-s)^3/w$ inside the window and zero outside. Let $S_g$ be the same mean-one radial polynomial profile with radius $\ell$ centered on the hub. Add to the constitutive density
$$
 R_G=\frac{\pi}{\mathcal A} h^2 q_w S_g P .
$$
The controls acting on an entire group are localized to this small hub while all its qubits are there. Choose the following positive operators:
$$
 P_{\rm enc}=\frac{I-Z_{\rm seed}}2\sum_{j\ne0}\frac{I-X_j}2,\qquad
 P_{\rm write}=\frac{I+Y_{\rm seed}}2\frac{I-X_{\rm memory}}2 .
$$
The first has integer eigenvalues from 0 to $N-1$. It is used in three windows, for each preparation and the receiver's decoding. The second writes a fresh blank in the last window. Since $dz=vh^2d\tau$ and $\int q_w dz=1$, the direct matter term gives $e^{-i\pi P}$. For the first generator the summands commute and the exponential implements all the stated controlled flips. The inverse uses the same operator.

The full interaction-picture gate on an eigenspace $P=j$ is
$$
 e^{-i\pi j} e^{i\theta j^2} D(j\beta).
$$
Both the explicit quadratic contact and the ordered phase of the linear force scale as $j^2$. Let $B$ bound the path length of the displacement for $j=1$. Define
$$
 D_g=\left(\langle|\nabla S_g|^2\rangle\langle|\Delta S_g|^2\rangle\right)^{1/4}.
$$
In the assumed free state the mode factor $|g_k|\le1$ forward from $z=1$. Back to launch, integrating the same energy inequality in reverse gives $|g_k|\le C_0/C<2$ since $C=va$ increases. Parseval and Cauchy–Schwarz give $\sum k^3|S_{g,k}|^2\le D_g^2$. With $W=v^{4/3}/[12(v+2)^2]$ as in the [time integral](Wave/README.md), the linear drive therefore obeys
$$
 B\le\frac{4\pi D_g\sup W}{\sqrt{\mathcal A}},\quad
 \sup W<59/4000,\qquad
 |\theta|\le\frac{B^2}2+
 \frac{\pi^2}{4\mathcal A}\int q_w^2
  \left(\langle S_g^2\rangle+\frac{a^2}{K^2}\langle|\nabla S_g|^2\rangle\right)dz .
$$
Indeed $F_G=\pi(v+2)q_w S_g/(12\mathcal A)$ per eigenvalue. In the displacement integral this replaces the factor $(v+2)f/24$ by twice that shape with $f$ replaced by $\pi q_w/\mathcal A$. The first term of the phase bound integrates a product of two displacement speeds over ordered pairs of times. The second takes absolute values of both contact terms.

At $\mathcal A=10^{44}$, $v<13$ on these windows, $a^2/K^2<5$, $\int q_w^2<18$ and exact radial integrals give $D_g<8\times10^7$. Therefore
$$
 B<1.49\times10^{-15},\qquad |\theta|<7.07\times10^{-30}.
$$
For a field coherent state $|\gamma\rangle$ the error in vector norm for one gate is bounded by

```math
 \delta=N B(1+2\|\gamma\|)+N^2|\theta| .
```

Conjugating by $D(\gamma)$ costs at most $`2NB\|\gamma\|`$ in phase. The difference between displaced vacuum and vacuum has norm at most $NB$. Orthogonality of the eigenprojectors gives the same bound for any superposition of register states tensored with this same field state.

On the ideal trajectory, at the gate times there are at most two branches, each with field amplitude bounded by

```math
 \|\gamma\|\le B_*\sqrt{G_B/2}+A_*\sqrt{G_A/2}<1100.
```

This is a consequence of the certified displacement sums. The bound concerns complete pulses. Projecting it onto an intermediate time would be unjustified. During each gate the exact unitary already includes the field and all its contact terms.

Replace gates one at a time in the product of unitaries, always evaluating the fresh error on the ideal state. The branches cost at most a factor of two by the triangle inequality. The four windows thus cost at most $8\delta<2\times10^{-7}$ in vector norm. This bounds trace distance on every subsystem and hence any probability difference. We have not multiplied independent gate fidelities. Small leakage from the code before sensing cannot be amplified in norm by the subsequent unitary field evolution.

It follows that the actual stored bit succeeds with probability above $0.99952-0.0000002>0.999519$ on each input. Before one missing share returns, the specified shares alone admit success at most $0.5000002$ for equal priors, even allowing the control errors. The launch assumptions include a blank supply, isolation while traveling, calibration of the phase axes and an unbiased input for this latter comparison.

### Pressure check

Above the constant vacuum, the common material has $\rho=4/v+4/v^2$ and $p=4/v^2$. For the actual perturbation $R(v)$ on a fixed eigenbranch, $P=-R-vR_v$, $P_v=-2R_v-vR_{vv}$. In a control use the maximal eigenvalue $N$ and in a signal use $\sum S_j=S$, also bounding off-code sign choices in absolute value. The [arithmetic](hardware.py) uses $|z_v|\le1$, $|z_{vv}|\le2/3$, the bounds $(9,12,32)$ on $h^2$ and its first two absolute derivatives, $(1,14,96)$ on $f$ and its derivatives, and $(140,840,4200)$ on the unit-width control pulse and its derivatives. Rescaling width contributes inverse powers up to the cube. With $1\le v<13$ the perturbations preserve positive matter pressure, density greater than pressure and $`0<dp/d\rho<1`$ at fixed label. The check covers explicit volume work. It omits carrier stresses, background field fluctuations and any extra structure used to support the patches.

## 5. Can the station size be reduced?

For each integer $m\ge8$ use the same ball, the same pulse pair and spacing $r/m$. Then $N=O(m^3)$, $D_g=O(m^3)$ and $\langle|\nabla S_g|^2\rangle=O(m^5)$. Use
$$
 \mathcal A_m=10^{44}(m/8)^{14}.
$$
This leaves the normalized signal and noise exactly fixed. The displacement part of the gate error is $O(m^{-1})$, the ordered phase part $O(m^{-2})$ and the explicit contact part $O(m^{-3})$. Each individual station's coordinate radius tends to zero relative to the ball. The flight distance bound does not change. At every finite step the field sees smooth, finite regions. There is no point-source operation.

This family changes the global action coefficient and the number of hardware degrees of freedom. With fixed Newton constant and the stated geometry it changes $H_0$, so the smallness is **relative to the laboratory**. It does not give pointlike apparatus in one fixed universe. A specified control and timing error budget, as well as all the infrastructure required to create and return these states, must be included in a physical realization.

The [massive transport example](Transport/README.md) tests an independent limitation. It identifies which energy law and which perturbations must be supplied to move past the ideal-channel assumption.
