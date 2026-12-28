# How much can a chain record while returning one bit?

**Daniel John Murray · Bounded Observer · R345 · Conditional path theorem and sharp examples**

[Guide](README.md) · [Direct spin calculation](line.py) · [Replay](line.txt)

At the end of a chain, a record made by the exchanges considered here costs exactly as much as a change in the original occupation, in the units below. In the middle, the answer depends on what the two sides already share and how the observer reads them. A single occupied memory spin can leave a perfect record **between** the sides while every individual occupation hides it.

## 1. The experiment and the bounds

Use a finite path of two-state spins. At a specified site $d$ insert an unknown computational bit $x=0,1$. The other spins start in the same state $\sigma$ for each bit, independently of it. They may have internal correlations. Use a fixed sequence of adjacent, number-conserving matchgates, with no intermediate measurements, resets or external inputs. There is no restriction on depth. An idle spectator initially correlated with the memory can be included in $\sigma$ and the final readout.

Let $e_x$ be the final probability that site $d$ differs from the bit inserted, and $E=e_0+e_1$. This tests return of the two basis occupations at the end. It allows temporary motion and says nothing about preserving a coherent superposition. The record must be read **off** $d$, without conditioning on a measurement of $d$. Write $D$ for the trace distance $`\|\rho_1-\rho_0\|_1/2`$ of two output states, and $V$ for the total variation distance of two outcome laws. A yes or no reading has $V$ equal to the absolute gap in yes probabilities. With equal prior probabilities the best guessing probability from the outcomes is $(1+V)/2$.

| Situation | Limit on the record |
|---|---|
| Data at an endpoint, arbitrary memory | $D$ of the entire rest equals $E$ |
| Data anywhere, memory invariant under flipping the sign of odd left occupations | $V\le E$ for every readout respecting that parity, including all occupation readings |
| Data in the middle, arbitrary memory | $V\le\min(1,\kappa+E)$ for every readout respecting left parity |
| Memory separable across the two sides | $V\le\min(1,1/2+E)$ for the occupation at any one other site |
| Interior data, unrestricted joint final readout | $D=1$ can occur even at $E=0$ with a basis-state memory |

Here $P=(-1)^{N_L}$ is parity of the spins strictly left of $d$, acting trivially on the rest, and $\kappa=D(\sigma,P\sigma P)$. A readout respects this parity if each of its effects commutes with $P$. Every right-only readout qualifies. Reverse the path to use right parity for a left-only readout. An input with definite **total** memory number need not have definite left parity.

If the error budget is $e_x\le e$ for each bit, substitute $2e$ for $E$ in the upper bounds. All three upper bounds in the table can be attained with equal errors. A perfect record at a site occupation and zero return error for interior data requires entanglement between the sides before the gates, provided the only participating systems and interactions are the ones specified here.

## 2. Why one mode suffices for the calculation

Order the occupied sites increasingly. Up to a scalar phase each allowed gate acts by 1 on the vacuum, a two-by-two unitary $W$ on the one-particle space and $\det W$ on the doubly occupied state. This is the equal-determinant matchgate condition with number conservation. Nearest-neighbor exchange with one-particle matrix

```math
G(\theta)=\begin{pmatrix}\cos\theta&i\sin\theta\\i\sin\theta&\cos\theta\end{pmatrix}
```

is included, in particular the fixed pulse $G(\pi/4)=\sqrt{i\mathrm{SWAP}}$ in this convention. General number-conserving gates can have a different phase on double occupation. Those gates are outside the theorem.

The action on $k$ occupied sites is the $`k`$th exterior power of the one-particle matrix. For a single adjacent gate this follows by inspecting zero, one and two occupied sites of the pair. No other occupied site lies between them. Exterior powers multiply under composition, so the entire circuit acts by the exterior powers of one unitary $U$.

For calculation, put $d$ first in the ordered list of modes. This is a **fermionic** change of order. Moving one occupied site past the occupied left sites contributes the sign $(-1)^{N_L}$. Thus in the reordered representation the incoming memory conditioned on $x$ is $P^x\sigma P^x$. When converting back, the outgoing memory conditioned on final bit $y$ is conjugated by $P^y$. These last signs drop out for every readout commuting with $P$. They cannot in general be dropped for a joint readout.

In this ordering unitary changes of the memory modes before and after a single real rotation reduce the one-particle evolution to mixing $d$ with the first memory mode by

```math
B=\begin{pmatrix}t&-s\\s&t\end{pmatrix},\qquad
t=|U_{dd}|,\quad s=\sqrt{1-t^2}.
```

To see it, adjust a data phase to make the first entry $t$. Align the rest of the first column and first row by separate memory bases to $s$ and $-s$ in the first memory coordinate. Orthogonality fixes the remaining two-by-two entry to $t$ and decouples the other coordinates when $s>0$. Absorb the remaining unitary into a memory basis. For $s=0$ the data mode is already decoupled. Data phases at the ends do not affect the experiment. The memory basis changes are algebraic and are not added gates on the physical path.

## 3. The distance calculation

After the initial memory basis change, write the two incoming states in blocks on the first memory mode,

```math
\sigma_x=\begin{pmatrix}A_x&C_x\\C_x^\dagger&H_x\end{pmatrix},
\qquad D(\sigma_1,\sigma_0)=\kappa .
```

Set $\delta=s^2$. Tracing out the data immediately after $B$ gives

```math
\tau_0=\begin{pmatrix}A_0+\delta H_0&t C_0\\t C_0^\dagger&t^2 H_0\end{pmatrix},\qquad
\tau_1=\begin{pmatrix}t^2 A_1&t C_1\\t C_1^\dagger&H_1+\delta A_1\end{pmatrix}.
```

Indeed a data flip for $x=0$ removes a memory occupation and one for $x=1$ adds it. The double occupation has amplitude $\det B=1$. The two flip probabilities are $`e_0=\delta\,\mathrm{tr}\,H_0`$ and $`e_1=\delta\,\mathrm{tr}\,A_1`$.

Let $\Phi_t$ multiply just the off-diagonal blocks by $t$. It averages identity and sign conjugation with probabilities $(1+t)/2$ and $(1-t)/2$, so it contracts trace distance. Subtracting the outputs gives the useful identity

```math
\tau_1-\tau_0
=\Phi_t(\sigma_1-\sigma_0)
+\delta\begin{pmatrix}-F&0\\0&F\end{pmatrix},
\qquad F=A_1+H_0\ge0 .
```

The second term has half trace norm $`\delta\,\mathrm{tr}\,F=E`$. The final common memory unitary preserves distance. For measurements commuting with $P$ the physical outcomes agree with those calculated before the last ordering signs. The triangle inequality therefore gives $V\le\kappa+E$. Also $|E-\delta|\le\delta\kappa$, since the change in the probability of the selected memory occupation is bounded by $\kappa$.

At an endpoint, orient the path with $d$ first. Both ordering signs disappear, $\sigma_0=\sigma_1$, and the **physical** full memory distance is exactly

$$
D=E=\delta=1-|U_{dd}|^2 .
$$

A single adjacent rotation with a half-filled incoherent memory spin gives $e_0=e_1=\delta/2$ and an occupation gap $\delta$. For interior data and $\kappa=0$, the same equality holds in the reordered coordinates, with only an upper bound for the indicated physical measurements.

More generally, for a final measurement let $\eta$ be the largest operator norm of $M-PMP$ over its event effects $M$. Replacing each event by $(M+PMP)/2$ changes its probability by at most $\eta/2$ in either output state. Hence $V\le \kappa+E+\eta$ even for an imperfectly parity-respecting readout.

## 4. A single occupation gives an entanglement test on the memory

Here use the reduced input on the path, discarding any spectator. In the reordered modes let $p_j=|U_{jd}|^2$. The output occupation of site $j$ pulls back to the number of a normalized mode with data coefficient $U_{jd}$ and a memory part of squared length $1-p_j$. Since the incoming data is a basis bit, all terms changing it average to zero. In the remaining memory order the annihilation operator of that part is

$$
A=L\otimes I+P_L\otimes R,
$$

where $P_L$ is left parity, and $L,R$ are linear combinations of annihilation operators in the corresponding halves. This is the sign for crossing the left half. Equivalently an annihilation at site $i$ removes an occupied spin with sign $(-1)$ raised to the number of occupied predecessors. The mode formula follows by applying the one-particle change of basis to each factor of an exterior product.

Write $\lambda,\mu$ for the lengths of the two coefficient vectors, so $\lambda^2+\mu^2=1-p_j$. Conjugation by $P$ reverses just the cross terms in $A^\dagger A$. Thus with $\nu_j(x)$ the final occupation probability,

```math
\nu_j(1)-\nu_j(0)=p_j-4\Re\,\mathrm{tr}\bigl[\sigma(L^\dagger P_L\otimes R)\bigr].
```

For $\kappa=0$ the correction vanishes. Every site then has gap $p_j$ and the gaps off $d$ sum to $E$.

For separable memory, the correction has magnitude at most $\lambda\mu$. In fact each of $L^\dagger P_L,R$ squares to zero and has anticommutator with its adjoint equal to the identity times $\lambda^2,\mu^2$, respectively. This follows from the ordered signs, which make distinct annihilations anticommute, and from the parity reversal of $L$. For such an operator $T$ of scale $\lambda$, the Hermitian part of $e^{i\alpha}T$ squares to $\lambda^2 I/4$ for every phase. Therefore $|\langle T\rangle|\le\lambda/2$. Multiply the two bounds on each product state and average the mixture.

In particular $|\nu_j(1)-\nu_j(0)-p_j|\le(1-p_j)/2$. At $d$ the left side equals $|E-\delta|$, so $\delta/2\le E\le3\delta/2$. For $j\ne d$ one has $p_j\le\delta$ from column normalization. Consequently

$$
|\nu_j(1)-\nu_j(0)|\le(1+p_j)/2\le1/2+E.
$$

This is a bound on one occupation. An arbitrary joint measurement of two spins can do better.

## 5. Three sites attain the bounds and disprove a stronger claim

Use the path left, data, right. Write $|L\rangle=|10\rangle$ and $|R\rangle=|01\rangle$ on the two memory spins. First perform $G(\pi/2)$ on left and data, then $G(\pi/4)$ on data and right, then undo the first gate. Since the fixed half-swap has order eight, this uses $2+1+6=9$ identical pulses. The middle occupation returns exactly. On the one-particle memory subspace direct multiplication gives

| Initial memory | Final memory for $x=0$ | Final memory for $x=1$ |
|---|---|---|
| $L$ | $(L-R)/\sqrt2$ | $(L+R)/\sqrt2$ |
| $R$ | $(L+R)/\sqrt2$ | $(-L+R)/\sqrt2$ |

For initial $L$ the outputs are orthogonal. A joint exchange measurement on the two ends reads a perfect bit with $E=0$. This measurement fails to commute with left parity. Its implementation is an extra resource if one is restricted to the path. Every separate occupation instead gives no information. With initial $(L+R)/\sqrt2$ the outputs are $L$ and $R$ respectively, so a single occupation now reads perfectly. This initial state has one particle and $\kappa=1$.

For a continuous family choose

$$
\sigma=(1-\kappa)(|L\rangle\langle L|+|R\rangle\langle R|)/2
+\kappa|\psi\rangle\langle\psi|,\qquad
|\psi\rangle=(|L\rangle+e^{i\alpha}|R\rangle)/\sqrt2 .
$$

Its parity distance is precisely $\kappa$. Append one rotation $G(\theta)$ between data and right. Set $\delta=\sin^2\theta$, $q=\kappa\cos\alpha$. Before this last gate the right occupations for the two data values are $(1-q)/2,(1+q)/2$. After it,

$$
e_0=e_1=\delta(1-q)/2,\qquad
\nu_R(1)-\nu_R(0)=q+\delta(1-q).
$$

Taking $\alpha=0$ attains $\kappa+E$ for $0\le E\le1-\kappa$. Taking $\delta=1$ and varying $\alpha$ attains 1 for $1-\kappa\le E\le1+\kappa$. No other $E$ is possible by the bound in Section 3.

For the separable bound take instead the product of $(|0\rangle+|1\rangle)/\sqrt2$ and $(|0\rangle+e^{i\alpha}|1\rangle)/\sqrt2$. Its one-particle sector has weight $1/2$ and normalized vector $\psi$. The empty and full sectors each have weight $1/4$, and number conservation makes coherences between sectors irrelevant to occupations. Thus the same formulas hold with $q=(\cos\alpha)/2$. The same two choices attain $\min(1,1/2+E)$ throughout $0\le E\le3/2$. Averaging over a common phase gives a number-invariant separable preparation with the same statistics.

### If only the fixed pulse is allowed

The perfect examples above already use just the fixed pulse. The continuous bounds are achieved with variable rotations and are sharp in the limit of fixed-pulse words on three sites. To check the latter assertion, conjugate the one-particle matrices by a diagonal basis change with entries $1,i,i^2$. The two pulses become real rotations of magnitude $\pi/4$ in adjacent coordinate planes. Their product has trace $\sqrt2+1/2$, so twice the cosine of its angle is $\sqrt2-1/2$. This cannot be the sum of a root of unity and its inverse. Such a sum is an algebraic integer, whereas the displayed number has irrational conjugate $-\sqrt2-1/2$ and nonintegral rational norm $-7/4$. Thus the angle is an irrational multiple of $\pi$. Powers are dense in the rotations about its axis.

Conjugation by one of the pulses gives another axis not parallel to the first, since the two pulses share no invariant real line. Rotating this second axis by a quarter turn around the first gives a third independent axis. The closed group contains all rotations about these three axes. Products of the three one-parameter rotations cover a neighborhood of identity by the inverse function theorem, as the three infinitesimal rotations are independent. The group is therefore all of the connected group $\mathrm{SO}(3)$. Inverses of pulses use seven forward applications. Exterior powers and the displayed probabilities depend continuously on the one-particle matrix. This argument gives no finite pulse budget for a desired tolerance.

## 6. Scope and prior work

The path is a list of permitted contacts. No metric on physical space is inferred. A controlled phase on double occupation, intermediate observation, additional mobile systems or a different graph changes the premises. Perfect return of a classical occupation permits dephasing of a superposition. The bounds do not apply to an arbitrary physical memory or certify that nature implements this control set.

[Jozsa and Miyake](https://arxiv.org/abs/0804.4050) develop the nearest-neighbor matchgate and fermionic description. [Brod and Childs](https://arxiv.org/abs/1308.1463) analyze graph-dependent computational power for matchgates and XY exchange. Parity-sensitive transport as a measurement resource has direct precedent. [Nägele, Schweizer, Roy and Filipp, Eq. (8)](https://arxiv.org/pdf/2203.07331) use end ancillas and local rotations to read chain parity. The calculation here concerns return error, initial memory coherence and the permitted final readout in a specific number-conserving model. No priority claim is made.

Run **python -B line.py** with NumPy. The numerical checks propagate ordinary spin matrices directly. They include random complex matchgates, fixed pulses, an idle spectator, both endpoints, interior data and the three-site controls. The formulas and continuous bounds are paper proofs.
