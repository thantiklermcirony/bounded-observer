# Can every site in one world have the locally best interaction?

**Daniel John Murray · Bounded Observer R584 · Compatibility theorem on paper**  
[Which interaction is selected locally?](Persistence.md) · [The active table](Pressure.md) · [Finite fee version](Clipping.md) · [Lean steps](Network.lean) · [Axioms](Network-log.txt) · [Controls](network.py) · [Transcript](network.txt)

**No, in the following finite qubit model.** Give every site its own bias, transfer time, number of protected copies, target capacity and energy scale. Even this freedom is insufficient. If every site has the ideal exchange table seen through that site, all interacting components are isolated pairs and every transfer is balanced. At a finite positive service optimum the transfer is tilted, so universal simultaneous attainment is impossible.

This result changes how the local inference should be used. A physical observer may be a selected subsystem of a larger world. Requiring every microscopic part of that world to be an equally optimized observer is a substantially stronger hypothesis. In this model it fails.

## 1. Precisely what is being joined

There are finitely many qubits with one fixed Hamiltonian $H$ in common physical units. There is no extra external tensor factor in this theorem. At site $i$ the stationary reference has odds $r_i\in(0,1)$ and is independent across that cut. Imposing this at every site makes the state a product. Write $n_i=|1\rangle\langle1|$ at that site, $\lambda_i=-\log r_i$, and $\Lambda=\sum_i\lambda_i n_i$. The state is proportional to $e^{-\Lambda}$. There is no assumed graph, metric or ordering of the sites.

Assume the following **local conclusion** for each $i$. A change of basis on the other qubits identifies a ladder of length $D_i\ge2$ and an arbitrary residual system. Their state factors into weights proportional to $r_i^j$ on the ladder and an independent faithful residual state. There is a separate Hamiltonian on the residual system. In the chosen basis the remaining Hamiltonian has vacuum energy zero, top energy $(m_iD_i-1)w_i$, and on each pair $|1,j-1\rangle,|0,j\rangle$ the matrix

```math
 w_i\left[(m_i j-1)I+
 \begin{pmatrix}a_i&\sqrt{a_i(1-a_i)}\\
 \sqrt{a_i(1-a_i)}&1-a_i\end{pmatrix}\right],
 \quad w_i>0,\quad 0<a_i\le1/2 .
```

The separate term can include energy zeros. We assume $m_i\ge2$. Each change of basis may be different. There is **no** assumption that the different ladders are physical neighbors or even identified by the same hidden coordinates.

[Pressure](Pressure.md) supplies this table with $a_i<1/2$ at the positive optimum of a finite price. [R583](../Draft-R583/Repeat.md) supplies the balanced case at the perfect price bound. The following proof uses only the table and factorization. It does not presume global work control.

## 2. Longer ladders conflict with a single energy function

For any site put $u_i=(m_i-1+a_i)w_i$. Its operator difference between occupied and empty blocks on the same interior is

$$
 H_{11}^{(i)}-H_{00}^{(i)}=u_i I+w_i a_i P_i ,
$$

where $P_i$ projects onto the strictly interior ladder levels $1,\ldots,D_i-2$. This follows by subtracting the two diagonal entries at each hidden level, including both singletons.

Now vary a **mathematical** parameter $s$ in the normalized matrix $e^{-s\Lambda}$. This requires no physical change in temperature or ability to prepare that matrix. Let $E(s)=\mathrm{tr}(H e^{-s\Lambda})/\mathrm{tr}(e^{-s\Lambda})$. In the original product coordinates differentiate each binary weight in turn. In the hidden basis belonging to $i$, raising the reference state to power $s$ raises its ladder weights to the same power. Thus with $z_i=e^{-\lambda_i s}$ and $S_D(z)=1+\cdots+z^{D-1}$,

$$
 -E'(s)=\sum_i\frac{\lambda_i z_i}{(1+z_i)^2}
 \left[u_i+w_i a_i\left(1-\frac{1+z_i^{D_i-1}}{S_{D_i}(z_i)}\right)\right].
$$

This holds first for real $s$. Both sides are quotients of finite sums of exponentials, so the identity continues meromorphically. Equivalently clear denominators and use uniqueness of analytic continuation of an entire function. A derivative of a meromorphic function has zero residue at every pole, by termwise differentiation of a Laurent series. Every constant inside a squared-bracket contribution also multiplies a derivative, that of $-z_i/(1+z_i)$.

Suppose some $D_i>2$. Put $`B_*=\max_{D_i>2}D_i\lambda_i`$ and inspect $`s_*=2\pi i/B_*`$, with $i$ in the numerator the imaginary unit. Terms with $D_i=2$ have zero interior contribution. Among the others only indices attaining the maximum can have a pole here. At such an index write $D=D_i$ and $\zeta=e^{-2\pi i/D}\ne-1$. The derivative of $S_D(e^{-\lambda_i s})$ at $`s_*`$ is $D\lambda_i/(1-\zeta)$. The residue of the nonconstant term is therefore

```math
 -\frac{w_i a_i}{D}\frac{1-\zeta}{1+\zeta}
 =-\mathrm i\,\frac{w_i a_i}{D}\tan(\pi/D).
```

All these imaginary parts are strictly negative. They cannot sum to zero. This contradicts the existence of the single energy function. **Every $D_i$ is two.** This argument permits unequal and incommensurate odds. For identical odds there is a simpler check. The hidden multiplicity polynomial $(1+x)^{n-1}$ would have to be divisible by $S_D(x)$, whose first nontrivial root differs from $-1$ for $D>2$.

## 3. Two levels force a physical partner

Now every diagonal increment is scalar. Expand $H-\sum_i u_i n_i$ in tensor products of $I,Z,|1\rangle\langle0|,|0\rangle\langle1|$. No term can contain even one $Z$, since taking the diagonal difference there would detect exactly those coefficients. At a site of **smallest** $\lambda_i$ define

$$
 S_i=H_{01}^{(i)}/[w_i\sqrt{a_i(1-a_i)}].
$$

This is the hidden forward step of a two-level ladder in possibly very complicated coordinates. The table and the hidden state imply

$$
 S_i^2=0,\quad S_i^\dagger S_i+S_i S_i^\dagger=I,\qquad
 [\Lambda_{\rm rest},S_i]=\lambda_i S_i .
$$

The last relation follows either from the geometric weights or by commuting with the log density. On the hidden vacuum $S_i^\dagger$ vanishes because it would lower the label below zero. Thus $S_i$ takes the vacuum to a unit vector of label $\lambda_i$. Only a single excitation on a site with that same minimum label can contribute. The squared magnitudes of the coefficients of single raising operators in $S_i$ sum to one. Indeed terms with a lowering factor kill the vacuum, and terms with a diagonal $Z$ factor have already been excluded.

Take the normalized trace of $S_i^\dagger S_i$. It is exactly $1/2$ by the anticommutator. The tensor strings in the expansion are orthogonal for normalized trace. Each singleton has squared norm $1/2$. Those singletons already exhaust the full squared norm. Every longer string has strictly positive squared norm, so its coefficient must vanish. Finally $S_i^2=0$ leaves only one singleton, since two distinct nonzero coefficients would give twice their product on their joint raising string. Thus $S_i$ is a single physical raising operator at a partner $j$, up to phase.

The separate hidden generator in the table commutes with this raising operator and its adjoint. It must therefore act as identity on that partner. The pair is completely separate from the rest of $H$. In particular $S_j$ is the reverse physical partner operator on $i$, and its bias equals that of $i$. Comparing the occupied increments from the two ends gives

$$
 u_i=(m_j-a_j)w_j,\qquad
 u_j=(m_i-a_i)w_i .
$$

Adding yields $(1-2a_i)w_i+(1-2a_j)w_j=0$. Each summand is nonnegative. Hence $a_i=a_j=1/2$. Equality of the coupling magnitudes then forces $w_i=w_j$ and $m_i=m_j$.

Remove the pair and repeat. For clarity, removing it does not require a cancellation assumption about tensor factorizations. For a remaining site its operator $S$ acts as identity on all removed qubits by the actual decomposition of $H$. All three displayed identities descend to the remaining factors. The separate generator commutes with $S,S^\dagger$ there too, after subtracting the removed Hamiltonian. The minimum-label proof therefore continues. A lone site is impossible. Conversely any disjoint set of balanced pairs of equal within-pair odds, with the indicated matching parameters, gives exactly these local tables.

A stronger hypothesis of unrestricted **global** passivity across copies need not hold for a collection of independent pairs. The converse here concerns the tables and port access.

## 4. A uniform gap for arbitrary interactions with global work protection

Could larger worlds bring every site arbitrarily close to best performance? Here is an answer using a stronger work principle but **no restriction on the order of interactions**.

Fix common $r,D,m,T$ and a common price $\lambda$ above onset. Consider $n$ identical, independently biased qubits with a stationary reference and one common $H$. In this section require that no **global** unitary on $m$ copies of the whole system extracts work. Work in time units $T$. Apply the transfer experiment separately at every site, using fresh copies. Use either the hard cutoff everywhere, or the finite fee of [Clipping](Clipping.md) with strict margin, including its three-level example. Denote by $\epsilon_i$ the deficit from the local optimum $\Gamma$, adding the fee times the tail in the latter case. Then

$$
 \boxed{\inf_{n,H}\ \frac1n\sum_{i=1}^n\epsilon_i>0.}
$$

The infimum here is for fixed target parameters and fixed fee convention. It is a strict existence result. No useful optimal numerical constant is claimed.

**Proof for large $n$.** Suppose, to the contrary, there is a sequence with vanishing mean loss and $n\to\infty$. Each loss is nonnegative. Choose a site with vanishing loss. Since all biases are identical, the total count commutes with the Hamiltonian. Write $l_j,h_j,E_j$ for minimum, maximum and uniform mean energy at total count $j$, $w_j=h_j-l_j$, $W=\max w_j$. The swap with $m-1$ widest labels gives $l_{j+1}-h_j\ge(m-1)W$. Here all states can be used in the swap.

Apply the spectral inequalities of [Persistence, sections 3–4](Persistence.md) directly to these **full** count sectors. Their derivation requires the displayed gap inequality, so dropping silent motion by changing the algebra is unnecessary here. The chosen site's small loss gives $`W\to y_*`$, active occupied weight $k\to K$ and active weighted sum of $`|w_j-y_*|`$ tending to zero. With a finite fee use the strong directions of Clipping. A loaded port sees count $J+1$ with $J$ binomial on $n-1$ trials at occupation $q=r/(1+r)$. Therefore

```math
 \mathbb E\,w_{J+1}\ge K y_*-o(1).
```

A second identity uses **all** the sites. For an empty port with exactly $J=j$ occupied neighbors elsewhere, uniform averaging over the choice of port makes the diagonal energy average exactly $E_j$. The loaded average is $E_{j+1}$. Each configuration is counted equally at its own total occupation. Thus with $b_j=E_j-l_j\in[0,W]$,

```math
 \begin{aligned}
 \frac1n\sum_i C_i&=\mathbb E(E_{J+1}-E_J)\\
 &\ge(m-1)W+\mathbb E w_J+\mathbb E(b_{J+1}-b_J)\\
 &\ge(m-1)W+\mathbb E w_{J+1}-2W\,d_{\rm TV}(J,J+1).
 \end{aligned}
```

The last factor tends to zero. Indeed for a unimodal probability list the distance to its unit shift is its largest atom, and Stirling's formula gives order $n^{-1/2}$ for these binomial laws at fixed bias. One can save a factor two by grouping $w_j-b_j$ before shifting. In particular the mean cost has lower limit at least $`(m-1+K)y_*`$.

On the other hand, vanishing average loss forces the mean cost to converge to that of the efficient ladder. To see this, all but a vanishing fraction of the sites have small loss by Markov's inequality. Their $p_i$ approach the same $`p_*`$ uniformly as the threshold goes to zero by the one-wait forecast bound. In the fee case their tail probabilities tend to zero as well. Both observables are bounded on the remaining sites. Averaging the definition of loss therefore gives

```math
 \frac1n\sum_i C_i\ \longrightarrow\
 C_*=[m-1+(1+r)K a_*]y_*
 \ <\ (m-1+K)y_* ,
```

since $`(1+r)a_*<1`$. This contradiction rules out every sequence with growing size.

**Bounded sizes.** Pass to a subsequence at fixed $n$. All site losses then vanish. The widths are bounded by the same argument. All consecutive gaps are nonnegative. From the exact averaged cost identity their binomial average is bounded, and every binomial weight is strictly positive at fixed $n$. Set the vacuum energy to zero. Every eigenvalue is now uniformly bounded by summing the finitely many widths and gaps. Extract a convergent subsequence of matrices. Stationarity, global work protection and the hard cutoff if used are closed conditions. Each site's cost and finite transfer probabilities are continuous. The limit would attain every local optimum, contradicting sections 2–3 since $`a_*<1/2`$. This proves the assertion.

For related results under more limited work access see [two-body interactions](Pair.md) and [bounded interaction order](Local.md). Neither the exact nor the global argument converts a finite qubit result into a conclusion about all possible worlds. The physical choices still open include prior correlations, inequivalent roles for a sensor and a memory, a continuous supply of new systems, and limits on which operations are possible.
