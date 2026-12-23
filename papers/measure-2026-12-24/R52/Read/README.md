# When can one receiver read a distant sign?

**R52 · Finite fermion lattice**  
[Independent Slater determinant replay](check.py) · [Numerical checks](results.txt)

An occupied input carries one of two signs. Other inputs carry signs the receiver does not know. The receiver counts the two flavors in a single output orbital. **The useful quantity is the difference between arrival weight from the target and total arrival weight from all other occupied inputs.** When this difference is positive, a simple counting rule is exactly minimax at every number of repetitions. A separate bound controls what even an ideal local observer could learn near the start.

## 1. Two numbers describe the port

Use finitely many spatial orbitals, including inputs $L_j$ and initially blank storage orbitals $S_j$. Each has flavors $+,-$. Initially exactly one fermion occupies each $L_j$, in the flavor eigenstate for its sign. The many-body state is their Slater determinant. Evolution is number conserving, with one-particle matrix $U\otimes I_2$. Let $J$ denote the target input, $d$ its sign. At the output $S_0$ define
$$
w_j=|U_{S_0,L_j}|^2,\qquad w=w_J,\qquad
b=\sum_{j\ne J} w_j,\qquad w+b\le1 .
$$
Only occupied input orbitals enter this sum. Let $x$ and $y$ be the sums for the **other** plus and minus inputs, so $x+y=b$. The two local occupation probabilities are

```math
(p_+,p_-)=
\begin{cases}(x+w,y)&d=+,\\(x,y+w)&d=-.\end{cases}
```

The local state is diagonal in the occupation basis. Each flavor has fixed global number and its Slater determinant evolves in a separate block. Equivalently the local one-body matrix is diagonal and the double-occupation probability is its determinant $p_+p_-$. Thus the two occupations are independent Bernoulli variables. Empty and double events are both allowed. These statements follow from antisymmetry and the flavor blocks, without treating the particles as distinguishable.

Arbitrary matrix phases preserving these squared moduli cannot change this readout. Internal phase perturbations that change interference and hence the moduli do matter.

## 2. Sharp error including misses, false counts and erasure

Let an occupied mode fire with probability $h$ and an empty one with probability $f$, with $0\le f\le h\le1$. Apply these errors independently to the two modes. A whole trial is erased with independent probability $r$. The erasure is flagged. Define $\eta=h-f$ and
$$
a=f+\eta w,\qquad c=f+\eta b .
$$
These quantities are directly calibratable. Set the target plus and every other input minus. Conditional on no erasure, the two firing rates are $a,c$. This assumes the same transport and readout for calibration and use.

**Theorem.** Suppose $w\ge b$. Prepare $n$ independent copies with the same target sign and arbitrary unknown neighbor signs. For each trial assign $+1$ for plus only, $-1$ for minus only and zero for a double, an empty or an erasure. Return the sign of the sum, using a fair coin on a tie. This rule minimizes the largest error over both signs and all fixed neighbor configurations, among all decisions on the full local detector reports.

Write
$$
\alpha=(1-r)a(1-c),\quad\beta=(1-r)c(1-a),\quad
\gamma=1-\alpha-\beta,\qquad
F_n(z)=(\alpha z+\gamma+\beta z^{-1})^n .
$$
The exact worst error and a convenient upper bound are
$$
R_n=\sum_{k<0}[z^k]F_n(z)+\tfrac12[z^0]F_n(z)
\le\tfrac12\left[r+(1-r)
\left(\sqrt{ac}+\sqrt{(1-a)(1-c)}\right)^2\right]^n .
$$
In particular $R_1=[1-(1-r)\eta(w-b)]/2$. A blind detector, total erasure or equal arrival weights make the worst-case error one half. If $w>b,\ h>f,\ r<1$ it falls exponentially. Repetitions require fresh preparations. Recounting one frozen pair of occupations cannot supply new transport trials.

**Proof.** For a plus target the least favorable configuration puts every other sign at minus. Moving any neighbor to plus increases $p_+$ and decreases $p_-$. Couple the Bernoulli trials by the same uniform deviates, and each signed score can only increase. The mirror argument applies to a minus target. On the two least favorable inputs the single-click probabilities $\alpha,\beta$ swap, and all three neutral event probabilities agree separately. The equal-prior likelihood test therefore compares the signed sum to zero. Zero probabilities follow directly or by continuity. The two errors agree by symmetry. Its average error on this pair lower-bounds every rule's worst error, and the coupling proves attainment. The bound uses $\min(u,v)\le\sqrt{uv}$ on report probabilities for this pair and factorization over trials. The same coupling allows a different fixed background in each trial.

For perfect detectors this optimum also covers any quantum measurement on the local copies, since the states commute in the counting basis. For imperfect detectors it concerns decisions after the stated channel.

**Limits.** For $`w<b`$ there is no positive uniform advantage from $w,b$ alone. With at least two neighbors give them weights $w,b-w$. Swapping opposite signs between the target and its equally weighted neighbor leaves the output law identical. This row can be completed to a unitary by assigning the remaining weight to blank inputs. A particular known row need not admit such a swap. With all neighbor signs known, the one-trial total variation between the two detector laws is instead

```math
(1-r)\eta w\,[1+\eta |x-y|].
```

Subtracting the four joint probabilities gives this formula. In that different problem a double or an empty event can carry information.

**Transport error.** If the actual spatial unitary is within operator norm $\epsilon$ of the design, each of $w,b$ changes by at most $\epsilon$. Indeed they are probabilities of projections on two normalized row vectors $u,v$. Their change is bounded by $`\sqrt{1-|\langle u,v\rangle|^2}\le\|u-v\|`$. Thus a design margin $w-b>2\epsilon$ suffices. Conservative values $\max(0,w-\epsilon)$ and $\min(1,b+\epsilon)$ in the counting rule's error formula give an upper bound by the same monotone coupling. This assumes flavor is preserved.

## 3. How much can leak to an early region?

Hold the neighboring signs fixed across the two hypotheses. Allow arbitrary joint access to both flavors in a region $A$ of output orbitals at one time. Let

```math
p=\|\Pi_A U|L_J\rangle\|^2,\qquad
D=\tfrac12\|\rho_{A,+}-\rho_{A,-}\|_1 .
```

Then
$$
p\le D\le\min(1,2p).
$$
Equal-prior guessing advantage over one half is at most $p$. Even a coherent local decision obeys this bound. For $n$ independent copies the distance is at most $\min(1,2np)$ by telescoping. These are snapshot bounds. Repeated interventions on a single evolving system or auxiliary inputs encoding the sign need separate treatment.

**Proof.** Temporarily remove the target particle. Adding it in either flavor changes the restricted one-body matrix from $C$ to $C+p|v\rangle\langle v|$ for the normalized incoming orbital $v$ of that flavor within $A$. If $p=0$ nothing changes. Put $v$ first in the local mode order. The change of reduced Slater state is exactly
$$
p\big(|1\rangle\langle1|-|0\rangle\langle0|\big)\otimes\rho_{\rm rest},
$$
where $\rho_{\rm rest}$ is the original marginal on the remaining modes. To verify it, test every normally ordered product of creation and annihilation operators. Unequal numbers have zero expectation. Equal numbers have expectation given by the corresponding minor of $C$, by expanding the occupied Slater determinant. A minor changes only when its row and column sets both contain $v$. The change is then $p$ times the remaining minor, ordering the creation indices forward and annihilation indices in reverse. This agrees with the displayed operator on a spanning set, even with original coherences between $v$ and the remaining modes. The add-one distance is exactly $p$. The upper bound follows by the triangle inequality through the empty-target state. The lower bound follows by measuring the incoming plus orbital alone. The coefficient two cannot be improved uniformly near zero. In one observed orbital take a known plus background with $x=1-p,y=0$ and perfect detectors, giving $D=p(2-p)$.

**Local dynamics.** Let a possibly time-dependent Hermitian single-particle Hamiltonian couple only neighboring graph vertices, with $\hbar=1$. The region starts at distance $\ell$ from $L_J$. Let $c_j$ bound the operator norm of the coupling from layer $j-1$ to layer $j$ for $1\le j\le\ell$. Then
$$
p(t)\le \min\left(1,\left[\frac{t^\ell}{\ell!}\prod_{j=1}^{\ell}c_j\right]^2\right).
$$
Project the one-particle evolution onto the tail of layers at distance at least $j$. Its internal Hamiltonian preserves norm. The only source comes from layer $j-1$. Variation of constants bounds this tail norm by $c_j$ times the time integral of the preceding tail norm. Start at norm one and iterate. Diagonal potentials are unrestricted. The result gives a short-time suppression law, not an exact light cone for continuous-time hopping.

## 4. A numerical scale

The [replay](results.txt) uses a six-node chain with inputs at $0,2,4$, initially blank nodes at $1,3,5$, target $0$ and output $5$. Edge $j$ has hopping $\sqrt{j(6-j)}$ for $j=1,\ldots,5$. At $t=0.25$ the early guessing advantage is bounded by $t^{10}<10^{-6}$. At $t=1.36$ the arrival weights are about $0.79944$ and $0.01678$. With $h=0.94,\ f=0.02,\ r=0.08$, worst error drops from $0.16878$ in one run to $0.001812$ in six.

The code builds many-body amplitudes from determinants, performs local partial traces, and compares the rule with exhaustive optimal decisions on the two hardest report distributions. All numbers describe the model. No apparatus, data or actual signal speed is inferred.
