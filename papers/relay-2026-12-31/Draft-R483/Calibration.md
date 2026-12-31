# Can the two laboratories calibrate the sign for themselves?

**Daniel John Murray · Bounded Observer · R483 · 31 December 2026 · Written proof and finite calculations**

[Main paper](Main.md) · [Network](Network.md) · [Statistical cost](Noise.md) · [Checks](calibration.py) · [Results](calibration.txt)

The link can reverse a reading. Two independent uses reveal how strongly it carries the comparison, but can leave the sign unresolved. A separate test with ordinary swaps can often settle the sign. The boundary is exact even when the individual motions are hidden and can change at every use.

## 1. The link experiment

Take a repeatable bundle of three parallel forward transmissions. Each use draws a product of three $D$-level unitaries $V=V_1\otimes V_2\otimes V_3$ from one fixed distribution, independently across uses. Within one draw the three motions may be correlated. Use the real swap controls of [Network](Network.md). Every bundle used for calibration counts. Local storage for two uses, where specified, is an extra resource compared with one bundle per trial and only classical records between trials.

Use $S,T,K$ for **mean** link quantities. With $x=V_1^\dagger V_2$, $y=V_2^\dagger V_3$, $z=V_3^\dagger V_1$, write

```math
 S=\mathbb E\sum_{w=x,y,z}|\mathrm{Tr}\,w|^2,\quad
 T=\mathbb E\mathrm{Re}(\mathrm{Tr}\,x\mathrm{Tr}\,y\mathrm{Tr}\,z),
 \quad K=\mathbb E\mathrm{Re}\,\mathrm{Tr}(xzy).
```

Put $B=T+K$, $\Delta=T-K$, $\ell=D^3-D$ and $\lambda=\Delta/\ell$. These describe the **link** itself. A different triple can be the object of a science experiment.

* **Ordinary pairs.** Choose one of the three pairs uniformly, measure its swap sign on mixed inputs, send both through their assigned links and measure their swap sign on arrival. Multiply the two signs by $3D^2$. This unbiased score for $S$ follows from closing the two crossed lines, which gives $|\mathrm{Tr}(V_i^\dagger V_j)|^2/D^2$ before multiplying. An unused third slot may be filled and discarded.
* **Symmetric cycles.** Read two successive adjacent swap signs on the triple before sending and two after arrival. Multiplying all four by $2D^3$ gives an unbiased score for $B$. Indeed their signed preparation and effect are $H/D^3$ and $H$ with $H=(R+R^\dagger)/2$, $R$ a three-cycle. The [cycle trace identity](../Draft-R482/Moving.md) gives $2\mathbb E\mathrm{Tr}(H V H V^\dagger)=B$.
* **Magnitude.** Let $Q=R-R^\dagger$. At the sending end use the [signed seven-carrier construction](Main.md) to prepare $(Q\otimes Q)/D^6$ in the weighted average. Send one triple through each of two independent uses, retaining systems as needed, and use the signed effect $Q\otimes Q$ on their arrivals. Let $Z$ be the product of the preparation and readout weights. Then
$$
 \mathbb E Z
 =D^{-6}\big(\mathbb E\mathrm{Tr}(Q V Q V^\dagger)\big)^2
 =4\ell^2\lambda^2/D^6 .
$$
The equality uses independence and $\mathrm{Tr}(Q V Q V^\dagger)=-2(T_{\rm draw}-K_{\rm draw})$. All preparations and effects are implemented through ordinary outcomes with signed weights. Repeating the *same* hidden motion in both uses instead yields the mean square of the individual responses. For qubits mixing aligned paths with probability $1/4$ and opposite rotations below otherwise, these two normalized readings are respectively $1/64$ and $7/16$.

## 2. The exact threshold from the pair sum alone

For every dimension $D\ge2$,
$$
       \boxed{\Delta\ \ge\ \tfrac D2(S-D^2-2).}
$$
In particular $S>D^2+2$ certifies a strictly positive link response. In normalized units the average squared pair overlap must exceed $(1+2/D^2)/3$ for this certificate. The three carriers need no shared motion for the inequality.

For each draw the normalized matrices $V_i/\sqrt D$ are unit vectors in the matrix trace inner product. Nonnegativity of their three-by-three Gram determinant gives $2T_{\rm draw}\ge D(S_{\rm draw}-D^2)$. The reverse loop is unitary, so $K_{\rm draw}\le D$. Average these affine inequalities.

**Sharpness.** Use the following triples. Set $e=D\bmod 2$, let $G$ have diagonal entries $e^{\pm i\pi/3}$ split as evenly as possible, and let $Z$ be the diagonal of consecutive $`D`$th roots of unity. Let $X$ be cyclic shift by one, $a=D$ in even dimension and $a=D\cos(\pi/D)$ in odd dimension.

| Triple | $S$ | $T$ | $K$ |
|---|---:|---:|---:|
| Aligned $I,I,I$ | $3D^2$ | $D^3$ | $D$ |
| Opposite $I,G,G^\dagger$ | $3(D^2+3e)/4$ | $(-D^3+9eD)/8$ | $D$ |
| Orthogonal commuting $I,Z,Z^2$ for $D\ge3$ | $0$ | $0$ | $D$ |
| Orthogonal shifted $I,Z,X^{\lfloor D/2\rfloor}$ | $0$ | $0$ | $-a$ |

For the opposite row use $G^{-2}=-G$ and $`\mathrm{Tr}\,G=(D\pm i\sqrt3\,e)/2`$. The last row follows from $ZX=e^{2\pi i/D}XZ$. These witnesses build on [the even](../Draft-R482/Limit.md) and [odd](../Draft-R482/Odd.md) precision results.

Both aligned and opposite saturate the boxed inequality. Mixtures therefore attain equality from $S_0=3(D^2+3e)/4$ through $3D^2$. This includes $S=D^2+2$, where the response vanishes exactly. For $D\ge3$ mix the shifted row with probability $D/(D+a)$ and the commuting row otherwise to obtain $S=T=K=0$. Mixing this ensemble with the threshold example gives **zero response at every $S$ from zero through $D^2+2$**. The pair sum alone cannot certify any nonzero response in that interval. This is a statement about a single aggregate. Extra observations can narrow the range.

## 3. Full envelopes for even dimension

For $0\le S\le3D^2$ define $A(S)=D(S-D^2-2)/2$. The exact intervals of possible $\Delta$ for ensembles are

| Dimension | Minimum | Maximum |
|---|---:|---:|
| $D=2$ | $\max(2-5S/3,\ S-6)$ | $2+S/3$ |
| Even $D\ge4$ | $\max(-D-DS/6,\ A(S))$ | $D+(\ell-D)S/(3D^2)$ |

In particular **qubits also certify a positive sign at $S<6/5$**. Zero response is possible exactly on $6/5\le S\le6$.

For the lower bounds put $u=S_{\rm draw}/D^2$, $v=T_{\rm draw}/D^3$. Arithmetic and geometric means give $|v|\le(u/3)^{3/2}$. Thus $v\le u/3$ throughout, and $v\ge-u/6$ when $u\le3/4$. For larger $u$ the Gram bound $2v\ge u-1$ gives the same lower estimate. These affine bounds imply $-DS/6\le T\le DS/3$. Combine with $K\le D$. For qubits use the stronger identity $B=S-2$ from [the qubit formula](../Draft-R482/Fixed.md), hence $\Delta=2T-S+2$.

The even upper bound follows by putting $s=u/3$ and $J=1-K_{\rm draw}/D$. The [commutator estimate](../Draft-R482/Limit.md) gives $J\le2(1-s)$. Hence
$$
 \Delta_{\rm draw}=D^3 v+D(J-1)\le D+(\ell-D)s.
$$
For equality along the upper line mix the aligned and shifted rows. For the left portion of the lower line mix opposite rotations with the commuting row in even dimensions at least four, or with the shifted row for qubits. The right portion uses the aligned and opposite rows. Convex mixtures at fixed $S$ fill the intervals. All these witnesses have equal pair means within each example.

**Odd dimensions.** The upper line sharpens to $a+(\ell-a)S/(3D^2)$ with the same shifted and aligned witnesses. Indeed [the determinant-one loop bound](../Draft-R482/Odd.md) gives $J\le j=1+\cos(\pi/D)$. To absorb the possible excess above $j(1-s)$ use $D^2(s-v)\ge D^2s(1-\sqrt s)$. For $s\le1/2$ this is at least $js$ since $D\ge3$. For $s\ge1/2$ it is at least $D^2(1-s)/4\ge2(1-s)$. Thus $D^2 v+J\le D^2 s+j(1-s)$. The lower bound $A(S)$ is sharp for $S\ge S_0$. We leave the exact odd lower envelope below $S_0$ open.

## 4. How to use the evidence

In addition to the preceding bounds, a measured $B$ gives
$$
 \max\big(2\max(-DS/6,D(S-D^2)/2)-B,\ B-2D\big)
 \ \le\ \Delta\ \le\
 \min(2DS/3-B,\ B+2a).
$$
Use $\Delta=2T-B=B-2K$ and $-a\le K\le D$. For instance $B>2D$ settles the positive sign even when $S$ is inconclusive. In $D=4$ an equal mixture of aligned and orthogonal commuting triples has $S=24$, $B=36$. A smaller aligned probability $1/4$ gives $S=12$, $B=20$, already sufficient despite $S<18$.

With exact data intersect the permitted interval with $`\{-\ell|\lambda|,+\ell|\lambda|\}`$. One surviving nonzero choice settles the signed calibration. Two choices mean these bounds leave ambiguity. An empty intersection signals incompatible data or assumptions. No additional inference about which assumption failed follows from this test. If the science arm and link draws are independent, the signed response can then be used as in [Noise](Noise.md).

Finite records require uncertainty intervals. Let $b=80+8/D$ be the bound for one signed word score. The scores for $S,B,\lambda^2$ above are bounded in absolute value by $3D^2,2D^3,D^6 b^2/(4\ell^2)$ respectively. For any one of these bounds $M$ and $n$ independent scores use a radius $M\sqrt{2\log(6/\delta)/n}$ on the empirical mean. The three intervals cover simultaneously with probability at least $1-\delta$. Indeed the second derivative of the log moment generating function of a bounded variable is its variance under exponential reweighting, at most $M^2$. Integrating twice and applying the exponential Markov bound gives the two-sided tail $2\exp(-n r^2/(2M^2))$ at radius $r$. Sum the failure bounds.

Keep every possible $S,B,\Delta$ consistent with these intervals and the displayed inequalities, including $(\Delta/\ell)^2$ in its interval. Claim a calibrated sign only when the entire feasible set is nonempty and bounded strictly to one side of zero. Carry that remaining uncertainty into any estimate using division by $\lambda$. Near zero the data may be inadequate even with a mathematically identifiable sign. The magnitude experiment consumes two bundles per score. These are conservative bounds for ideal operations.

## 5. A sign that remains hidden

For qubits, use aligned with probability $1/4$ and orthogonal shifted otherwise in one ensemble. Use opposite rotations in the other. Both have each pair mean equal to one, $S=3$, $B=1$ and $|\lambda|=1/2$. The first has $\Delta=3$ and the second $\Delta=-3$. For the R482 memory score $6\ell F=D^3-5D+DS+2T-K$ they give $F=1/4$ and $F=0$ respectively.

To make the ambiguity operational add independent unrecorded common Haar rotations before and after each triple, fresh on every use. These rotations preserve the listed numbers. By the [R482 active channel decomposition](../Draft-R482/MovingCost.md), with conjugate mixing if desired, both averaged channels have zero pair coefficients and the qubit symmetric full-support term is absent. They act by

```math
    \Phi_\pm(M)=I\mathrm{Tr}(M)/8
       \ \pm\ \tfrac12 L\,\mathrm{Tr}(LM)/3,\qquad
    L=(R-R^\dagger)/(2i).
```

Transposing the receiver output exchanges the two maps. Applying transpose on all receiver systems propagates through every real local branch, including stored carriers. A new forward transmission has exactly the transposed output map. This is an equality of circuit calculations with unnormalized branches, with no physical transposition operation required. Local mixed inputs and final classical probabilities are unchanged. Consequently any number of independent uses of this bundle alone, even with local quantum storage and adaptive classical messages, leave the two signs indistinguishable with the specified controls. The paired examples give the same obstruction for a science experiment when the unknown link and science signs are jointly reversed as in [the classification](Class.md). A separately calibrated reference changes this experiment.

The [calculation](calibration.py) checks the threshold contacts through dimension 64, exact even envelope mixtures, direct matrix witnesses through dimension 15, and the two-use signed contraction on qubits and three-level carriers. [Recorded results](calibration.txt) are computational checks. No physical link has been calibrated here.
