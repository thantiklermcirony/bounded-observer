[Reading edition](../README.md) · [R302 overview](../R302.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R302/History.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R302/index.html)

# When does a falling history prepare the uniform body?

Daniel John Murray · Bounded Observer · R302 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R302/history.py) · [Results](../../../papers/relay-2026-12-28/Inside-R302/history.txt)

Suppose every possible account of what fell in is a separate orthogonal input. Even if **each account by itself prepares a perfectly mixed body**, a coherent combination with the same label frequencies can leave the body pure. In the 252-state example the difference can turn off an emission completely.

There is an exact price for preventing this failure. With 252 possible accounts, a hidden space of dimension 252 suffices to make each separate account give a uniform body. To do so for all amplitudes and phases requires dimension **63,504**. The information then survives in the hidden space.

## 1. Specify what enters

Take $L$ orthogonal terminal histories, a $D$-dimensional body $B$, and an inaccessible register $E$ of dimension $r$. Include in $E$ all unobserved outputs of the preparation unitary. Within one allowed shell assume an isometry

```math
V:\mathbb C^L\longrightarrow B\otimes E,\qquad
T(X)=\mathrm{Tr}_E(VX V^\dagger).
```

This starts on the supplied history subspace with all other initial systems fixed and pure. A mixed auxiliary seed can be purified, counting its inaccessible reference. These dimensions count orthogonal states, not emitted particles. The model allows arbitrary couplings in the shell. It makes no claim that an actual fall implements them.

The desired input to R301 is $\tau=I_D/D$ before the next interaction with fresh light. Use trace distance $`d(A,B)=\|A-B\|_1/2`$, the largest probability difference over binary tests. A fixed set of emission probabilities may agree even for a nonuniform body. Matching only effects $F_j$ requires just $\mathrm{Tr}[F_j(T(X)-\tau)]=0$ for those $j$. If old light can return, the body marginal alone may be insufficient.

## 2. Which classical histories give the mean?

Write $T_{ab}=T(|a\rangle\langle b|)$. A classical mixture gives $\tau$ exactly when $\sum_a p_a T_{aa}=\tau$. To guarantee this for arbitrary probabilities each $T_{aa}$ must equal $\tau$. For equal probabilities the criterion is $`\mathrm{Tr}_E(VV^\dagger)=(L/D)I_D`$. A complete set of $Dr$ equally weighted histories suffices for every unitary.

**What the counts force without knowing the coupling.** For any input density matrix, let $p_1\ge\cdots\ge p_{Dr}$ be its eigenvalues padded by zeros. Then

$$
\max_V d(T(X),\tau)=
\max_{0\le k\le D}\left(\sum_{j=1}^{kr} p_j-\frac{k}{D}\right).
$$

Indeed the optimal test is a projection onto the positive part of $T(X)-\tau$. A rank-$`k`$ body test lifts to rank $kr$ and collects at most that many largest weights. Assign their eigenvectors to the tested subspace to attain the bound. Thus for $D>1$ only a uniform population of the entire shell forces the mean for **every** isometry, since otherwise the first $r$ eigenvalues average above $1/(Dr)$.

For a finite branching tree, give each child probability equal to its count of descendant leaves divided by the parent's count. These transitions telescope to a uniform draw over leaves. Equal probabilities at every fork can fail. For the paths $0,10,11$, fair forks give $(1/2,1/4,1/4)$, a distance $1/6$ from uniform. If the actual transition at node $v$ differs in total variation by $\epsilon_v$ from the leaf-count choice and reaches that node with probability $p(v)$, then for a classical history

$$
d(T(X),\tau)\le 1-\frac{L}{Dr}+\sum_{v\ \mathrm{internal}}p(v)\epsilon_v.
$$

Replace one depth at a time, keeping the actual prefix and ideal remainder. The resulting changes in leaf probabilities sum to at most the second term, and the uniform state on the occupied subspace is distance $1-L/(Dr)$ from full mixing. Partial trace cannot increase either error. If a conserved label routes histories into orthogonal body blocks of sizes $D_g$ with probabilities $p_g$, testing that label already gives a lower bound $\tfrac12\sum_g|p_g-D_g/D|$. Perfect mixing separately in each block attains this lower bound.

## 3. What unknown phases demand

For fixed positive label weights and arbitrary independent relative phases, expand $T$ on the superposition $\sum_a\sqrt{p_a} e^{i\theta_a}|a\rangle$. The mean condition from Section 2 remains necessary. Every off-diagonal $T_{ab}$ must also vanish, since it multiplies a distinct Fourier character $e^{i(\theta_a-\theta_b)}$. These conditions suffice. A hidden fixed phase and an independently redrawn uniform phase are different preparations.

**All amplitudes.** The exact criterion is $T_{ab}=\delta_{ab}\tau$. Write

$$
V|a\rangle=\frac1{\sqrt D}\sum_{i=1}^D |i\rangle|e_{ai}\rangle .
$$

The criterion says that the $DL$ vectors $e_{ai}$ in the lost register are orthonormal. This is necessary and sufficient, so $r\ge DL$ is sharp. Relabeling these vectors in $E$ gives a copy of the entire input there and a separate maximally entangled partner of $B$. Conversely if only each classical leaf has to be uniform, the vectors need be orthonormal only within each leaf, subject also to orthogonality of the full images. This costs at least $D$ by the rank of the body state. The next construction attains it at $L=D$.

An explicit finite check uses each basis input and the four states $(|a\rangle\pm|b\rangle)/\sqrt2$, $(|a\rangle\pm i|b\rangle)/\sqrt2$ for each unordered pair. If all output distances from $\tau$ are at most $\eta$, the trace norms of the Hermitian and anti-Hermitian parts of $T_{ab}$ are each at most $2\eta$ by subtraction. Thus $`\|T_{ab}\|_1\le4\eta`$ off the diagonal. For any pure input with an untouched reference $R$, write $|\psi\rangle=\sum_a|a\rangle|v_a\rangle$. The diagonal errors contribute at most $\eta$ in trace distance and the rest at most $`2\eta\sum_{a\ne b}\|v_a\|\|v_b\|\le2(L-1)\eta`$. Mixing extends the guarantee to all inputs. This check requires coherent preparations and bounds on full body states.

## 4. The sharp cost with an outside reference

Set $L=D$ and $D\le r\le D^2$. Demand exact uniformity on each classical leaf. Even then the optimal worst-case error, allowing the history to be correlated with an untouched reference, is

$$
\boxed{\min_V\ \sup_{\rho_{HR}}
d\big((T\otimes I_R)(\rho_{HR}),\tau\otimes\rho_R\big)
=1-\frac{r}{D^2}.}
$$

Here $H$ is the history register and $I_R$ in the channel denotes the identity map. For the lower bound, use a maximally entangled history and reference. The joint body and reference output has rank at most $r$, whereas the target is uniform on $D^2$ states. The support test gives the bound.

**Attainment for each integer $r$.** Let $X$ cyclically shift a label and $Z|a\rangle=e^{2\pi i a/D}|a\rangle$. Choose integers $1\le t_j\le D$ summing to $r$ over $j=0,\ldots,D-1$. Use

$$
V|\psi\rangle=\sum_{j=0}^{D-1}\sum_{\ell=0}^{t_j-1}
\frac{X^j Z^\ell|\psi\rangle}{\sqrt{D t_j}}\otimes |j,\ell\rangle .
$$

The weights sum to one and the hidden tags are orthogonal. Each basis input is shifted uniformly. The ideal channel uses all $D^2$ terms with equal weights, since averaging phases removes off-diagonal entries and averaging shifts flattens the diagonal. Each retained term has weight at least $1/D^2$. The total variation from the ideal list is exactly $1-r/D^2$, bounding every test even with a reference by the triangle inequality. No fresh random choices are required in this isometry.

If $r=Dt$ choose $t_j=t$. The single history superposition with all amplitudes equal and positive gives a uniform mixture on $t$ Fourier modes. Its distance $1-t/D$ reaches the bound **without** a reference for this construction. This last claim is a witness for the exhibited isometry, not a minimax claim with reference access forbidden.

## 5. One packet can expose the difference

At the seven individual floors in R301, the three-packet effect is $(252/1012)P$ with $`\mathrm{rank}\,P=10`$. A final change of body basis in the preparation preserves all classical-leaf means and the reference bound. It can orient the $t$ modes above to minimize or maximize this packet. The exact extreme probabilities are

$$
\frac{252}{1012}\frac{\max(0,t+10-252)}{t},
\qquad
\frac{252}{1012}\frac{\min(t,10)}{t}.
$$

These follow by fitting as many orthogonal directions as possible into the kernel or range. Every separate leaf predicts $10/1012$. At $t=1$ the coherent input can instead give zero or $252/1012$. Even at $t=242$, that packet can disappear completely while the worst joint error is only $10/252$.

**A single rate is much cheaper to guarantee.** Drop the requirement of a uniform body. Suppose only the mean for one effect proportional to a rank-$`m`$ projection $P$ must hold for all histories, with $`0<m<D`$. This requires $V^\dagger(P\otimes I)V=(m/D)I_L$ by polarization. The two orthogonal components of $V$ must then both have rank $L$, so

```math
r\ge\max\{\lceil L/m\rceil,\lceil L/(D-m)\rceil\}.
```

At equality take any two isometries into the two components, weighted respectively by $\sqrt{m/D}$ and $\sqrt{1-m/D}$, and add them. Thus **26 hidden dimensions** suffice to fix the three-packet rate for all 252 histories and their superpositions. Such a small space cannot even prepare one fully mixed 252-dimensional body from a pure history.

**The mean and the spread are separate.** A uniform draw over a basis diagonalizing $P$ has mean state $\tau$, as does a uniform draw over its Fourier basis. The first ensemble makes the packet probability either zero or $252/1012$. The second gives exactly $10/1012$ every time. The first variance is 253 times the complex uniform-sphere variance in R301 by its second-moment formula. Deriving one mean from the fall cannot by itself justify that choice of spread.
