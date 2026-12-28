# What a turn can reveal when a perfect echo cannot

**Daniel John Murray · Bounded Observer · R309 · Local derivation for review**

[Devices and exchanges](Motion.md) · [Calculation](corners.py) · [Results](corners.txt)

A signal can go out and come back perfectly in two worlds whose waves propagate differently. A mirror can undo the very difference one hoped to measure. Keep track of the first and last directions on a journey with a turn instead. In the four-state model below the most negative possible correlation, attained in every required turn, identifies the class of allowed local rotations. The test needs no stationary Bell reference.

## A finite protocol

Use the calibrated four-state flight in section 1 of [Motion](Motion.md). Its three binary readouts $A_i$ are Hermitian, square to $I$ and anticommute in pairs. The matrix $\Omega=iA_1A_2A_3$ has two sectors of dimension two. The same unknown spin unitary $V$ follows every displacement, whatever its axis or sign. A recorded sign $s$ along direction $i$ has operation $V(I+sA_i)/2$. This specifies both the reading and what is passed to the next flight. A device that replaces the spin after reporting the correct sign is outside the theorem.

Start with $I/4$, available by averaging the eight equally likely writer outputs. First make two flights on axis $i$ and estimate the mean product $a_i$ of the two signs. Next make three flights in the order $i,j,i$. Record all signs and discard the middle column when taking the mean first-last product $C_{ij}$. A stored middle sign prevents interference between the paths. Erasing the distinction coherently gives a different experiment.

The setup uses fresh position registers and spin-preserving transfer between flights, or calibrated reversible displacement resets that retain the sign. The five-site axes, transverse spreading and refocusing of the original protocol still cost resources. A sign-controlled translation back to the starting site suffices after copying the sign into a fresh bit. It acts identically on every spin and takes the same padded time for both signs. The reset controls are supplied separately from the unknown flight. A real device has to justify their availability, independence and calibration.

## The observable bound

Let $\tau=\mathrm{tr}/4$, $\langle L,M\rangle=\tau(LM)$ on Hermitian matrices, and $D_j X=(X+A_j X A_j)/2$. This last map is orthogonal projection onto the matrices commuting with $A_j$. For each $i$ write

$$
 F_i=V A_i V^\dagger,\qquad B_i=V^\dagger A_i V,\qquad
 f_i=F_i-a_i A_i,\qquad b_i=B_i-a_i A_i .
$$

Summing the histories with a sign on the first result sends the initial state to $F_i/4$. Summing the middle outcomes without a sign applies $D_j$ followed by conjugation by $V$. The last signed expectation therefore gives

$$
 a_i=\langle F_i,A_i\rangle=\langle B_i,A_i\rangle,\qquad
 C_{ij}=\langle D_j f_i,D_j b_i\rangle \quad(i\ne j)
$$

since $D_j A_i=0$. Both residuals have squared norm $1-a_i^2$. Expanding the squares gives the exact identity

```math
 2(1-a_i^2+C_{ij})=\|f_i-D_jf_i\|^2+\|b_i-D_j b_i\|^2+
                       \|D_j f_i+D_j b_i\|^2 .
```

Consequently **$C_{ij}\ge -(1-a_i^2)$**. With deficit $\delta_{ij}=1-a_i^2+C_{ij}$ the measured departure also bounds $`\|F_i+B_i-2a_i A_i\|^2\le 4\delta_{ij}`$ by the orthogonal splitting of $f_i+b_i$. These are population quantities. A finite sample can fluctuate past the bound.

## Rigidity theorem

Suppose $a_i=a$ on all three axes, $`-1<a<1`$, and all six ordered turns attain the lower bound. For $a\ne0$ this is necessary and sufficient for

```math
 V=e^{i\alpha}(\cos t\,I+\sin t\,H),\qquad
 0<t<\pi/2,\quad \cos(2t)=a,\quad
 H^\dagger=-H,\quad H^2=-I,\quad HA_i=-A_iH\ \text{for all }i .
```

For $a=0$ the equivalence holds if we also require two extra four-flight tests specified below. The endpoint values $a=\pm1$ are excluded.

**Proof for nonzero $a$.** Put $s=\sqrt{1-a^2}$. Equality forces $F_i=aA_i+sX_i$ and $B_i=aA_i-sX_i$ for a Hermitian $X_i$ commuting with each other $A_j$. Subtract $B_i^2=I$ from $F_i^2=I$ to see that $X_i$ anticommutes with $A_i$. Adding gives $X_i^2=I$. Now subtract $`\{B_i,B_j\}=0`$ from $`\{F_i,F_j\}=0`$. The cross-axis commutations imply

$$
 X_i A_j+ X_j A_i=0,\qquad X_i A_i=X_j A_j=H .
$$

Indeed right multiplication by $A_j A_i$ gives the second equality. This common $H$ is anti-Hermitian, squares to $-I$ and anticommutes with all readers. Conjugating $B_i$ to $A_i$ shows $V X_i V^\dagger=-sA_i+aX_i$. Taking the product with $F_i$ shows $V H V^\dagger=H$.

Both $V$ and $\exp(tH)$ therefore implement the same conjugations of $A_1,A_2,A_3,H$. The commutant of the three readers is the span of $I,\Omega$, by the two inequivalent two-dimensional blocks. Commuting with $H$ removes the $\Omega$ coefficient since $H$ exchanges these blocks. The unitaries agree up to a scalar phase. Conversely a unitary of the displayed form gives $X_i=H A_i$, which commutes with all other axes. Every square in the deficit vanishes.

## The exceptional angle

At $a=0$ the ordinary tests leave a genuine ambiguity. For instance with $G$ as in Motion, the unitary $\exp(-i\pi G/4)\Omega A_3$ passes every ordinary test. Its first two axes have the opposite rotation sense to its third. It cannot have the proposed form.

Run axes $i,j,j,i$ and take the product of **all four signs**. Require its mean $Q_{ij}=-1$ for $(1,2)$ and $(2,3)$. Only the original axes are needed. To see why, saturation already gives $B_i=-F_i$, $V F_i V^\dagger=-A_i$ and $[F_i,A_j]=0$ for distinct axes. Put $H_i=[F_i,A_i]/2$. Weighting an outcome by its sign acts before the rotation by $`L_j(Y)=\{A_j,Y\}/2`$. Starting with $I$ and normalized trace, the successive signed matrices after the first flight, just before the second rotation, just after it and just before the third rotation are

$$
 F_i,\qquad A_j F_i,\qquad -F_j A_i,\qquad H_j A_i .
$$

The last reading gives $`Q_{ij}=-\tau(F_i H_j A_i)=-\mathrm{Re}\,\tau(H_i^\dagger H_j)`$. Each $H_i$ is the anti-Hermitian part of the unitary $F_i A_i$, so its normalized Hilbert–Schmidt norm is at most one. Equality requires $F_i A_i$ itself to be anti-Hermitian. The two tests therefore force $H_1=H_2=H_3$ with unit norm, and $F_i=H A_i$ follows. The preceding proof finishes with $t=\pi/4$. Conversely that form passes both tests.

## A measurement the two echo rivals cannot both pass

The common mirror in Motion returns the same spin under $V_0=e^{-itG}$ and $V_\beta=V_0 e^{-i\beta\Omega}$. The stationary Bell experiment there distinguishes them. Here every recorded flight uses an original displacement axis. The extra requirement is preservation of the projected state between flights.

For either law $a=\cos(2t)$. Under $V_\beta$, $F_i$ is unchanged because $\Omega$ commutes with $A_i$. The backward residual is the common one conjugated by $e^{i\beta\Omega}$. Since $-iG A_i$ anticommutes with $\Omega$, its component along itself acquires a factor $\cos(2\beta)$. Hence for any $i\ne j$

$$
 C_{ij}=-(1-a^2)\cos(2\beta).
$$

Take $t=\pi/3$ and compare $\beta=0$ with $\beta=\pi/5$. Both have $a=-1/2$. The ordinary echo and the repeated direction test agree. On axes $1,2,1$ the predicted first-last correlations are $-0.750000$ and approximately $-0.231763$. The corresponding chances of getting the same first and last sign are $1/8$ and $(19-3\sqrt5)/32$.

**A fixed test for these two specified devices.** Prepare 57 independent trajectories, resetting and calibrating the preparation before each one. Use one unknown device throughout. For each trajectory keep a single bit indicating whether its first and last signs agree. Choose the split law for 14 or more matches. Choose the common law otherwise. Under these exact alternatives the error probabilities are 0.9205% or less for the common law and 0.9357% or less for the split law. The [integer calculation](threshold.py) evaluates the two binomial tails, bounding the square root by adjacent rationals with denominator $10^{18}$. It rejects every smaller positive sample count for a fixed deterministic upper-count threshold with both errors at most 1%. [Exact comparison log](threshold.txt)

This is a prospective design for ideal, independently reset trials. The rule needs 171 flights and a saturating counter with 15 possible values if only the threshold decision is retained. Resetting the other records is a separate cost. An uncalibrated change in preparation or a different disturbance on turning can imitate a change of law. Correlated trials, intermediate loss, readout errors, a fitted angle or a device outside the two alternatives require a new analysis. A device outside both families could receive either label. No physical data were used here.

## Where the result stops

After subtracting the scalar phase, a differentiable family with $V(0)=I$ that passes the test at arbitrarily small nonzero steps has a first derivative anticommuting with all three readers. The centered rotation is always in that linear space. Its generator $M$ is Hermitian and $M^2=m^2 I$ by taking the limit of the scalar squares. If the logical translations also have first derivative $\sum_i p_i A_i$, then

$$
 \left(\sum_i p_i A_i + M\right)^2=(|p|^2+m^2)I .
$$

This is a conditional route from recorded directions to a common leading dispersion. It assumes three calibrated axes, the four internal states, a homogeneous flight, the same local rotation between readings and the specified measurement operation. It leaves the mass, physical scales, source of the axes, reason for saturation, clock construction for these additional controls and any universal dynamics open. Exact equality is an idealization. The deficit estimate controls a projection error. A [separate estimate](Stability.md) bounds the rotation error for small deficits away from exceptional settings. Robustness to an incorrectly modelled apparatus remains open.

The [four Lean results](Corner.lean) cover the projection identity, lower bound, equality and stability. The matrix classification, physical interpretation and statistical model are separate paper arguments. The [simulation](corners.py) evaluates sign histories and checks the three example flights on finite grids. It also includes an optional pair of rotated readers for comparison only. The theorem uses the original three axes throughout.
