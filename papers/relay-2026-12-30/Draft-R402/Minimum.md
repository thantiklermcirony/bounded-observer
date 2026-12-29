# A fastest switch forces a hidden pair

**Daniel John Murray · Bounded Observer R402 · 30 December 2026 · Written proof**

[Original switch](Cause.md) · [R398 width bound](../Draft-R398/Copies.md) · [Matrix tests](minimum.py) · [Log](minimum.txt)

Two readers start blank. In one arm both must change. In the other Alice sits out and Bob must stay blank. A hidden system may mediate every interaction but must finish exactly as it started, including its coherence with any outside reference. How quickly can one fixed motion do this?

**The minimum energy width times waiting time is $2\pi$. At the minimum the intermediary must have even dimension. It carries a pair of anticommuting questions, and the entire contrast curve is fixed.** The smaller interaction family of [the original switch](Cause.md) starts at $4\pi$. The new construction lets Alice's spectator level also change the axis of the hidden motion.

## 1. What is required

Work in units with $\hbar=1$. Alice has exactly three levels $0,1,2$, Bob has $0,1$ and may have extra levels, and the nonzero hidden space $M$ has arbitrary finite dimension. Write $|ab\rangle$ for the embedding $v\mapsto |a\rangle_A|b\rangle_B v$ from $M$. Let $H$ be a constant Hermitian sum $H_{AM}+H_{BM}$, extended by identities. Local terms are included. There is no direct reader interaction or extra controller. The cost $W$ is the largest eigenvalue of the **whole** $H$ minus its smallest, including unused levels.

For some $T>0$ and phases independent of $v$, require
$$
 e^{-iTH}|00\rangle=e^{i\alpha}|11\rangle,\qquad
 e^{-iTH}|20\rangle=e^{i\beta}|20\rangle.                 \tag{1}
$$
These are identities on the entire hidden input space. The relative phase between arms matters on superpositions. A classical change in Bob's mean alone cannot certify (1). In particular we are optimizing a stronger task than merely signalling one bit.

For $s=\pi t/T$, let $p_1,p_0$ be Bob's probabilities of level one from $00,20$ respectively. With (1) and $WT=2\pi$ every such device obeys
$$
 \boxed{p_1=\sin^2(s/2),\qquad p_0=\tfrac14\sin^2 s,\qquad
 p_1-p_0=\sin^4(s/2).}                                    \tag{2}
$$
The contrast averages $3/8$ on $[0,2T]$ and is at least $9/16$ for **any** common sampling law on $|t-T|\le T/3$. These are probabilities for a first inspection. Initial hidden states may be mixed.

## 2. A device at the bound

Let $X_A,X_B$ exchange the two active levels and annihilate the others. Write $P_2=|2\rangle\langle 2|$ on Alice. A single hidden qubit with Pauli matrices $X,Z$ suffices. Set
$$
 K=\tfrac12(X_B-X_A)X+\tfrac{\sqrt3}{2}P_2 Z,\qquad
 H=\pi K/T .
$$
When both readers are active, the two exchange signs are either equal or opposite. The hidden generator in each such block is zero or $\pm X$. At $s=\pi$ the joint action is $X_AX_B$ times the hidden identity. In Alice's spectator arm the hidden generators for the two Bob signs are $\pm X/2+\sqrt3 Z/2$. Each squares to the identity, so both give minus the identity at $s=\pi$. Unused Bob levels see only the Alice term, of norm at most one. The full spectrum of $K$ has extrema $-1,+1$. This attains (1), with the same relative minus sign as the original switch. At the tick an equal superposition of inputs gives $(|11\rangle-|20\rangle)/\sqrt2$ tensored with the original hidden vector.

## 3. Why the speed is sharp

Put $E_c=(E_{\max}+E_{\min})/2$ and $K=(H-E_c I)T/\pi$. Suppose $WT\le 2\pi$, so that $`\|K\|\le1`$. At the centered phase convention $U=e^{-i\pi K}=e^{iTE_c}e^{-iTH}$. For a unit vector $q=|00\rangle v$,
$$
 \langle q,Uq\rangle=\langle q,KUq\rangle=0 .
$$
The second equality holds because $K$ cannot change both readers in one matrix element. In the spectral measure of $q$ the imaginary part of the second equality gives $\mathbb E[x\sin(\pi x)]=0$. The integrand is nonnegative on $[-1,1]$ with zeros only at $-1,0,1$. The two real parts now force weights $1/4,1/2,1/4$ on those three points. Both ends of the interval occur, so $WT=2\pi$. This is the two-step, one-tick case of [R398](../Draft-R398/Copies.md). The spectral restriction so far concerns only the active launch, not every vector.

Rephase Alice's level one so that $U|00\rangle=|11\rangle$. This changes neither the diagonal blocks nor the spectator phase. On the launch support, $U=I-2K^2$ and $KU=-K$. Consequently
$$
 K^2|00\rangle=\tfrac12(|00\rangle-|11\rangle),\qquad
 K|11\rangle=-K|00\rangle.                               \tag{3}
$$

## 4. How locality fixes the blocks

Let $D_{ab}=\langle ab|K|ab\rangle$. Additivity means $D_{ab}=L_a+R_b$ for operators on $M$. Each single-reader transition block is independent of the other reader's label. Matrix elements changing both readers vanish.

The only common outputs accessible in one step from $00$ and $11$ are $10$ and $01$. By (3) both column embeddings have only these outputs. In particular $D_{00}=D_{11}=0$. All transitions between an active and an inactive level of either reader vanish, by independence of the unchanged label and Hermiticity. Thus Alice's spectator is dynamically isolated from her active pair. Bob's active pair is also isolated.

Define $A,B$ on $M$ by
$$
 K|00\rangle=|10\rangle A+|01\rangle B.
$$
Then $K|11\rangle=|01\rangle A^\dagger+|10\rangle B^\dagger$, so $A=-B^\dagger$. Compressing $K^2$ back onto $00$ gives
$$
 B^\dagger B+BB^\dagger=I/2 .                             \tag{4}
$$
The remaining active diagonals satisfy $D_{01}=-D_{10}=V$ by $D_{01}+D_{10}=D_{00}+D_{11}$. The $01$ and $10$ components of $K^2|00\rangle$ are $VB$ and $-VA$. They are zero by (3). The ranges of $B$ and $B^\dagger$ span $M$ by (4), hence $V=0$. This step excludes a possible detuning of the two intermediate states.

Additivity gives $D_{21}-D_{20}=D_{01}-D_{00}=0$. Write $D=D_{20}$. The spectator block on $20,21$ is therefore

```math
 K_{\rm off}=\begin{pmatrix} D&B^\dagger\\ B&D\end{pmatrix}.
```

The centered spectator phase in (1) is $e^{i(\beta+TE_c)}$. If it differs from $-1$, it has at most one preimage under $x\mapsto e^{-i\pi x}$ on $[-1,1]$. Every vector in $20$ would then be an eigenvector of $K$ with this same energy. This forces $B=0$, contradicting (4). The centered spectator phase is thus **forced** to be $-1$, independently of the original energy origin. The $20$ column of $K_{\rm off}^2$ equals that of the identity, so
$$
 D^2+B^\dagger B=I,\qquad DB=-BD .                        \tag{5}
$$

## 5. The hidden pair is unavoidable

By (5), $B$ commutes with $B^\dagger B=I-D^2$. It preserves each eigenspace of $B^\dagger B$. On an eigenspace of positive eigenvalue it is the square root of that eigenvalue times an isometry onto the same finite space. On the kernel it vanishes. Thus $B$ is normal. Equations (4) and (5) now give
$$
 B^\dagger B=BB^\dagger=I/4,\quad D^2=3I/4,\quad
 J=2B,\quad Z=2D/\sqrt3,\quad ZJ=-JZ .
$$
Here $J$ is unitary and $Z$ is a Hermitian involution. The unitary exchanges the two eigenspaces of $Z$, which therefore have equal dimensions. This proves the even-dimension requirement.

More explicitly, $J^2$ commutes with $Z$ and $J$. On each eigenspace where $J^2=e^{2i\phi}I$, put $X=e^{-i\phi}J$. This is a Hermitian involution anticommuting with $Z$. Pair an orthonormal basis of the positive $Z$ space there with its images under $X$. Each pair realizes ordinary Pauli $X,Z$. One may take the direct sum of these involutions over the sectors.

These data also suffice on the relevant reader levels. For any such $J,Z$, take $B=J/2$, $D=\sqrt3 Z/2$, $A=-B^\dagger$, zero active diagonals and the spectator block above. On each paired sector the active generator is
$$
 \tfrac12\big[X_B(\phi)-X_A(-\phi)\big]X,\qquad
 X_R(\phi)=e^{i\phi}|1\rangle_R\langle0|+
             e^{-i\phi}|0\rangle_R\langle1| .
$$
Its active tick is $X_A(-\phi)X_B(\phi)$, with phases cancelling on $00$. The spectator block squares to the identity. Thus arbitrary sector phases and a hidden change of basis are allowed. Extra inactive Bob levels must still respect the width and locality assumptions. The result identifies a paired algebra on the coupled space, without determining a unique microscopic realization.

## 6. The full timing law and the limit of the claim

On $00$ the evolution at $s$ is $I-i\sin(s)K+(\cos s-1)K^2$. Projecting onto Bob's level one gives orthogonal outputs $01,11$ with amplitudes $-i\sin(s)B$ and $(1-\cos s)I/2$. In the spectator arm the only such output is $21$ with amplitude $-i\sin(s)B$. Since $B^\dagger B=I/4$, this gives (2).

There is a weaker version. Keep the scalar active transfer and the width minimum. Require only that Bob be blank in the spectator arm at $T$ for every hidden input. The spectator stays isolated by section 4, so $U|20\rangle=|20\rangle V_0$ for a unitary $V_0$ on $M$. On the $-1$ eigenspace of $V_0$ the spectator launch has energies $\pm1$. On every other eigenspace it has a single energy and $B$ vanishes there. Thus the full transition to $21$ is still $-i\sin(s)B$. With the same hidden preparation in both arms, the contrast is still $\sin^4(s/2)$. Individual probabilities can now depend on that preparation. For a maximally mixed hidden state, (4) still gives the two separate curves in (2) by taking traces.

For example take $B=|0\rangle\langle1|/\sqrt2$ on a hidden qubit, $D=Z/\sqrt2$ with $Z$ diagonal, and the active blocks of section 4. Equation (4) puts the active launch on the required three energies. In fact the active generator couples the antisymmetric combination of $00,11$ isometrically to the $10,01$ space, with all remaining directions uncoupled. The spectator square has diagonal blocks $I/2+B^\dagger B$ and $I/2+BB^\dagger$ with zero off-diagonals. Bob returns blank, yet the spectator return phases on the two hidden basis vectors are $e^{-i\pi/\sqrt2}$ and $-1$. The two separate probabilities in (2) fail for pure hidden basis inputs. This is why the scalar return and matching of hidden preparations must be stated precisely.

The [script](minimum.py) checks full matrix elements, including complex sector phases and hidden basis changes, and retains this counterexample. These are synthetic checks of a written result. We have assumed a fixed tensor decomposition, constant finite quantum dynamics, an exact task and access to a timing standard. Observing one contrast curve does not by itself establish the underlying operator identities or the energy minimum.
