# What can a detector read on one expansion shell?

**R47 · Relational readout**  
[Underlying constraint](../Background/Geometry.md) · [Optimal collective comparison](Cyclic.md) · [Checks](check.py) · [Transcript](results.txt)

Conserving total load and having no absolute clock origin are different requirements. A detector that conserves load can read the body at a specified clock angle without waiting for a rare bin. A detector also invariant under independent shifts of that clock loses all single-copy interference between different momenta. Two matched cells permit an invariant comparison, using only their relative phases. The last section separates an admissible measurement from a mechanism that writes a pointer.

## 1. System, conventions and restrictions

All loads below are dimensionless squared expansion frequencies in the relative-rotor convention. Write $S$ for a source load operator with value $k$, $A$ for a body load with eigenvectors $|j\rangle$ and values $a_j$, and $P$ for integer clock momentum. Put

$$
G=A+P^2,\qquad C=S+G.
$$

A common scale $\Omega$ gives the positive expansion generator $\Omega\sqrt C$. Commuting with $C$ is equivalent to commuting with this generator. We use the nonnegative clock-momentum branch and a finite cutoff containing all occupied modes. A restriction to strictly positive momenta works too. Degeneracy between $p$ and $-p$ matters if both branches are allowed.

In the shell $C=E$ set $s=E-k$. Let $J_s$ be the set of body labels with an allowed clock value $p_{sj}=\sqrt{s-a_j}$. Write

$$
W_s|j\rangle=|j,p_{sj}\rangle,\quad j\in J_s,\qquad
D_s(\phi)|j\rangle=e^{ip_{sj}\phi}|j\rangle .
$$

Thus $W_s$ maps the admissible body span isometrically onto the $G=s$ subspace. The state there is $W_s\rho_s W_s^\dagger$. The input can be pure or mixed. Operations below act as the identity on the source. They do not see coherences between orthogonal source labels after tracing the source. Each fixed-$`k`$ statement extends by averaging over their probabilities.

**Potential shortcut.** A measurement of $G$ infers $k=E-G$ on this shell even without touching the source. Measuring clock momentum can also give away a hypothesis. To isolate the phase information, use a detector whose diagonal response is the same on both preparations and compare to dephasing the paths with every diagonal probability unchanged. The phase witnesses below pass that check. They are designed for that test, without a claim that general invariant measurements are unable to read the load.

## 2. A common, load-preserving detector

Let $`\{F_r\}`$ be any body POVM, $\sum_r F_r=I$. For the clock define the unnormalized angle vector $|\eta_\phi\rangle=\sum_p e^{-ip\phi}|p\rangle$. The angle POVM uses $`|\eta_\phi\rangle\langle\eta_\phi|\,d\phi/(2\pi)`$. A discrete set $\phi_\ell=2\pi\ell/L$ weighted by $1/L$ works if $L$ exceeds the momentum span. Let $\mathcal D_G(X)=\sum_s\Pi_s X\Pi_s$ pinch in the spectral projectors of $G$. Equivalently average $e^{iuG}Xe^{-iuG}$ over a full period for integer loads.

Use the **same seed** for every source,

$$
M_r(\phi)=\mathcal D_G\left(F_r\otimes|\eta_\phi\rangle\langle\eta_\phi|\right).
$$

It is a POVM for every fixed $\phi$. Positivity follows from pinching. For the sum over $r$, the body identity forces equal $j$ in a surviving entry. Equal $G$ then forces equal $p$, by the choice of branch. Thus $\sum_r M_r(\phi)=I$. If both signs of a nonzero momentum are included, first resolve the branch or make the angle seed block diagonal in that sign. The displayed normalization need not hold for a coherent two-branch seed.

The compressed matrix is $W_s^\dagger M_r(\phi) W_s=D_s(\phi)^\dagger F_r D_s(\phi)$ restricted to $J_s$. Hence

$$
\Pr(r\mid\phi,s)=\mathrm{Tr}\left[F_r D_s(\phi)\rho_s D_s(\phi)^\dagger\right].
$$

There are two operational readings.

* With a joint measurement $`\{M_r(\phi_\ell)/L\}_{r,\ell}`$ the angle label is uniform. Conditional body statistics have the displayed form. Forgetting the angle averages the phases away for different $p$.
* With an apparatus configured for one $\phi$, the normalized $`\{M_r(\phi)\}_r`$ reads that same conditional law directly. Its setting is a coherent coupling between different body and clock momenta inside degenerate load sectors. This does not mean a passive detector waited for the clock to pass $\phi$.

The two-mode choice $F_\pm=(I\pm X)/2$ has diagonal response $1/2$ at every allowed body label. For a balanced pure state with amplitudes $(1,e^{i\zeta})/\sqrt2$ its output contrast is $\cos(\zeta+(p_{s1}-p_{s0})\phi)$. The incoherent input gives zero contrast. Although $M_r$ commutes with $G$, it generally fails to commute with $P$. It supplies a convention for the clock origin.

### Pointer dilation

For a finite POVM above, adjoin a pointer with orthogonal labels of the same load and a ready state $|b\rangle$. The map

$$
|\psi,b\rangle\longmapsto
\sum_r \sqrt{M_r}|\psi\rangle\otimes|r\rangle
$$

is an isometry on the ready subspace. Every square root preserves each $G$ sector. Within each finite sector extend an orthonormal basis of this isometry to a unitary, and take their direct sum. The resulting single unitary preserves $C$ and acts trivially on the source. Final pointer projectors commute with its free load. This proves implementability as a symmetry-preserving operation given those couplings and the degenerate memory. It does not specify how the free constraint performs that operation.

## 3. What the absence of a reference forbids

A global phase or change of the parameter generated by $C$ is already immaterial on the shell. Independent shifts of the clock angle by $e^{i\chi P}$ are a stronger condition. In the paired-rotor model the determinant angle is already relative within its pair. Treating *its* independent shifts as unobservable is a further restriction on apparatus or preparation.

Suppose the pointer starts invariant under a shift representation, the readout unitary commutes with the combined shift, and the recorded pointer effects are themselves invariant. Moving the shift through the unitary and tracing out the pointer proves that each effective outcome operator on the input commutes with $P$. This also follows for a sequence of such operations by composing them. Consequently every outcome has the same probability on a state and its $P$-dephased version. With an independent unknown clock origin, interference between distinct momenta cannot be recovered from one copy. Within a $G$ shell this leaves only equal-$`a_j`$ coherences. An angle label that itself transforms under the shift is a covariant label, and using it as an absolute number requires an origin.

This obstruction concerns phase readout. It leaves momentum and total-load information intact. It also applies if each copy of a multicell experiment carries an independent, fully unknown origin and the detector must respect each independent shift.

## 4. An invariant comparison of two cells

Two cells can have a common unknown origin. The symmetry now requires commutation with $P_1+P_2$. Use two identically prepared copies conditional on the same source class. One implementation has two complete copies of the source, body and clock with matched $k$, each in the $E$ shell, so the combined load is $2E$. Sharing just one source while duplicating its other factors would instead give $k+2(E-k)$ and generally spoil the fixed expansion. Matched preparation is an additional resource. This is not a procedure for copying an unknown quantum state.

### Relative angle and sign parity

Take two copies of the balanced two-mode pure state above and put $d_s=p_{s1}-p_{s0}\ne0$. Measure at both clock angles with the $X$ body seed, retaining just their angle difference $\Delta$ and product $y=\pm1$ of the two body signs. Average both clock angles over a common offset. Equivalently average the effect under $P_1+P_2$ after pinching in $G_1$ and $G_2$. These generators commute. For a continuous angle difference,

$$
\Pr(y,d\Delta\mid s)=
\frac{d\Delta}{4\pi}\left(1+\frac y2\cos(d_s\Delta)\right).
$$

Here $d\Delta$ denotes the integration element. The common-origin average of the two cosines' product is $\cos(d_s\Delta)/2$ and both individual means vanish. A discrete version replaces $d\Delta/(2\pi)$ by $1/L$ for $L$ greater than twice the momentum span. The unknown common phase $\zeta$ cancels. Averaging the two origins independently gives no contrast.

### A unit-contrast comparison with a success flag

For the two-mode case project first on **different body labels**, without recording their order. If the initial pure state has weights $w_0,w_1$, the event has probability $2w_0w_1$. On that event the state is

$$
\frac{|u_s\rangle+|v_s\rangle}{\sqrt2},\qquad
u_s=(0,p_{s0};1,p_{s1}),\quad
v_s=(1,p_{s1};0,p_{s0}).
$$

The common phase cancels. Both alternatives have the same total clock momentum, each local load remains $s$, and each body label occurs once. The superposition is therefore invariant, up to a global phase, under a common shift of the two clocks and under common rephasings of either body label. The differing-label projection must be coherent. Reading both labels and discarding their order afterwards destroys the interference.

Let $J=|1\rangle\langle1|$ on the body and apply $D=\exp(i\delta P_1-i\beta J_1)$ on the first cell. Then measure the swap of the two body-clock cells. For exact conservation of the two loads separately use

```math
B=\sum_s\Pi_s^{(1)}\otimes\Pi_s^{(2)},\qquad
S_0=B\,\mathrm{SWAP}+(I-B),\qquad Z=D^\dagger S_0D .
```

$S_0$ is an involution because swap preserves the equal-load subspace. It commutes with each $G_i$ and total clock momentum. On the promised input the equal-load condition always holds. $D$ preserves these symmetries too. Write $F$ for the differing-label projector. It commutes with $Z$, so the three projectors

$$
P_{\rm other}=I-F,\qquad P_\pm=F(I\pm Z)/2
$$

describe one common apparatus. The contrast on the retained event is

$$
\langle Z\rangle_{F,s}=\cos(d_s\delta-\beta).
$$

For two candidate signed gaps $d_0\ne d_1$, choose the **same** settings for both inputs,

$$
\delta=\pi/(d_1-d_0),\qquad \beta=d_0\delta .
$$

The retained sign is then deterministically plus for the first gap and minus for the second. With balanced inputs the retained probability is $1/2$, so guessing on all other events gives equal-prior success $3/4$. With $r$ independently prepared matched pairs of the same class, the probability of no retained sign is $2^{-r}$ and guessing there gives error $2^{-r-1}$. These are model probabilities. No direct source interaction is used.

For an identical product of mixed two-mode states $\rho_s$ with both diagonal entries positive, the retained contrast is multiplied by $`|(\rho_s)_{01}|^2/[(\rho_s)_{00}(\rho_s)_{11}]`$. This follows by inspecting the off-diagonal density entry between $u_s$ and $v_s$. An incoherent order gives a fair sign. This test measures the phase relation of the two cells. A shared classical random origin can remove the individual single-cell phases while retaining that relation. The settings $\delta,\beta$ and ability to exchange the two cells coherently are physical inputs. No absolute angle, source-conditioned choice of settings or random observation time is needed.

The [collective comparison](Cyclic.md) uses all available copies together. For two distinct nonzero gaps, equal priors and balanced inputs, its error with $m$ copies is $2^{-m}$. This is optimal among common-shift invariant detectors with identical response to each corresponding incoherent string in the two classes.

## 5. Can the apparatus actually write its record?

For the three projectors just obtained, equip the memory with four equal-load states $b,{\rm other},+,-$. Denote by $X_{br}$ the transposition of $b$ with the record label $r$, leaving the two other states unchanged. Then

```math
U_{\rm write}=\sum_{r\in\{{\rm other},+,-\}} P_r\otimes X_{br}
```

is a Hermitian unitary. It commutes with the two free loads, total clock momentum, and the pointer load. From a blank it writes the outcome without measuring the source. The operation can equally be specified by the projector $K=(I-U_{\rm write})/2$ since $e^{-i\pi K}=U_{\rm write}$.

**No free dynamical write on the original exact shell.** On every state supported in a single $C=E$ sector, the free generator $\Omega\sqrt C$ acts as a scalar. A fixed pointer's unconditional probabilities cannot evolve from ready to written in the expansion parameter. An operation that commutes with the constraint is an allowed symmetry-preserving map, but its implementation does not follow from free evolution. If a pulse proportional to $K$ is applied, its coupling and timing are supplied. Adding $K$ to the constraint changes the model.

### Explicit stationary history in an enlarged model

There is a precise way to display the missing interaction. Let $C_0$ denote both complete copies with the pointer, having fixed free load $E_0$ including any constant pointer load. Add two further rotors with momenta $P_A,P_B$ and consider the **new** nonnegative constraint load

$$
C'=C_0+2K+P_A^2+P_B^2 .
$$

All terms commute. For any input $\Phi$ including a ready pointer with $C_0\Phi=E_0\Phi$, take the normalized state

$$
|\Xi\rangle=(I-K)|\Phi\rangle|1,-1\rangle_{AB}
+K|\Phi\rangle|0,0\rangle_{AB}.
$$

It is an eigenvector of $C'$ with eigenvalue $E_0+2$, and of $P_A+P_B$ with eigenvalue zero. Conditional on the **difference** $\tau$ of auxiliary angles the state of cells and pointer is

$$
e^{i\tau}(I-K)|\Phi\rangle+K|\Phi\rangle
=e^{i\tau} e^{-i\tau K}|\Phi\rangle .
$$

At $\tau=0$ the pointer is blank. At $\tau=\pi$ it contains the sign or the other-event label. On this two-mode auxiliary span the orthogonal phase basis $(|1,-1\rangle\pm|0,0\rangle)/\sqrt2$ gives these two alternatives with probability one half each. Both basis vectors carry zero total charge. To express the joint phase and pointer observation as a Dirac effect, pinch the product of the two projectors in $C'$ as in Section 2. The statistics on $|\Xi\rangle$ do not change. This joint observation is distinct from reading the pointer alone, whose unconditional distribution is stationary.

The enlargement supplies an interaction, two additional rotors, a degenerate pointer and a particular correlated history. They have to be counted, including any change of the rotor normalization in the geometric reduction. This construction exhibits consistency of the record correlations with a fixed load in that enlarged model. It gives no automatic mechanism for preparing that history or for irreversibly latching a prediction. The two auxiliary alternatives do not by themselves define an arrow of time.

## 6. Reproduction and scope

Run `python -B check.py` with NumPy and assertions enabled. The example uses two complete fixed-load cells and a common detector. The script checks positivity, normalization, invariance, single-origin erasure, the relative parity correlation, sign contrast with and without order coherence, pointer unitarity and the two auxiliary phases. The numerical checks accompany the written argument. No hardware or Lean certification is claimed.
