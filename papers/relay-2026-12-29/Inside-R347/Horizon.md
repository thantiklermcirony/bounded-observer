# How long can the clock hide its influence?

**Daniel John Murray · Bounded Observer · R347 · Detection horizons**

[Study guide](README.md) · [Formal replay lemma](Replay.lean) · [Checks](horizon.py) · [Numerical and exact results](horizon.txt)

A clock that remembers earlier choices may behave exactly like a list of delays fixed before the experiment. How long must one look before that explanation fails? The answer depends on which histories can be compared.

* For a specified family of three-slot tests, the last slot needed is at most the number of distinct frequencies actually present in one clock operator. Some examples attain that bound exactly. In the worst case the required length grows quadratically in clock dimension.
* Even with **every binary path comparison**, a clock of dimension $d$ can imitate a preassigned phase process for $2d-1$ slots and then fail at the next one. The exact worst case for this broader class of measurements remains open.

These results assume exact expectation values. They describe the duration of an experiment, not the number of independent repetitions needed for reliable inference.

## 1. The shorter common window

Count slots from zero. A two-level system drives a clock of dimension $d$ with conditional unitaries $B$ and $BW$. Let $W_t=B^{-t}WB^t$ and let $\rho$ be the initial positive definite clock state of trace one. The comparison of interest is

```math
D_{j,k}=\mathrm{tr}\big[W_k^\dagger(W_jW_0\rho W_j^\dagger-W_0\rho)\big],\qquad 0<j<k .
```

In each of two interfering paths, insert the same choice at slot $j$, or omit it on both. The paths use opposite choices at slots $0$ and $k$ and zero elsewhere. For a preassigned list of phases the common choice cancels on each realization. This remains true with arbitrary classical correlations between phases. The initial list must be independent of the path interventions.

Define $m$ as the complex dimension of the span of $W_t$ over all nonnegative $t$. If $B$ has $g$ distinct eigenvalues $b_a$ with spectral projections $P_a$, then $m$ is the number of **distinct ratios** $b_b/b_a$ with $P_a W P_b\ne0$. Indeed, grouping by that ratio gives a sum of independent matrices with coefficients equal to the ratio raised to the power $t$. Different groups occupy disjoint matrix blocks. The Vandermonde determinant then makes any $m$ consecutive terms a basis of the orbit span. This includes the case of repeated eigenvalues, coincident gaps and missing transitions. In particular

$$
m\le g(g-1)+1\le d^2-d+1.
$$

**Theorem.** If the $W_t$ do not all commute, some $D_{j,k}$ is nonzero with

$$
1\le j\le\min(d-1,\lfloor m/2\rfloor),\qquad 2j\le k\le m .
$$

Thus the last-slot index is at most $m$, or $m+1$ interactions including the initial one. A known dimension bound alone suffices by enlarging the search window.

**Proof.** Take $j$ least with $[W_0,W_j]\ne0$. Such a lag exists by time translation of any noncommuting pair. The operators $W_0,\ldots,W_{j-1}$ are simultaneously diagonalizable. Their successive unital algebras grow strictly, starting with dimension one before any operator is added. Otherwise a new member already belongs to the preceding algebra. Conjugation by $B$ in the specified direction would then take that finite algebra into itself, making every later member commute with the original one. A diagonal algebra has dimension at most $d$, so $j\le d-1$.

Extend the displayed trace formula algebraically to every nonnegative $k$. It vanishes automatically for $1\le k<2j$, since $W_k$ commutes with $W_j$ there. No measurement out of time order is required. At zero,

```math
-2\,\mathrm{Re}\,D_{j,0}
=\mathrm{tr}([W_0,W_j]\rho [W_0,W_j]^\dagger)>0.
```

The strict sign uses faithfulness. The adjoint at zero is in the span of the adjoints at slots $1,\ldots,m$. Hence the trace cannot vanish throughout that interval. Its first possible nonzero index there is $2j$. This proves both bounds. If the orbit commutes, simultaneous diagonalization gives a classical phase list on each joint eigenvector. Draw the list with its initial diagonal weight. This reproduces every binary path coherence, even if the clock state has off-diagonal entries.

[Replay.lean](Replay.lean) checks the underlying finite span and weighted commutator argument using a conservative block of $d^2$ future probes for a fixed middle choice. The common window, the first-lag refinement and the examples below are paper results.

### How large must a discrepancy be?

Let $p(x)=\sum_{k=0}^m a_k x^k$ be the monic polynomial with roots equal to the conjugates of the contributing ratios. It annihilates the adjoint sequence, $|a_0|=1$ and $\sum_{k=1}^m |a_k|\le 2^m-1$. For the first noncommuting lag this gives

$$
\max_{2j\le k\le m}|D_{j,k}|\ \ge\
\frac{\mathrm{tr}([W_0,W_j]\rho[W_0,W_j]^\dagger)}
{2\sum_{k=2j}^m|a_k|}.
$$

There is no uniform positive signal threshold from dimension alone. The commutator can approach zero, or a clock can place little weight on the distinguishing subspace.

## 2. The three-slot bound can be attained

Use two disjoint cycles of lengths $p,q=p+1$ for $p\ge2$. The free evolution $B$ shifts backwards on each. Write the sites as $a_i,b_l$ with indices reduced modulo their respective lengths. At time $t$, $W_t$ is the identity except on $(a_t,b_t)$, where its block is

```math
\begin{pmatrix} c&s\\-s&c\end{pmatrix},\qquad
0<c<1,\quad s=\sqrt{1-c^2}.
```

The initial diagonal clock state puts unnormalized weight $1$ on $a_0,b_0$ and $c$ everywhere else. The normalizer is $Z=2+(p+q-2)c$. This is a faithful state prepared at the chosen origin. It is not stationary under $B$.

All $pq$ different edges appear once before the orbit repeats. Each operator has an off-diagonal entry unique to its own edge, hence $m=pq$. Put $A=W_0\rho$. Its diagonal is constant $c/Z$. Its only off-diagonal entries are on the initial edge. Conjugating $A$ by $W_j$ leaves it unchanged for a disjoint edge. If the edge shares one endpoint with the initial edge, the difference has support only on the initial edge and on a pair **within one cycle**. It has zero diagonal. No later probe $W_k$ with $`j<k<pq`$ can overlap these entries. The first possible return is real,

$$
D_{p,pq}=2s^2(c-1)/Z\ne0 .
$$

This achieves the bound $m$ and gives last index $(d^2-1)/4$ on the odd dimensions $d=2p+1$. A spectator with positive initial weight gives the corresponding lower bound for one larger dimension. The upper and lower bounds therefore have the same quadratic order for this test family. The exact maximum at fixed $d$ has not been determined here.

**Why the restriction matters.** If the first differing choice is removed altogether, the other contrast $\mathrm{tr}[W_{2p}^\dagger(W_p\rho W_p^\dagger-\rho)]$ is already $(1-c)^2s^2/Z$. The example delays the specified test beginning with a differing choice at zero. It cannot be used as a quadratic lower bound for general intervention schemes.

## 3. A stronger obstruction for every binary history

Here the clock begins in the stationary maximally mixed state $I/d$. Set $h=d-1$ for $d\ge2$. Choose $`0<r<1`$, $s=\sqrt{1-r^2}$ and $z=\exp(i\pi/(2h))$. On the basis $e_0,\ldots,e_h$ define the unitary $C$ by

```math
Ce_l=e_{l+1}\ (0\le l<h-1),\qquad
Ce_{h-1}=r e_0+s e_h,\qquad Ce_h=z(s e_0-r e_h).
```

Take $B=C^\dagger$, $v_t=C^t e_0$ and $W_t=I-2v_t v_t^\dagger$. These are reflections. The first $h$ vectors are orthogonal. The first noncommuting lag is $h$, since $v_h=r e_0+s e_h$. Every block of $h$ consecutive reflections commutes internally.

### A phase list drawn before any interventions

Take slots $0,\ldots,2h$. The first $h$ slots have common eigenbasis $E=(e_0,\ldots,e_h)$. The last $h$ slots have common eigenbasis $F=C^{h+1}E$. At the middle slot $h$, compare the overlap matrices

$$
H=F^\dagger E,\qquad H'=F^\dagger W_h E.
$$

Their entries have identical moduli. To see this, put $g_t=\langle e_0,C^t e_0\rangle$. The recurrence from the definition of $C$ gives $g_h=r$, $g_t=0$ for $`0<t<h`$, and

$$
g_{2h}=r^2+s^2(-r)^{h-1}z^h .
$$

For example, after the first $h$ steps the component at $e_h$ can wait $h-1$ further steps there and return at the last step. An earlier return cannot complete another tour. Since $z^h=i$, replacing $g_{2h}$ by $g_{2h}-2r^2$ leaves its modulus unchanged. This is the entry linking $e_0$ and $v_{2h}$, up to complex conjugation. Only two rows and two columns can change because $v_h$ is orthogonal both to $e_1,\ldots,e_{h-1}$ and to $v_{h+1},\ldots,v_{2h-1}$. The other three moduli in that two-by-two corner follow by equality of unit row and column norms.

Draw $(l,a)$ with probability $|H_{la}|^2/d$. At the early slots assign the eigenvalues on $E_a$, and at the late slots those on $F_l$. At slot $h$ assign the phase $`H'_{la}/H_{la}`$ on every nonzero weight. The modulus calculation makes this a valid phase. A classical binary delay model may use arbitrary unit phases. Requiring the middle phase to be a reflection eigenvalue would be a stricter model.

For any binary input path, its conditional clock matrix between the two bases has entries $H_{la}$ times the product of the assigned phases for its selected slots. Taking the normalized trace inner product for two paths therefore gives precisely the classical average of their relative phases. Equality holds for every pair of paths, so also for experiments formed by taking coherent combinations of these paths, with intermediate interventions on the system and spectator registers. The clock itself remains inaccessible. The chosen phase distribution need only reproduce the finite window and can be extended arbitrarily beyond it.

### The very next slot breaks the match

At $k=2h+1$ the comparison with middle choice $h$ has value

$$
D_{h,2h+1}=\frac4d\big(
|g_{2h+1}-2g_h g_{h+1}|^2-|g_{2h+1}|^2\big).
$$

For $h\ge2$, $g_{h+1}=s^2z$ and $g_{2h+1}=2rs^2z+s^2(-r)^h z^{h+1}$. These follow by expanding the possible returns to $e_0$ as above. The last term is orthogonal in complex phase to the first. Hence $D_{h,2h+1}=-16r^2s^4/d$. When $h=1$, direct multiplication gives $-16r^2s^2/d$. Neither vanishes.

Thus even the complete data from the first $2d-1$ slots can agree with a classical delay process. The $`2d`$th interaction can be decisive. This gives a linear lower bound for **all** binary path comparisons and a quadratic upper bound from section 1. At $d=2$ both give four interactions. The remaining dimension gap for unrestricted comparisons is a specific open problem.

The [script](horizon.py) verifies exact rational contrasts on two cycles, compares the full path coherence matrices for the reflection examples through dimension four, and samples larger examples. A finite check supports the constructions. The general bounds follow from the arguments above.
