# A source, clock, writer and reader in one reversible dynamics

**Daniel John Murray · Bounded Observer R537 · Finite construction and limits**  
[Implementation](device.py) · [Transcript](device.txt) · [Conversion bounds](Joint.md) · [Notebook checks](phases.py)

Can a single system carry the records and check them without an outside age label, while conserving its specified bare energy? Here is an explicit example. In one reading it runs through eight stages. In another a single stationary eigenstate gives the same conditional snapshots. In neither reading is a record left behind for free.

## 1. A clock on the inside

Use the two source distributions $\mu^-=(2,5,5)/12$ and $\mu^+=(6,3,3)/12$ of [Joint](Joint.md). Fix one sign for a run. Denote by $|j\rangle$ the target-mode vector of energy $j$ in the three-witness product. Its squared amplitude is

```math
 \beta_j=\frac{1}{729}(343,147,168,43,24,3,1)_j .
```

Use four registers with labels $(j,r,d,e)$. They hold the signal, a two-level phase reference, the spent part of the preparation and an exhaust. In gap units their energies run from zero to $6,1,3,2$ respectively. The conserved bare energy is $H_0=j+r+d+e$. We start at $(0,0,3,0)$. The indicator and a reader's notebook each have two degenerate states initially blank. A separate eight-position controller orders the gates. It does not carry the source phase.

The launch maps this energy eigenstate to

```math
 |\Psi_\mu\rangle=\sum_{i=0}^2\sum_{r=0}^1
 \sqrt{\mu_i/2}\,|i,r,3-i-r,0\rangle .
```

This is a normalized vector in the same energy space. A real reflection taking the original vector to it suffices. Seal $d$ throughout conversion and testing. Tracing it out leaves exactly the mean of the products $x_\theta R_\theta$ with uniform common phase $\theta$, since terms with equal $i+r$ survive and all others vanish. Each marginal is diagonal. The relation between them is physically present. The preparation did not draw a readable phase and pass it to the writer. A uniform mixture of phase translates is one decomposition of the reduced state.

The input occupies the three lowest modes in the signal register. If the signal is built from three actual qutrits, one may start with $|i,0,0\rangle$ and rotate that direction into the named product mode in each energy sector. Two initially blank qutrits and a chosen within-sector encoding are then part of the apparatus. Modes orthogonal to the named directions are not used. The active dimension quoted below counts the subspace used in the calculation, not the minimum number of physical levels for arbitrary hardware.

## 2. The converter and judge

Use the [optimal mass table](joint.txt) $m_{ei}$, replacing shift $h$ by exhaust energy $e=-h$. For the positive source only $e=0$ is used. On the occupied inputs the writer sends

```math
 |i,0\rangle_{j,e}\ \longmapsto\ \sum_{e=0}^{i}
 \sqrt{m_{ei}/\mu_i}\,|i-e,e\rangle_{j,e}.
```

The column masses sum to $\mu_i$ and energy is preserved. Extend this rule by a reflection within each $j+e=i$ sector. The same map acts independently of $r,d$. The ideal product has population at energies above two. These converters cannot output that ideal product exactly. They maximize the specified **internal test**, a less demanding score.

The judge uses the projector $P$ of [Clock](Clock.md) for the signal and reference. In a sector of $j+r=s$ it projects onto the direction with amplitudes $\sqrt{\beta_j}$ for the two possible values of $r$, omitting unavailable entries. It flips the indicator on this subspace and acts as identity on its orthogonal complement. Neither the exhaust nor the sealed register is inspected. The reader copies the indicator in its pointer basis to the blank notebook using a controlled flip.

The four operations preserve $H_0$ separately. For the two choices of source and their respective optimal converters, the joint pass probabilities are

| Source | Intact common phase relation | Same marginal populations with phase relation removed |
|---|---:|---:|
| Minus | 0.9328467748 | 0.7010734593 |
| Plus | 0.9737664967 | 0.6870260664 |

The second column of results is a control calculation with the clock dephased. A physical way to perform it is to correlate $r$ with an additional blank degenerate bit through a controlled flip and withhold that bit. The dephased control therefore changes the resource count. Neither the ideal circuit nor the control establishes that a real device is isolated.

## 3. One step, eight positions

Let $G_0,G_1,G_2,G_3$ denote launch, conversion, comparison and copying. The next four gates are their inverses in reverse order. Define

$$
 T=\sum_{s=0}^{7}|s+1\bmod 8\rangle\langle s|\otimes G_s .
$$

This fixed unitary commutes with $H_0$ and satisfies $T^8=I$ on the entire indicated space, since the product around the cycle at any starting position is the identity. There are 15 tuples in the bare-energy-three sector. Two bits and the controller give $15\cdot4\cdot8=480$ active dimensions. The implementation multiplies the full matrices, checks the period and verifies that the two marks agree at position four. This gives a finite model admitted by the [One Law representation](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) on taking the matrix journeys with adjoints and trace weights. It does not select the gates from the law.

A time-independent Hamiltonian can realize the step. On the eigenprojection of $T$ with eigenvalue $e^{2\pi i j/8}$ assign $K$ the value $2\pi((-j)\bmod8)/8$. Then $[K,H_0]=0$, and $H=2\pi H_0+K$ has $e^{-iH}=T$ in the chosen units. On unused sectors one can complete the gates with energy-preserving unitaries. The logarithm can be nonlocal and need not have a unique spectrum. This is an existence proof for a finite autonomous interaction, with no microscopic derivation of its couplings or tick scale.

For the stationary description let $v_0$ be the bare initial register vector with both bits blank, and $v_{s+1}=G_s v_s$. Then

$$
 |\Omega\rangle=\frac1{\sqrt8}\sum_{s=0}^7|s\rangle v_s
$$

has $T|\Omega\rangle=|\Omega\rangle$ and $H|\Omega\rangle=6\pi|\Omega\rangle$. Conditioning on the controller position recovers precisely the eight snapshots. This uses the familiar idea of conditional histories, for example [Giovannetti, Lloyd and Maccone](https://arxiv.org/abs/1504.04215). The pure stationary history and a moving launch are distinct states. They agree on the indicated conditional readings, and a coherent test across controller positions can distinguish them. A conditional description does not derive the felt passage of time or the choice of the controller.

## 4. Keep another notebook and try to go back

At position four let the two pure branch vectors be orthogonal with probabilities $p$ and $1-p$. Give an additional inaccessible notebook a normalized tag $e_1$ or $e_0$ controlled by the indicator. This can be included at the end of the copy gate. The return gates do not touch this notebook. Put $c=|\langle e_0,e_1\rangle|$.

**Plain reversal.** With perfectly distinct tags, the original inverse sequence returns the accessible system to its bare vector with probability $p^2+(1-p)^2$. Each branch contributes its squared probability because its amplitude on reversing to the original vector is the corresponding probability. The probabilities are 0.8747126609 and 0.9489093868 in the two circuits. With identical tags and no relative phase the probability is one.

**Best redesigned return.** Allow any unitary on the accessible registers, without a free external entropy sink. The largest probability of a specified pure return is the top eigenvalue of the reduced state. In the two-dimensional branch basis that state has determinant $p(1-p)(1-c^2)$ and trace one. The top eigenvector may be rotated to the original vector within the same energy sector. Thus the exact best return is

$$
 R=\tfrac12\big(1+\sqrt{1-4p(1-p)(1-c^2)}\big).
$$

For distinct tags this gives $\max(p,1-p)$, strictly below one when both outcomes are possible. In the minus circuit a redesigned recovery reaches about 93.28%, an improvement on 87.47%. The obstruction is the part even a redesign cannot recover.

**What the extra reader can know.** Its optimal guessing probability is $`G=(1+\|p|e_1\rangle\langle e_1|-(1-p)|e_0\rangle\langle e_0|\|_1)/2`$, by choosing the positive eigenspace for answer one. Diagonalizing this two-dimensional difference gives

$$
 (2R-1)^2+(2G-1)^2=1+(2p-1)^2.
$$

This is the two-path distinguishability trade-off expressed as return to a specified pure state. Compare [Bera and colleagues](https://arxiv.org/abs/1503.02990). [Clock.lean](Clock.lean) checks the scalar identity and the separate orthogonal-tag bound. The spectral reduction is on paper. [Numerical checks](phases.txt) vary the notebook overlap over 1,004 examples.

Keeping a branch somewhere and having access to it for controlled recovery are different. A controller able to use the extra copy may move the branch information into other available degrees of freedom. Then those degrees must be included when asking for full return. [Renew](Renew.md) addresses the different question of restoring just a nonorthogonal source while a specified coarse mark survives.

## 5. Can a reader consult that notebook without knowing the stage?

There are two different clocks in this construction. The two-level reference supplies a relative phase. The controller orders the gates. The first comparison conserves the bare energy $H_0$. Reading a register at a chosen controller position already presumes access to that position. Indeed, an effect $E$ commuting with the full $H$ also commutes with $T$, so its expectation on a moving launch is constant. Such a reader cannot tell which position has just arrived.

Here is a sharper boundary. At position four consider the two normalized postselected branches of the notebook. A single binary effect is to guess which branch it receives, with priors $p$ and $q=1-p$. Require invariance under the whole step and keep the spent register sealed even at the start of the cycle. Concretely let $E_s=\langle s|E|s\rangle$ be the diagonal controller blocks, and $\Pi$ the projector onto $d=3$. Impose $\Pi E_0(I-\Pi)=0$. The best accuracy is exactly $\max(p,q)$, no improvement on always guessing the more frequent outcome.

**Proof.** Write $V_0=I$, $V_s=G_{s-1}\cdots G_0$. Step invariance implies $E_s=V_s E_0 V_s^\dagger$ even if there are other controller coherences. Pull the two normalized branches back through $V_4^\dagger$, giving orthonormal vectors $u,v$. The bare state is $`b=\sqrt p\,u+\sqrt q\,v`$. Put $`\chi=\sqrt q\,u-\sqrt p\,v`$. The notebook projection pulled back through the copy and judge acts on a blank tape by selecting $P$ or $I-P$ and leaving the tape blank. The first two gates never touch it. Thus both pulled-back vectors have blank tape. At energy three with $d=3$ there is only one blank-tape direction, $b$. Consequently $\Pi\chi=0$.

With $a=\langle b|E_0|b\rangle$ and $c=\mathrm{Re}\langle b|E_0|\chi\rangle$ the accuracy is exactly

```math
 q+p\langle u|E_0|u\rangle-q\langle v|E_0|v\rangle
 =q+(p-q)a+2\sqrt{pq}\,c .
```

The seal makes $c=0$, proving the claim. A constant answer attains it. The result is about the ensemble of two branches. It does not assume that an unchanged coherent superposition secretly contains a classical choice.

**How much access suffices?** Allow $`\|\Pi E_0(I-\Pi)\|\le\delta`$ at the launch block only. Then $|c|\le\min(\delta,\sqrt{a(1-a)})$ by $E_0^2\le E_0$. For $t=\min(\delta,\sqrt{pq})$, the sharp accuracy is

```math
 \tfrac12+\tfrac{|p-q|}2\sqrt{1-4t^2}+2\sqrt{pq}\,t .
```

For fixed nonnegative $c$, maximize the linear term in $a$ at the appropriate root of $a(1-a)=c^2$. The resulting function increases to $c=\sqrt{pq}$. A rank-one projection with this diagonal and off-diagonal $t$ on $b,\chi$ and zero elsewhere attains the optimum. Extend by the diagonal blocks $V_s E_0 V_s^\dagger$. This effect commutes with the step and with $H_0$, hence with the specified $H$. It can depend on the entire preparation. Stronger restrictions at other positions need separate analysis. A perfect read in this class needs launch coupling at least $\sqrt{pq}$. With step error $`\|[E,T]\|\le\epsilon`$, four applications of the triangle inequality increase the upper bound by at most $4\epsilon$.

The [matrix replay](device.py) constructs these readouts in both devices. The stronger seal is an additional physical restriction. It pinpoints a resource hidden in the words “read the notebook”. A timed local read, an invariant read allowed to undo the preparation and a permanently sealed invariant read answer different questions.

## 6. Where the construction stops

The stationary and moving models both start with highly specified registers and couplings. The isolated path, two energy standards, blank slots, scalar product, amplitude table, conservative interaction, choice of target and readable controller all matter. The energetic cost here is a finite population and a restriction on allowed operations. There is no derived thermal reset bill. A finite pure return is purchased by retracting the marks or by accepting a lower probability of success. The calculation establishes mutual compatibility under explicit assumptions. It leaves the selection of the physical dynamics open.
