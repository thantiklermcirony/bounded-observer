# When a clock score fixes which messages can get through

**R41 · Follow-up to [R40, pages 2–5](https://thantiklermcirony.github.io/bounded-observer/records/Inside-SharedMotion/Shared-motion.pdf) · Daniel John Murray · 23 December 2026**  
[Finite proof](ClockMessage.lean) · [Compiler audit](ClockMessage-log.txt) · [Direct check](message.py) · [Results](message.txt) · [Replay](verify.py)

## A consequence of the same physical motion

Take the exact R40 model at three-to-one odds. Keep the same device and time. Change only what the referee prepares and reads. What does *maximal halfway clock agreement* force about a second use, receiving a new fair bit on the tested pair?

| Dynamics maximizing the mean midpoint clock score | Best clock score | Optimal bit readout from Z into XY | Optimal bit readout from X into YZ |
|---|---:|---:|---:|
| Any static three-site generator | 25/32 | 83.0719% | 83.0719% |
| Only one- and two-site terms | 21/32 | 50% | 100% |
| Reflected pairwise winner | 21/32 | 100% | 50% |

This holds for **every exact maximizer in each class**. Both cuts remain readable for the first class. One cut becomes silent for each pairwise maximizer. The two trials use different preparations and are scored separately. XY and YZ share a site. These scores do not measure simultaneous communication between two disjoint laboratories. There is no claim here about general pairwise dynamics away from the optimum.

## What the receiver can use

Use three qubits, no changing controller, no other evolving system and a fixed Hermitian generator $F$. The time unit gives $U(t)=e^{2\pi i t F}$. As in R40, both final checks are perfect, so up to phase $U(1)=iZ_XZ_YZ_Z$. Write $V=U(1/2)$. A clock check chooses XY or YZ privately with probability one half, purifies that pair's diagonal state with weights $(3,1,1,3)/8$ against an untouched reference, and sets the idle site independently uniform. Compare the returned record to the purification acted on by $\exp(i\pi Z\otimes Z/4)$.

In a message trial fix the receiving pair and send the bit on the remaining site using the two sign basis states equally. Independently pick a known label $s$ preparing a pure state $\psi_s$ of the pair. The mean local density matrix must be the same diagonal state $\rho$ as above. The receiver gets $s$ and the returned pair only. The winning score optimizes both this decomposition and the local decoding measurement. The average global input is $\rho\otimes I/2$ in the corresponding site order, just as for the clock trial. The device receives no separate flag.

## 1. Equality leaves only a few gates

Within each parity sector the eigenvalues of $V$ are the sector phase $e^{i\pi\sigma/4}$ times a sign. R40 writes the diagonal of $V$ as a convex combination of permutations of those eigenvalues within their sectors. Idle flips are forbidden by parity. Each permutation therefore gives a four-component amplitude vector, and the score is the squared norm of the average vector. 

Strip fixed row phases, include the averaging factor and use the row order $(L+,R-,R+,L-)$. Set the first sign to $+1$ by a common sign convention. Encode the signs on the seven other words in order $++-,+-+,+--,-++,-+-,--+,---$ as the seven bits of $k$ from **least** to most significant, one meaning a minus. Pairwise motions have an even number of minuses because the signed sum of integer lifts is $-2$. This is a relaxation, sufficient for the upper bound. Every even assignment can also be lifted to the exact sum by adding a suitable even integer to the first lift.

The only maximizing sign choices, modulo common sign, have the following row numerators. Divide by 16 for the amplitude vectors.

| Class | k | L+ | R− | R+ | L− |
|---|---:|---:|---:|---:|---:|
| All | 16 | 8 | −6 | 8 | −6 |
| All | 73 | 6 | 8 | 6 | 8 |
| Pairwise | 20 | 8 | −6 | 2 | −8 |
| Pairwise | 48 | 2 | −8 | 8 | −6 |
| Pairwise | 65 | 8 | 2 | 6 | 8 |
| Pairwise | 72 | 6 | 8 | 8 | 2 |

Every displayed vector including its negative is distinct within its class. Equality in the convex bound requires every permutation with positive weight to attain the maximum and have the identical vector, by the variance identity. Therefore the same signed assignment occurs throughout. All diagonal entries of $V$ have modulus one. Unitarity now forces every off-diagonal entry to vanish. This is a statement about the midpoint gate. Different generators can give the same gate.

## 2. The bit score

For a diagonal midpoint gate, fix the cut and let $D_+,D_-$ be its conditional diagonal gates on the pair for the two idle signs. The optimal discrimination probability for equiprobable pure outputs with overlap $z$ is $(1+\sqrt{1-|z|^2})/2$. This follows from the two nonzero eigenvalues of the difference of the pure state projectors, with the identical-state case obtained by continuity.

For label $s$ the overlap is $\langle\psi_s|D_+^\dagger D_-|\psi_s\rangle$. The upper hemisphere $\sqrt{1-|z|^2}$ is concave on the unit disk. Jensen's inequality bounds the mean by substituting $\mathrm{tr}(\rho D_+^\dagger D_-)$. This is attained. Take four equally likely state vectors with components $\sqrt{\rho_{jj}}\exp(i\pi sj/2)$, $s,j=0,1,2,3$. All have the same populations, hence identical overlap, and their average gives $\rho$. If the idle sender instead used arbitrary qubit states, tracing out the idle site would retain only their populations. The two extreme signs already maximize the output distance.

Writing the seven signs as $b,c,d,e,f,g,h$, the overlap magnitudes are $|x|/8,|y|/8$, where
$$
x=-3b-3gh+cd+ef,\qquad y=-3e-3dh+cg+bf .
$$
The first two rows of the table give $x^2=y^2=36$, hence success $1/2+\sqrt7/8$. Pairwise rows give one square 64 and the other zero. That proves the claimed scores. If the receiver prepares only known basis states, all six gates instead give chance performance on both cuts. Having a coherent preparation and knowing the label matter.

## 3. A stability check at an exact endpoint

Suppose the midpoint score is within $\epsilon$ of its class maximum. In the signed list of permutation vertices let $\gamma$ be the gap to the next lower score and $d^2$ the minimum squared distance between distinct winning amplitude vectors. Exact integer enumeration gives $(\gamma,d^2)=(1/8,25/16)$ in the unrestricted class and $(1/32,5/16)$ in the pairwise class.

For $\epsilon<\gamma$, put $b_0=\epsilon/\gamma$. At most $b_0$ of the permutation weight is off the winning set. The total variance of amplitude vectors is at most $\epsilon$. If the winning set has mass $w$ and the largest winning atom has mass $m$, the pairwise formula for variance gives $\epsilon\ge d^2(w^2-\sum_{\rm win} p_i^2)/2\ge d^2 w(w-m)/2$. Thus at least $1-\eta$ of the weight is on one winning gate $`V_*`$, where
$$
\eta=b_0+\frac{2\epsilon}{d^2(1-b_0)} .
$$
Since the diagonal of $V$ is this same average, $`\mathrm{Re}\,\mathrm{tr}(V_*^\dagger V)\ge 8(1-2\eta)`$ and $`\|V-V_*\|_F^2\le32\eta`$. The average input density has largest eigenvalue $3/16$. For every allowed message preparation the mean difference in any decoding success is at most $\sqrt{6\eta}$ by the pure-state distance bound and Cauchy–Schwarz. Taking the optimum on both sides preserves the bound. The same winning gate controls both cuts. This bound is conservative. It still requires an exact final gate. Page 6 of R40 explains why the endpoint assumption is delicate.

## What has been checked

Lean evaluates all 128 signed patterns at the kernel level, establishing the score ceilings, necessary maximizing patterns and squared overlaps. It checks example winners. The quantum reduction, convex equality argument, discrimination formula and stability estimate are written proofs. Run `python -B message.py` with NumPy for the exact score gaps, signed-vector separation and 1,024 direct phase-labelled output checks. Run `python -B verify.py --lean` to recompile with Lean v4.37.0-rc2 and compiled Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on the library path. Omit `--lean` to verify the saved reports and rerun the numerical comparisons alone. No hardware test has been performed.

A general clock and message inequality is discussed in the separate programme audit. Here the stronger conclusion follows from a single fixed generator, a particular endpoint and saturation of the overlapping tests.

## 4. A hidden selector breaks the directional inference

One extra bit is enough. Prepare a private classical register $M$ with probabilities $r,1-r$, independent of the choice, bit and receiver. Use a fixed Hamiltonian block diagonal in $M$ with blocks
$$
 F_L=(Z_X Z_Y+Z_Z)/4,\qquad F_R=(Z_X+Z_YZ_Z)/4.
$$
Each term touches at most two **data** sites. Counting the selector itself, a controlled pair term acts on three sites. This is a counterexample for the relaxed model allowing an additional control. It does not settle the class of two-site interactions counted over all four physical qubits.

Both blocks finish at the same gate $-P$, so the selector is restored and decoupled there, even for a coherent initial selector. At halfway the unrevealed register mixes two maximizers. It keeps the same marginal but can correlate with the output. The local clock scores are $Q_L=r+(1-r)5/16$ and $Q_R=(1-r)+5r/16$, keeping the mean at $21/32$.

For the left cut the $F_L$ branch makes the returned pair independent of the remote bit. Its contribution cancels from the difference of the two possible density matrices. The $F_R$ branch allows perfect discrimination with the four phase-labelled inputs above. Trace distance is therefore at most $1-r$ and the bound is attained. The right cut exchanges the weights. Thus
$$
 S_L=1-r/2,\qquad S_R=(1+r)/2.
$$
At equal weights both clock scores are $21/32$ and both bit scores are $3/4$. The apparatus presents the same mean clock score and the same final operation as the original pairwise winner, while both cuts carry information. The *separate* clock scores expose it. An experiment that retains only the mean has discarded exactly the check it needs.

[Hidden selector calculation](selector.py) · [Replayed values](selector.txt). The arithmetic here is written and numerically checked. It is outside the 128-pattern Lean classification.

## 5. Can the same selector be built with genuinely pairwise terms?

**A no-go result for that particular construction.** Include a fourth qubit in the two-site limit. Permit arbitrary coupling to it and no restriction on the energy scale. Demand an exact controlled midpoint unitary with an XY-perfect winner in one selector state and a YZ-perfect winner in the orthogonal state, allowing either overall sign on each. Keep a common exact final operation $iP\otimes I$ after shifting the global phase. No such time-independent Hamiltonian exists. The selector need not be conserved during the run.

Here are the details. In a selector basis the stipulated midpoint unitary is diagonal. For data word $i$ its block is $e^{i\pi\sigma_i/4}\mathrm{diag}(l_i,r_i)$, with the two sign lists from the table and possible overall signs. The generator commutes with this gate and its square. Parity forbids all odd data flips. A double flip already touches two data sites, so its matrix element is scalar on the selector and independent of the spectator sign. For each pair of sites and both types of flip ($++$ to $--$ or $+-$ to $-+$), at least one spectator choice changes one of the two winning sign lists. The commutator forces the common matrix element to vanish. This finite check is included below.

The generator is therefore diagonal in the data, with blocks $d_i I+\mathbf a_i\cdot\boldsymbol\sigma$ on the selector, where the bold sigma denotes its three Pauli matrices. Here $d_i$ has sign degree at most two and each coordinate of $\mathbf a_i$ is affine in the three data signs. Let $D$ contain the words where the two signs disagree.

* If the points in $D$ span three-dimensional affine space, the generator commutes with the selector sign on those blocks, so both transverse components vanish on that spanning set. They vanish everywhere. The difference of the two conditional scalar energies is then affine. Exponentiating it at halfway would give a product of one-site phases. A product taking only sign values is a constant sign times a product of a subset of the data signs, since each single-site flip ratio is constant and equal to a sign. None of the four opposite-winner ratios has this form.
* Otherwise, put $`m_i=2\|\mathbf a_i\|`$. The ratio of the two eigenvalues of the midpoint gate is $\exp(i\pi m_i)$, so each $m_i$ is an integer, odd precisely on $D$. Since $m_i^2$ has degree at most two, $\sum_i \sigma_i m_i^2=0$. Reducing modulo four requires $\sum_{i\in D}\sigma_i=0\bmod4$. In both nonspanning cases the sum is $+2$ or $-2$.

[All eight cases](strict.txt) · [Exact integer check](strict.py). This rules out the controlled midpoint gate, including its two possible relative signs. It leaves open a different four-qubit realization of the same reduced statistics. It does not assume that identical probabilities determine a unitary.

## 6. Even a different dilation fails for a full-rank helper

The obstruction reaches beyond a selector basis. Let a single extra qubit start in **any fixed full-rank state** $\omega$, independent of the three data qubits. Retain global final evolution $iP\otimes I$ up to phase. Suppose the reduced midpoint channel on every data input is precisely a nontrivial mixture of one XY-perfect and one YZ-perfect winning gate with weights $r,1-r$, $`0<r<1`$. Even allowing general coherent dynamics and discarding the helper at midpoint, a static Hamiltonian containing only one- and two-qubit terms on the four physical sites cannot implement this channel.

**Proof.** Every basis input must come back as the same pure basis state on the data. Since both eigenvalues of $\omega$ are positive, both helper basis inputs in its eigenbasis must do this. Thus the midpoint unitary has blocks $e^{i\pi\sigma_i/4} B_i$ on the data words. The endpoint implies $B_i^2=I$. These are Hermitian unitaries. After cancelling the sector phases, testing the channel on the matrix units gives
$$
 \mathrm{tr}(B_i\omega B_j^\dagger)=r l_i l_j+(1-r)r_i r_j,
$$
where $l_i,r_i$ are the two winning sign lists. The right-hand side is the Gram matrix of two-coordinate vectors $`(\sqrt r\,l_i,\sqrt{1-r}\,r_i)`$. Within either class defined by $l_i r_i=\pm1$, the matrices $l_i B_i$ coincide. Indeed their difference times $\sqrt\omega$ has zero Frobenius norm, and $\omega$ is invertible. Write the two common matrices as $J_+,J_-$. They are linearly independent because the displayed Gram matrix has rank two.

Two words have the same $B_i$ exactly when both signs agree. Thus the double-flip argument in section 5 again forces a generator diagonal in the data. If $J_+,J_-$ commute they are simultaneously diagonalizable. Their relative matrix has eigenvalues $+1,-1$ by independence. In this basis the two winning gates appear as the two controlled blocks up to signs, which section 5 rules out.

Otherwise both matrices are nonscalar traceless qubit involutions, so each has its own Pauli axis, with the two axes nonparallel. On every word the affine field $\mathbf a_i$ of section 5 must be nonzero and parallel to the relevant axis, since its exponential has that axis. For every pair of opposite winners at least one sign class spans the affine space of the three signs. This follows directly from the two relative-sign rows for each pair in [the exact check](strict.txt). A vector-valued affine field parallel to one fixed axis on such a set is parallel to it everywhere. This contradicts the second nonparallel class and completes the proof.

This is a statement about the **entire reduced channel**, including its action on coherences, with a specified global endpoint. Measuring just two clock scores and two bit scores does not certify that channel. A pure helper, a hidden endpoint evolution, a larger apparatus and approximate channel equality require separate analysis.

## 7. The first spectral width at which a helper can interact

**Sharp width theorem.** Take any finite auxiliary space $E$, not necessarily a qubit. Suppose $F$ consists of arbitrary terms on $E$ alone, arbitrary one- and two-site data terms, and arbitrary couplings of **one** data site at a time to $E$. No term may couple two data sites to the helper. Assume the operator identity $U(1)=iP\otimes I_E$ up to a global phase. Let $D=\lambda_{\max}(F)-\lambda_{\min}(F)$ be the **full** spectral width in turns per run. If $D<3/2$, then $F$ is a diagonal generator on the data tensored with the identity on $E$. No helper, pure or mixed, can change the dynamics. At $D=3/2$ a single auxiliary qubit can record a parity and uncompute it. The strict inequality is optimal.

**Proof.** Remove a common phase by shifting $F$ by a scalar. The operator commutes with parity and the two spectral lists lie in $1/4+\mathbb Z$ and $-1/4+\mathbb Z$. If both contain two different values, their combined span is at least $3/2$. This follows by interlacing two unit-spaced lists whose offsets differ by a half. Therefore at least one entire parity block is scalar, including on $E$.

Odd data flips vanish by parity. Each double flip comes from a data-only pair and is independent of the spectator sign and the helper. One spectator choice puts that transition in the scalar parity block. Its matrix element vanishes there, hence also on the other block. This leaves diagonal data blocks $F_{xyz}$ on $E$.

Remove each block's scalar part by subtracting its normalized trace times the identity. The surviving helper operators have the form $A+xB+yC+zD'$ because the two-site data terms were scalar on the helper. They vanish on all four words of one parity. The four sign rows $(1,x,y,z)$ on that parity are orthogonal, hence the four operators vanish. The full generator is now data-only and diagonal. In particular every inference of the three-site pairwise result applies to this larger model at widths below $3/2$, under the stated endpoint. This refers to every allowed model in that band, not to existence at every width. The pairwise winning example has width one.

**At the boundary.** On a helper qubit with sign $Z_M$ use
$$
 F=(Z_XZ_M+Z_Y+Z_ZZ_M)/4 .
$$
The extreme eigenvalues are $\pm3/4$. Multiplying the three commuting factors at the endpoint gives $-iP\otimes I_M$. Prepare $M$ in the equal superposition of its signs. Halfway through the run it is still that state if $x=-z$. If $x=z$, it is the orthogonal superposition up to a phase. Measuring the helper in that basis reads $xz$ without error for sign-basis inputs. With no intervening measurement the final gate restores the helper and decouples it. This example proves onset of interaction, not realization of the four probabilities in section 4.

This sharp width applies to full operator reset on **every** helper input. Returning the marginal of one prepared helper, or an approximately correct endpoint, is weaker. Width here is twice the half-width used in R40. [Three supporting Lean statements](HiddenWidth.lean) check spectral separation, affine cancellation in real modules and endpoint arithmetic. [Numerical replay](width.py) · [Report](width.txt).
