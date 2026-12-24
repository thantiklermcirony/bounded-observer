# Leave a readable copy and return the measuring pair to blank

Daniel John Murray · Bounded Observer programme · R88 · Local research

[Overview](../README.md) · [Eight-spin replay](check.py) · [Results](results.txt) · [Earlier writer](../../R84/Integer/README.md) · [Location and memory](../../R87/Location/README.md)

A bit can be moved out of the measuring head without destroying the information. The difficult case is preserving the entire spin orientation that carried it. A naive attempt resets the measuring pair with probability 1/4 for every triplet input. Here is a construction with a clean head, intact orientation and two readable outside labels.

| Task | Result under the stated spin assumptions |
|---|---|
| Apply the original six-term writer twice | Both pair states return on the prepared input subspace, up to a known phase between sectors |
| Write from A to B, then B to C, then repeat the A to B coupling | B returns to blank with probability 1/4 on every triplet input |
| Restore the source within each sector and leave a detached readable record | Exactly two external singlet pairs suffice and are necessary in the specified spin-only task |
| Keep a reusable intermediate pair B as well | Seven angular interactions in four stages using positive real strengths, or a longer construction with the six-term writer and ordinary contacts |
| Repeat coherently without retaining another copy | The same apparatus transformation undoes the copy on the entire input code |
| Retain a perfect readable copy while undoing every trace on arbitrary source superpositions | Impossible by preservation of inner products |

The first statements are exact in the scattering limit. Section 5 gives finite bounds within a time-independent Hamiltonian. No measurements are reported.

## 1 · The memory task

Name the spin pairs A = 12, B = 34, C = 56 and D = 78. Let $S,T$ denote the singlet and triplet projectors on a pair. B starts in its singlet $s$ and must return to $s$. The external pairs CD have a two-dimensional total-spin-zero subspace, with basis

$$
|0\rangle=|ss\rangle,\qquad
|1\rangle=(|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle)/\sqrt3 .
$$

Either C or D alone distinguishes these states by its singlet versus triplet label. The two triplets in the second state are entangled. They give two readable flags for **one bit**.

The exact logical operation, up to one common phase, will be

$$
|\psi\rangle_A|s\rangle_B|\ell\rangle_{CD}\ \longmapsto\
\big(S_A|\psi\rangle_A\big)|s\rangle_B|\ell\rangle_{CD}
+\big(T_A|\psi\rangle_A\big)|s\rangle_B X|\ell\rangle_{CD}.
$$

Here $X$ is a Hermitian unitary interchanging $0,1$ up to phases. For $\ell=0$ a sector eigenstate leaves A in precisely its initial state, including any superposition of triplet orientations. For a superposition across sectors the record is correlated with A. Discarding the record destroys the off-diagonal block on A.

**Why the two external pairs are sharp.** Assume rotation-invariant unitaries, pure spin singlet blanks, all other degrees of freedom restored or independent of the answer, and exact preservation of every source state within each sector. The spin computation has no angular momentum sink. Purity of the returned state forces a product with the outside record on each pure input. Applying linearity to a superposition of triplet basis vectors shows that their outside vectors must coincide. Rotation covariance then forces both possible outside vectors to be invariant. A perfectly readable distinction requires two orthogonal invariant vectors. One external spin pair has only one singlet. Two pairs have exactly the two invariant vectors above, by coupling $0\oplus1$ with $0\oplus1$. A separate degenerate scalar memory, a reference that can absorb spin, or permitting orientation disturbance changes this price. One outside pair already suffices for the less demanding R84 label copy. The work pair B used below is returned, and can be omitted by directly controlling the outside operation from A.

This is a physical instance of [R87 Location](../../R87/Location/README.md). A duplicated label can become accessible at another site without adding an independent bit to the joint state. Here the requirement of conserving angular momentum adds a separate constraint on where the bit can go.

## 2 · What the original writer reverses

Use the plane-wave phase $p(\nu)=\exp[-i\pi(\nu+1/2)]$ and $\nu=\sqrt{M+1/4}$ in the [R84 convention](../../R84/Pair/README.md). A common phase never changes a label. The six-term writer $W$ uses

$$
M=2(T_{12}+2T_{13}+2T_{23}+T_{34}).
$$

Its action is particularly simple by total spin. The double singlet has phase $-1$. The subspace ST has phase $p(\sqrt{33}/2)$. The two-triplet states of total spins zero and two have phases $-1,+1$. In total spin one, TS is exchanged with the spin-one part of TT. This follows from the two equal-weight eigenvectors with indices $2\sqrt2\pm1/2$ and opposite phases. The phase of the transfer depends on the chosen basis, but its square does not. Define

$$
r=e^{-4\pi i\sqrt2},\qquad v=e^{-i\pi(1+\sqrt{33})}.
$$

On input $|\psi\rangle_A|s\rangle_B$, $W^2$ gives $(S_A+rT_A)|\psi\rangle_A|s\rangle_B$. No positive power of $W$ alone returns the relative phase exactly, by irrationality of $\sqrt2$. One local correction $K_A(r)$ suffices, where $K(q)=T+qS$. For $q=e^{-i\theta}$, $0<\theta<2\pi$, implement $K(q)$ with two identical R84 contacts at positive $k/\gamma=\cot(\theta/4)$. The identity requires no contact. These operations require no negative interaction strength or conjugated coupling. This is an undo on the prepared sector subspace, not an inverse of every possible four-spin state.

**Why a naive three-pair copy fails.** Start from A triplet, B and C blank. After $W_{AB}$ and $W_{BC}$ all three labels are triplet. But AB no longer has definite total spin one. In a Cartesian spin-one basis the unique isometry from a triplet to two triplets of total spin one has coefficients $\epsilon_{iab}/\sqrt2$ up to phase. After two writes the tensor for input $i$ is proportional, with modulus factor $1/2$, to $\delta_{ib}\delta_{ac}-\delta_{ic}\delta_{ab}$. Its antisymmetric part in $a,b$ has squared norm $(3+3-2)/16=1/4$. Only this component returns to TS under the final $W_{AB}$. Rotations or the tensor formula give the same probability for every input orientation. Even changing that last AB gate to another spin-conserving one cannot increase the probability of TS, since TS has total spin one.

If altered input orientation is acceptable there is a shorter useful protocol. Write A to C first, then A to B, then repeat A to B. While both copies exist, every pair has the correct sector, and the last encounter resets B with certainty. The remaining AC state can still be entangled. To restore the actual orientation use the next construction.

## 3 · Seven positive angular interactions

Allow continuous nonnegative strengths as in [R84 Selection](../../R84/Selection/README.md). Write $U(d,e,f)$ for the angular scattering matrix on two ordered pairs with

$$
M=2\left[eT_{12}+fT_{34}+d(T_{13}+T_{14}+T_{23}+T_{24})\right].
$$

Using $T_{ij}=3I/4+\mathbf s_i\cdot\mathbf s_j$, the eigenvalues on SS, ST, TS and TT of total spins 0, 1, 2 are respectively

$$
6d,\quad 6d+2f,\quad 6d+2e,\quad
2d+2(e+f),\quad 4d+2(e+f),\quad 8d+2(e+f).
$$

This table lets us make a controlled phase **independent of orientation**. Put

$$
d=616,\quad F=16387/8,\quad a=\sqrt{14785}/2,\quad h=a+90,\quad g=\sqrt{4(a^2+F)-h^2},
$$
$$
x=(h+g)/2,\quad y=(h-g)/2,\quad e=(x^2-a^2)/2,\quad f=(y^2-a^2)/2.
$$

Then $e+f=F$ and $e,f>0$. The [arithmetic check](check.py) brackets $`60.79<a<60.80`$ and $`15<g<16`$. The approximate strengths are $e=1606.79237$, $f=441.58263$. The six indices are $a,y,x,73,81,95$. All TT phases coincide, since the last three indices differ by even integers. Furthermore

$$
\frac{p(a)p(73)}{p(x)p(y)}=\exp[-i\pi(a+73-x-y)]=-1 .
$$

Thus $G=U(616,e,f)$ is a controlled sign up to separate phases on the two pair labels. These weights are a design choice. No minimality or natural selection of the weights is claimed.

### Local phases in the same angular family

For any desired angle $\theta$ set $z=(-\theta/\pi)\bmod 2$ in $[0,2)$. On the external code define

$$
Z(\theta)=U(1,w,w),\qquad w=\frac{(5/2+z)^2-9/4}{4}.
$$

It acts as $-\mathrm{diag}(1,e^{i\theta})$ on $0,1$. On A with B blank define

$$
J(\theta)=U(1,[(5/2+z)^2-25/4]/2,0).
$$

It acts as $-(S_A+e^{i\theta}T_A)$ and keeps B blank. All these identities follow from the same eigenvalue table. The positive angular floor exceeds $3/4$.

Use $Z(\phi)$ on the crossed pairing 57,68, writing the resulting code operation as $V(\phi)$. The crossed double singlet has overlap of modulus $1/2$ with the original double singlet, by expanding the four spin factors. Consequently the transfer probability from $0$ to $1$ is $4(1/4)(3/4)\sin^2(\phi/2)$. Choose $\phi=2\arcsin\sqrt{2/3}$. This makes the two amplitudes equal in modulus. Then

$$
X=V(-\phi)\mathrm{diag}(1,-1)V(\phi)
$$

is a Hermitian involution with zero diagonal on the code. It flips both possible labels.

### Encounter order

The two interactions in each double row use disjoint spins.

| Centre | Angular encounters |
|---|---|
| $-2L$ | $W_{AB}$ and $V_{CD}(\phi)$ |
| $-L$ | $G_{BC}$ |
| $0$ | $W_{AB}$ and $Z_{CD}(\pi(y-a))$ |
| $L$ | $J_{AB}(\pi(x-a+4\sqrt2))$ and $V_{CD}(-\phi)$ |

The first row records A's label on B. The second uses B as the control. The external $Z$ correction cancels the extra phase on the singlet-control branch and leaves a relative minus sign on the triplet-control branch. B's triplet orientation was immaterial to $G$. Thus the next $W_{AB}$ exactly clears B. The two remaining source phases are $p(a)$ and $r p(x)$ before the common signs and the $J$ correction. Their ratio is cancelled by $J$. The total map is the operation in section 1 up to $p(a)$, as checked on **all eight input-code columns**. If no intermediate record is required, replace $G_{BC}$ by $G_{AC}$ and omit both $W$ encounters and B. The remaining relative source phase can be corrected by a pair contact $K_A(p(x)/p(a))$ using the positive-contact implementation of section 2.

**A five-interaction version if the archive is fresh.** When CD begins in $|0\rangle$, C is itself a blank pair. Apply $J_{AC}(\pi(x-a))$ first while this is true, then $V_{CD}(\phi)$, $G_{AC}$, $Z_{CD}(\pi(y-a))$ and $V_{CD}(-\phi)$. The first operation contributes the required compensating triplet phase on A. The ratio $p(x)/p(a)$ from the subsequent controlled gate cancels it. This uses just six spins with five momentum-independent angular encounters in the scattering limit. The replay embeds those six in the same register with B untouched and checks all four blank-archive input columns. This shorter sequence has no guarantee for a nonblank input or a second coherent run. The section 5 estimates below concern the seven-interaction construction.

## 4 · Alternative using only the original six-term writer and positive pair contacts

This longer implementation dispenses with the new real-valued graph weights. It uses 38 copies of $W$ and 122 ordinary positive contacts in the particular decomposition below. The counts are upper bounds and the contact angles are monochromatic idealizations.

First apply $W$ on BC, then $K_C(z)$ with $z=1/r$, then the same $W$ again. On SS, ST, TS, TT this has the four phases

$$
z,\quad v,\quad r,\quad 1 .
$$

For the TT spin-one part the intermediate state is TS, so the extra $z$ cancels the $r$ from $W^2$. Spins zero and two already have squared phase one. Multiply by $K_B(r/z)K_C(v/z)$ to get, up to the common factor $rv/z$,

$$
G_1=I+(e^{i\delta}-1)T_B T_C,\qquad
\delta=\pi(8\sqrt2+\sqrt{33}-17).
$$

Set $\alpha=9\delta$, which lies strictly between $\pi/2$ and $\pi$. On the logical CD pair $G_1^9$ is the identity if B is singlet and $D=\mathrm{diag}(1,e^{i\alpha})$ if B is triplet. Introduce a single-pair exchange on crossed spins $V_\beta=K_{57}(e^{-i\beta})$, restricted to the CD code. Set

$$
\sin^2(\beta/2)=\tfrac23(1-\cot^2(\alpha/2)).
$$

With $Z_0=\mathrm{diag}(1,-1)$ the overlap $\mathrm{tr}(Z_0 V_\beta^\dagger Z_0 V_\beta)/2$ equals $1-\tfrac32\sin^2(\beta/2)$ by the same singlet recoupling probability. Expanding $D=e^{i\alpha/2}[\cos(\alpha/2)I-i\sin(\alpha/2)Z_0]$ gives

$$
\mathrm{tr}(D V_\beta^\dagger D V_\beta)=0.
$$

Hence $N=-i e^{-i\alpha}D V_\beta^\dagger D V_\beta$ is a Hermitian involution, since it has trace zero, determinant $-1$ and is unitary. To make its eigenaxis transverse to the stored labels write $(b_0,b_1)^t=V_\phi |0\rangle$ using the same balancing angle as before, now on spins 57. Choose

$$
\xi=\pi/2-\arg(\overline{b_0}N_{01}b_1),\qquad
R=K_{56}(e^{-i\xi}) V_\phi .
$$

If the off-diagonal entry vanishes any $\xi$ works. Balance cancels the diagonal contribution and $\xi$ cancels the real part of the cross term, so $R^\dagger N R$ has zero diagonal. The full logical sequence, with factors acting **right to left**, is

$$
K_A(ri e^{i\alpha}) W_{AB}
 R^\dagger G_1^9 V_\beta^\dagger G_1^9 V_\beta R
 W_{AB}.
$$

It realizes the same task as section 1 with $X=R^\dagger N R$. All adjoints of $K$ use the positive contact rule, never a negative coupling. On each branch the external record is independently readable at C or D. A measurement on either pair is a supplied test. A further physical copy would require a place for its record.

## 5 · Finite room estimate

The following bounds apply to **section 3**, where all seven angular scattering matrices are momentum independent. Use the [R86 static realization](../../R86/Reference/README.md), its [packet comparison](../../R86/Spacing/README.md) and the [R88 wall and spectral argument](../Room/README.md). The Hamiltonian is the sum over seven independent radial coordinates of $(-\partial_j^2+M_j/r_j^2)/2$ in the positive form sense. The angular operators need not commute across rows. Relative launch times are encoded in the initial state. There are no switches in the Hamiltonian.

| Input or error | Value |
|---|---:|
| Spacing $L$ | 20,000 |
| All central momenta and half-widths | 100 and 5 |
| Start and allowed single inspection | $-2.5L$ and $[1.5L,2L]$ |
| Outer Dirichlet boundary on each coordinate | $2000L$ |
| Optional energy cutoff | $10^5$ |
| Probability error for any spin effect, including wall and optional cutoff | Below 0.00063 |
| Two coherent runs with fourteen coordinates and the scaled bounds below | Below 0.00125 |

Here are the constants needed to reuse those arguments rather than assume their earlier numerical bounds extend to the new graphs.

* **Ordered encounters.** Use the R86 cosine-fourth packets, inner cutoff ratio 0.70 and identical preparation tapers, now with $u=L/2=10^4$, $\kappa=95$, $K=105$, $a=66.5$, $v=14.25$, $b=80.75$. The angular norm bounds are 9025 for $G$, 12 for each $W$ and 30 for each of the other four by the eigenvalue table. Since reflection matrices are constant in momentum, the R86 derivative bounds reduce to $D_i=7(13/10)^i$, $J_i=105D_i+iD_{i-1}$ for $0\le i\le4$, with $D_{-1}=0$. There is no spectral width term. Substitution in the inner residual and outer tail formulas gives $6R+4O<0.00062202$.
* **Wall.** Start the fixed outer taper at $r_0=1260L$ with width $\Delta=740L$. This covers all packet supports at the endpoints. The corrected plane waves in [Room](../Room/README.md) have remainder and derivative bounded by $\Lambda^2/(kr)^2$ and $\Lambda^2/(k r^2)$, respectively, with $\Lambda=9025$, since $kr>2\Lambda$ and $|\lambda(2-\lambda)|\le\Lambda^2$. Multiplying by $7(2/5)$ and using $k\ge95$ gives a coefficient below $`2.41\,10^6`$ on $r^{-2}$. For the travelling terms the coefficients and their first four momentum derivatives are bounded by 106, including the radial derivative. The product rule gives $742(2.3)^i$ in derivative $L^1$ norm. The fourth integration by parts from Room bounds both travelling terms, and the total pointwise bound for either quantity is $`2.5\,10^6/r^2`$. In the wall commutator formula this adds less than $`1.3\,10^{-6}`$.
* **Finite invariant space.** The free band energy is at most $7(105)^2/2$. Use the three lower distance scales $142500,1050000,665000$ in the initial taper estimate, replacing 6 in the potential bound by $9025/2$. The commutator norm is below 0.009. The isometric projection onto the room's invariant energy band up to $10^5$ then adds probability error below $`1.5\,10^{-7}`$. The dimension bound $`256(1+\lfloor 2000L\sqrt{2\,10^5}/\pi\rfloor)^7`$ is below $10^{71}$. As in Room, this option uses an isometrically encoded input and compressed effects. It does not supply the preparation circuit for that encoding.
* **Undo without an intervening measurement.** Add seven new packet coordinates acting on the same spins with centres translated by $4L$. Keep the same initial time and inspect in $[5.5L,6L]$. The duration is at most $8.5L$. Double the wall radius, taper start and taper width, and take the optional cutoff $`2\,10^5`$. The ordered residual and outer packet budgets double. The wall estimate uses fourteen coordinates and the new duration and distances. The commutator and free energy ceilings double. The [rational replay](check.py) bounds the total by 0.00125 with dimension below $10^{146}$. The comparison is to the identity on the prepared code, up to a scalar. It does not assert that the wave packets return to their initial locations.

The operator and packet arguments are written mathematics. The script uses exact fractions for the conservative envelopes, an integer matrix polynomial, and floating point matrix checks on the 256-dimensional spin space. It does not simulate the fourteen radial coordinates or formalize the proof in Lean.

## 6 · What can and cannot be reused

For a sector eigenstate, the clean work pair and undisturbed orientation remain available even when another reader obtains the bit from C. Coherently applying the entire ideal copy transformation again returns the external pair code and the source because $X^2=I$. This last claim requires isolation from every additional record.

To see the cost of an independent reader, take $(|s\rangle+|t_+\rangle)/\sqrt2$ as the input, and let the reader keep orthogonal records for the two labels. Even after the device and its local archives are uncomputed, tracing out that reader leaves a 50/50 mixture, with return fidelity $1/2$. More generally the cross-sector block is multiplied by the reader-state overlap. If a procedure returned every source superposition as a pure state while preserving an independent readable distinction, linearity would require the two outside vectors both to coincide and to be orthogonal. No interaction can do that. This is the price of keeping information outside the restored device.

Each new retained flag set needs storage, and each autonomous run here uses prepared incoming motion. The finite guarantee gives a window for one inspection. There is no perpetual blank supply, no measurement of an actual physical device and no implication that boundedness alone selects this Hamiltonian.

