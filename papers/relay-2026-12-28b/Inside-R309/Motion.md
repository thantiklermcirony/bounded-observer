# Does sending an answer back select one law of motion?

Daniel John Murray · Bounded Observer · R309 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](motion.py) · [Results](motion.txt)

**No for two explicit reciprocal tests.** Two finite devices answer the same late question optimally and deliver an independent reply bit with certainty. Their low momentum spectra differ. Even a common reversible mirror returning an arbitrary spin intact up to a known rotation leaves a further ambiguity. One extra measurement of a stationary packet can remove it.

## 1 · The common experiment

Use the R300 writer. Juxtaposed Pauli letters mean tensor products. Set

$$
 A_1=ZY,\quad A_2=ZX,\quad A_3=YI,\quad G=XI,\quad
 \Omega=iA_1A_2A_3=YZ,\quad B=\Omega A_3=IZ.
$$

The three readers anticommute. $G$ anticommutes with each reader, $\Omega$ commutes with all three and $G$ commutes with $B$. Write $P_{i,s}=(I+sA_i)/2$ for $s=\pm1$.

The private spin starts at $\rho=(I+\sum_i A_i/\sqrt3)/4$. Each incoming sign controls $T=(I-iXX)(I-iIZ)/2$ for plus or $(-ZI)T$ for minus. For the eight three-call products $V_x$, multiplication gives $\mathrm{tr}(V_x\rho V_y^\dagger)=\delta_{xy}$. Thus interference between different histories vanishes even when the external operations between calls are coherent. The resulting spin for word $x$ is $(I+\sum_i x_i A_i/\sqrt3)/4$.

After the third call an independent internal question selects $i$. A flight uses the same translation rule in both directions,

$$
 W(k)=V e^{-ik_1A_1} e^{-ik_2A_2} e^{-ik_3A_3}.
$$

The factor $V$ acts on the spin at every site after the three conditional shifts. The lattice is a periodic cube of side five. Prepare the two transverse coordinates in uniform superpositions, start the selected coordinate at zero and undo the transverse preparation after flight. Those two momenta were zero throughout the flight. The amplitude at the point station $s e_i$ is exactly $VP_{i,s}$. This also works from either station on the way back. In particular the station reached answers the question with R300's optimal probability $(1+1/\sqrt3)/2$ for every word. Preparation and refocusing require operations across the transverse planes. A point source launched without them gives a different test.

The two-question return weights used in R289 agree for both laws. For distinct axes, $P_{i,s}P_{j,t}P_{i,s}=P_{i,s}/2$, so the first and second unnormalized trace weights are 1 and $1/2$. We require equality of specified readings. The entire table of all possible loops would fix a representation up to unitary frames.

## 2 · Both original rivals carry an independent reply

Take $0<\theta<\pi/2$ and compare

$$
 V_0=e^{-i\theta G},\qquad V_1=e^{-i\theta B}.
$$

Each reached station records arrival, stores the incoming spin locally and sends a spin back. The same operations work without knowing which of the two dynamics is in force. Let

$$
 L_1=L_2=GB,\qquad L_3=B.
$$

For each $i$, $L_i$ commutes with $A_i,V_0,V_1$. The joint eigenspaces of $A_i,L_i$ are lines, by the zero traces of $A_i,L_i,A_iL_i$. For a reply sign $b$ prepare the line with $A_i=-s$ and $L_i=b$. The return displacement is certainly $-s$ and the sender reads $b$ perfectly via $L_i$. Both stations can hold independent reply instructions. The sign report and the reply are available on the same trial. No information travels back on a separate wire.

Storing the full spin takes four local dimensions. There is a sharper answer. Count all station storage left after deterministic return, for a given click and a fixed reply instruction. Exclude only those two fixed labels. The station starts pure, acts reversibly and sends one spin back. Its operation must work for both laws without being told which one applies. The sender gets just the returned spin. **The least storage dimensions on the three axes are 3, 3 and 2.**

Indeed for each law, deterministic return requires the outgoing spin to lie in the two-dimensional opposite sign space. The two replies need orthogonal supports there, each a line, since the final on-site unitary preserves inner products. For every word the conditional arriving spin is $V_j P_{i,s} V_j^\dagger/2$ under law $j$. This follows by sandwiching the written state with the sign projection. Isometry then requires at least two retained dimensions. The count concerns a single reached station, with a recorded click, no pre-shared entanglement and the sign of the reply supplied independently.

* For either transverse axis the arriving subspaces are $`V_j\,\mathrm{ran}(P_{i,s})`$. They span three dimensions and share one. The overlap matrix is the compression of $V_0^\dagger V_1$ to the initial sign. It equals $`\cos^2\theta\,I+\sin^2\theta\,GB`$ there, with eigenvalues $1,\cos(2\theta)$. The shared input line forces the outgoing line for a given reply to be identical in both laws. Its private storage must therefore hold the three-dimensional span. Storing that span isometrically and sending the common line above attains three.
* On axis three the arrivals span four dimensions. The compression is $\cos\theta$ times the restriction of $V_1$ to the initial sign. For the common outgoing line above four storage dimensions are necessary. A different operation attains two. Let $u$ be a unit vector of opposite sign with $IX$ eigenvalue $b$. For every $x$ of the incoming sign define the **same linear map** by

$$
 V_0 x\longmapsto u\otimes x,\qquad
 V_1 x\longmapsto V_1^\dagger u\otimes V_1 x .
$$

Here the second factor is the two-dimensional original sign space. Both rules are isometric, and cross inner products agree because $\langle u,V_1^\dagger u\rangle=\cos\theta$. The map thus extends to a local unitary with initialized storage. After return the spin is $V_0u$ or $u$. Both give $IX=b$, independent of which station was reached.

For the continuous momentum symbols put $k=hp$, $\theta=hm$. The first derivatives at $h=0$ give generators $A(p)+mG$ and $A(p)+mB$, with $A(p)=\sum p_i A_i$. Their squared energies are respectively $|p|^2+m^2$ and $p_1^2+p_2^2+(p_3\pm m)^2$. The whole plane $p_3=0$ agrees. A continuum experiment would need a family of arrays sampling the required momenta. The finite local game does not select a gap.

## 3 · What a common coherent mirror forces

Forbid station storage and require a single spin unitary at each station to return every arriving spin deterministically under either law. The two incoming sign ranges must coincide, since a unitary must map each onto the same opposite sign space. Thus $V_0^\dagger V$ commutes with every $A_i$. The commutant is the span of $I,\Omega$ because on each two-dimensional $\Omega$ sector the readers generate the full matrix algebra and $\Omega$ distinguishes the sectors. Up to a global phase the entire ambiguity is

$$
 V=V_0 Z_\beta,\qquad Z_\beta=e^{-i\beta\Omega}.
$$

This excludes $V_1$. It also gives a new exact rival. Use the **same** mirror $D=G V_0^\dagger$ for every $\beta$. Since $Z_\beta G Z_\beta=G$, the complete return matrix for path $s$ is

$$
 V P_{i,-s} D V P_{i,s}=V_0 G P_{i,s}.
$$

The mirror works coherently for superpositions and references. With no path record the sum returns the entire spin up to $V_0G$. A station can also use $G\Omega^b V_0^\dagger$ for $b=0,1$. For a test input in one sign space with equal weights on the two $\Omega$ sectors the two returned spins are orthogonal. This uses a different preparation from the three-bit score.

For $\beta=hc$ the limiting generator is $A(p)+mG+c\Omega$. Squaring gives $m^2+(|p|\pm c)^2$ because $\Omega A(p)$ has eigenvalues $\pm |p|$. Even this rotationally symmetric splitting survives the perfect echo. These are limits of the logical flight, separate from the spectrum of the clock below.

## 4 · A finite test without momentum extrapolation

Use a uniformly mixed spin and **omit the mirror**. Let $R_i$ be the probability of returning after two free flights on axis $i$. In another preparation use a maximally entangled spin and independent reference, with all three momenta zero. Let $\gamma$ be the probability of the original Bell result after one flight. This additional probe requires reference access outside the writer.

Write $\tau=\mathrm{tr}/4$, $v=\tau(V)$, $`\|X\|_2^2=\tau(X^\dagger X)`$. The Bell amplitude is $v$. The return contributions from the two signs have orthogonal final ranges. Splitting $V$ into diagonal and off-diagonal blocks of $A_i$ therefore gives

```math
 R_i=\left\|\frac{V-A_i V A_i}{2}\right\|_2^2,\qquad
 1-\gamma-R_i=\left\|\frac{V+A_i V A_i}{2}-vI\right\|_2^2.
```

Thus equality $R_i=1-\gamma$ on all axes forces $V-vI$ to anticommute with every reader. Conversely that condition suffices. Multiplying by $G$ identifies this anticommuting space as $`G\,\mathrm{span}\{I,\Omega\}`$. For finite errors, the squared distance of $V-vI$ to that space is at most $\sum_i(1-\gamma-R_i)$ because conjugations by the three readers commute and each violating component is counted at least once.

| On-site law | Bell probability | First two free returns | Third free return |
|---|---:|---:|---:|
| $V_0$ | $\cos^2\theta$ | $\sin^2\theta$ | $\sin^2\theta$ |
| $V_1$ | $\cos^2\theta$ | $\sin^2\theta$ | $0$ |
| $V_0Z_\beta$ | $\cos^2\theta\cos^2\beta$ | $\sin^2\theta$ | $\sin^2\theta$ |

Within the common mirror class a Bell probability equal to the reference value $\cos^2\theta>0$ forces $\beta$ to be a multiple of $\pi$. The reference value also follows from one free return in that class. For a differentiable family starting at identity and passing the equality at every sufficiently small step, differentiation forces the centered on-site generator to anticommute with all velocities. Its square is scalar. One coarse step alone cannot fix a logarithm or a continuum law.

## 5 · Keeping the question and clock inside

A qutrit outside the source algebra starts at zero. After writing, apply a three-point Fourier transform and use its retained label as control, without recombining the labels. The choice is uniform even conditional on any preceding source filter. The three effects pulled back to the initialized input space are each $I/3$, precisely the R306 criterion. All channels of access during writing exclude the choice register and clock. Three fixed writer calls can include coherently compiled external tests. Continuous intervention on a freely evolving apparatus that could later read its own schedule is outside this restriction.

Every flight and station action above has a finite local circuit. A conditional shift moves equal numbers of spin components in opposite directions and can be implemented by adjacent swaps and an on-site relabelling. Transverse transforms can be decomposed by eliminating entries using two-coordinate rotations along each line. Copy the retained control label to local qutrits by nearest-neighbour controlled additions before flight. Keep those copies. No reply travels in them.

For an autonomous endpoint implementation serialize the gates $U_0,\ldots,U_{L-1}$. Move one cursor along the circuit, padding by idle steps between separated gates. Distinct visit labels at the same site cost distinct clock states. In the one-cursor sector use the time-independent Hamiltonian

$$
 H=\frac{\lambda}{2}\sum_{\ell=0}^{L-1}\sqrt{(\ell+1)(L-\ell)}
       |\ell+1\rangle\langle\ell|\otimes U_\ell+\text{adjoint}.
$$

A hop and its gate occupy the same site or adjacent sites. Prefix products on the clock blocks conjugate the bare hopping path to $H$. The bare path is $\lambda\sum_j X_j/2$ on the symmetric subspace of $L$ qubits in the occupation basis. Thus both implementations have identical clock probabilities at every time, width $\lambda L$ and exact endpoint transfer at $\pi/\lambda$ up to phase. They use the same padded lengths, ports and storage dimensions. This prices the whole circuit in the one-cursor model, with separate matter and clock registers. The cursor makes a superposition of computation stages. A sharp sequence of intermediate laboratory times, arbitrary interventions during that flight, universal propagation laws and a naturally selected apparatus remain open.

The [calculation](motion.py) checks the full spatial flights and a reduced clock example. These are finite mathematical constructions using specified access, coherent preparation and a supplied local circuit. No experimental outcomes are claimed.
