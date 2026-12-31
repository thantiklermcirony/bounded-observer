# One bound for every record of a given source

**Daniel John Murray · Bounded Observer · R497 · 31 December 2026**

[Guide](README.md) · [Direct estimate](Direct.md) · [Exact decision theorem in R491](../Draft-R491/Main.md)

A reference can look unchanged on average while behaving differently on a rare input. The useful quantity here is the total change in the joint distribution of messages and answers. A single comparison works simultaneously for all finite ensembles of the same mean, even for an observer holding a quantum extension of that mean.

## The reader and its comparison

A covariant finite device reads a signal with $m$ distinct energies and an independent $k$-dimensional reference in state $c$. Its output is a zero-energy classical record and the reference. Other factors may be discarded. Write $\mathsf M$ for the induced classical channel on the signal with $c$ fixed and $B_y$ for its effective measurement effects. Choose a mean signal state $\rho$, form its cells and pinching $\mathcal P$ as in [the theorem](Direct.md), and let $\delta_C$ be the trace distance between the final reference marginal on $\rho$ and $c$, ignoring the answer.

For every extension $\eta_{SA}$ of $\rho$ by a finite register $A$ the output satisfies

```math
 \frac12\|(\mathsf M\otimes I_A)(\eta)
       -((\mathsf M\circ\mathcal P)\otimes I_A)(\eta)\|_1
 \le \min\{1,\tfrac12 K(m,k)\delta_C^{1/H(k)}\}.
 \tag{1}
```

Here $I_A$ is the identity channel. The comparison $\mathsf M\circ\mathcal P$ uses the actual measurement on the cell-pinched input. The estimate is uniform over extensions of **this marginal**. A supremum over arbitrary signal states would change the return promise.

In particular take $\eta=\sum_x p_x\rho_x\otimes |x\rangle\langle x|$ with $\sum_xp_x\rho_x=\rho$. Define $q(y|x)=\mathrm{Tr}(B_y\rho_x)$ and $q_0(y|x)=\mathrm{Tr}(B_y\mathcal P(\rho_x))$. The left side of (1) is exactly

```math
 \sum_x p_x\,\mathrm{TV}(q_x,q_{0,x}),\qquad
 \mathrm{TV}(v,w)=\tfrac12\sum_y|v_y-w_y|.
```

The same upper bound controls the change in any expected payoff valued in $[0,1]$. This comparison belongs to the exact-return closure of [R491](../Draft-R491/Main.md), which allows the dimension of the returning reference to vary for approximation. It need not be achieved with the same finite reference. The estimate has no factor counting messages, outputs, cell pairs, signal degeneracies or inverse eigenvalues.

## A spectator that fixes the mean

Choose an orthonormal eigenbasis $\xi_j$ on the support of $\rho$ with eigenvalues $w_j>0$ respecting its cell blocks. Attach a spectator with a basis vector of energy $-e_{C(j)}$ for each $j$, using one representative signal energy per cell. Put

```math
 |\psi\rangle=\sum_j\sqrt{w_j}\,|\xi_j\rangle |j\rangle.
```

Every occupied total energy here lies in $\Gamma$. In particular the endpoint rotation given by any character of $\Delta/\Gamma$ fixes $\psi$. At intermediate times the phases need not agree.

Run the reader on signal and reference only. The reference marginal is exactly that on the mean. Write $\Xi=(\mathsf M\otimes I)(|\psi\rangle\langle\psi|)$ and let $\mathcal D$ pinch the spectator by cells. Applying the signal pinching to the purification has the same effect as pinching its spectator because each $\xi_j$ is supported in its named cell. It remains to bound $`\|\Xi-\mathcal D\Xi\|_1`$.

## Why the same constants work

Build the path of [Sections 1 and 2](Direct.md) for the reader alone. Use one variable per distinct signal energy and one per reference basis vector. The output record has phase zero. Each gap constraint row has a signal difference and at most two positive and two negative reference contributions. Its Euclidean norm is at most four. Thus $R=(m+k)4^{m+k}$ still suffices. The spectator uses the **negative of the chosen signal coordinate**, also bounded by $R$. It remains untouched and adds no constraints.

The fed input $\psi$ has path frequencies of magnitude at most $2R$. A Kraus shift of the reader has magnitude at most $3R$. With the spectator included the environmental frequencies have magnitude at most $4R$. Consequently the cross identity (2) in [Direct](Direct.md) holds with $\alpha(t)$ the expectation of the joint input rotation on $\psi$, and the bound (3) uses
$$
 4\pi R+8\pi\sqrt{k}R\le40\sqrt{k}R.
$$
At the endpoint the input is fixed, the reference channel is covariant under its reference rotation, and the retained output transforms by the spectator rotation. These are all the representation properties required in the remaining proof. Allow any Hermitian contraction on the joint spectator and record in place of the system observable. Average the endpoint estimate over the same characters. The differences of the spectator energies belong to $\Gamma$ exactly for equal cells, so the average gives precisely $\mathcal D$. This proves (1) on $\psi$.

For a general extension purify $\eta_{SA}$ further on $SAB$. In the same eigenbasis its vector has the form $\sum_j\sqrt{w_j}\xi_j\otimes v_j$ with orthonormal $v_j$ in $AB$, by taking the $S$ marginal. Apply the isometry $|j\rangle\mapsto v_j$ to the spectator and discard $B$. This channel commutes with the reader, which acts on the other factor. Trace norm contraction proves (1). The spectator and this last channel are mathematical comparisons. No physical access to the purification is assumed.

## Why averaging matters

Give the signal $|2\rangle$ prior $1-p$ and $(|0\rangle\pm|1\rangle)/\sqrt2$ prior $p/2$ each, for $`0<p<1`$. The mean is diagonal. Use a unit-gap reference qubit in $|+\rangle$. First test whether the signal is in the rare subspace. In the frequent case leave the reference untouched. Otherwise measure the symmetric and antisymmetric combinations of $|0,1\rangle$ and $|1,0\rangle$, tossing a fair coin on the other joint energies. All tests commute with total energy. The two rare rows differ by $1/2$ in total variation, while their pinched rows are identical. Yet $\delta_C\le p$ by convexity. At least one rare row remains at distance $1/4$ or more from any common row as $p$ decreases. There is no uniform convergence of individual rows without a lower bound on their probabilities.
