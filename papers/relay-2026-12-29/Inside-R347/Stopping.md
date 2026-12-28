# Stopping early, stopping late and stopping in error

**R347 · Extensions and controls**  
[Main argument](Paper.md) · [Test the examples](index.html) · [Checks](Checks.md)

## Could the record have come from a whole normalized trace?

The [paper](Paper.md) assumes that a finite repeated unitary with faithful preparation accounts for the data. Under that premise there is an exact test for a possibly different finite realization with initial state $I/d$. Section 5 reconstructs a matrix algebra $\mathcal A$, its expectation functional $f$ and maps $T_{ab}(X)=A_a^\dagger X A_b$. Put $\Phi=s^{-1}\sum_a T_{aa}$. The following three tests are jointly necessary and sufficient.

1. $f(XY)=f(YX)$ for all basis elements, hence for all pairs. Equivalently, the state within each simple block is maximally mixed.
2. $f(\Phi(P))=f(P)$ on the minimal central projections $P$. The central weights are constant around each transport cycle.
3. Every central weight $p_\lambda$ is rational.

**Proof.** Any whole normalized trace realization has all three properties by unitary invariance and counting dimensions. The data fix the algebra, state and maps as in Section 5. On the center, $\Phi(P)=B^\dagger P B$ since this projection commutes with each $B^\dagger A_a$ and the normalized blocks sum in squares to identity. Hence the second test can be performed without knowing $B$. For sufficiency, remove multiplicities from a compatible faithful realization. Test 1 identifies the remaining state inside each sector. Test 3 permits the integer multiplicities $c_\lambda=d_{\rm tr}p_\lambda/q_\lambda$ from Section 7. Test 2 lets each step permute copies around a cycle. The normalized trace of this new realization agrees with $f$ on every effect, giving the same full process. This also proves the minimum formula. Rationality is an exact mathematical condition. Finite error bars usually contain both rational and irrational numbers.

A swap with a hidden qubit prepared in $\mathrm{diag}(0.7,0.3)$ has a single block of weight one. It fails the first test. It returns a biased state even when fed a maximally mixed signal, which a joint maximally mixed preparation cannot do. Conversely, scalar blocks can obey the first test but have unequal weights on a cycle. [trace_test.py](trace_test.py) gives exact examples and [the results](trace_test.txt).

## A state-restoring event changes the answer

Now allow a singular initial state. Suppose a known signal transition $e$ satisfies

$$
A_e\rho A_e^\dagger=p\rho,\qquad p>0.
$$

An input followed by a particular output restores the hidden state for this preparation. The condition must be supplied or established independently. Repeated observations of the same outcome rate do not guarantee it.

By equality of left Grams there is a unitary $B$ with $A_e\sqrt{\rho}=\sqrt{p}\sqrt{\rho}B$. Extend the partial isometry across the null spaces if needed. Write

$$
z_w=K_w\sqrt{\rho}(B^\dagger)^{|w|},\qquad V_a z=A_a z B^\dagger .
$$

The equal-length Grams are unchanged. We have $z_{wa}=V_a z_w$ and $z_{ew}=\sqrt{p}z_w$. Dividing the map for letter $e$ by $\sqrt p$ gives a letter fixing the initial vector. The spaces $`H_n=\mathrm{span}\{z_w:|w|=n\}`$ are nested, of dimension at most $`d\mathrm{rank}\,\rho`$. Indeed $B$ preserves the support of $\rho$ because the right support of $A_e\sqrt{\rho}$ is that entire support by rank equality.

If $r_n=r_{n+1}$ the space is invariant under every letter. **One exact table at length $n+1$ then suffices.** Its all-$`e`$ diagonal entry is $p^{n+1}$. Factor the table into columns with these inner products. Columns beginning with $e$, divided by $\sqrt p$, give a spanning family for length $n$. Matching those columns to their extensions by each last letter fixes the unscaled linear maps uniquely. The start vector is obtained by dividing the all-$`e`$ column by $p^{(n+1)/2}$. Different Gram factorizations amount to a common isometry. [Stop.lean](Stop.lean) proves predictive uniqueness and the intertwiner in the rescaled setting.

The unscaled maps taken as a signal block matrix form a unitary on signal times Hilbert-Schmidt space, by the original unitary on the left and the same unitary right multiplication on every component. Restricting to signal times the stabilized space is again unitary by finite dimensionality. This yields a simulator with a pure starting vector. Allowing mixed states may reduce physical cost.

The [eight scattering examples](scattering.txt) include a mixed state with herald probability $0.21$ and a conserving interaction. The [failed control](scattering.py) has ranks $1,1,1$ and an apparent reference which fails to restore the hidden state. The third call can give probability one where the extrapolation gives zero. The [binary examples](stop.txt) include a 128-position counter that postpones disagreement until its last position.

## A quantitative bound for a premature stop

Assume the restoring transition. Work in unscaled coordinates. Let $J$ embed signal times $H_n$ into the full space, $T$ the full unitary just described and $C=J^\dagger TJ$. Replace $C$ by a unitary polar factor $V$, completing it on its kernel. Then

```math
(TJ-JV)^\dagger(TJ-JV)=2(I-|C|),\qquad \delta=\|TJ-JV\|=\sqrt{2(1-\sigma_{\min}(C))}.
```

On signal times $H_{n-1}$ when $n>0$, $C$ preserves the norm, so $V$ agrees there with the exact step. The first $n$ uses are exact. One further use separates unit vectors by angle at most $2\arcsin(\delta/2)$ in the underlying real sphere. Tensoring with an independent tester and inserting common isometries preserves the bound. Triangle inequality over $t$ further calls gives the vector error bound

```math
2\sin\big(\min\{\pi/2,t\arcsin(\delta/2)\}\big).
```

This also bounds the difference of event probabilities after discarding registers, capped at one. It concerns the state before conditioning on rare outcomes. It requires a certified worst-direction defect. One can compute $C$ from exact overlaps at $n+1$ by using the initial letter $e$ for the embedding and final letters for the images. In [stop.py](stop.py) the discarded eigenvalue sum can be below $0.000025$ while the defect is $\sqrt{2}$. Another example reaches vector distance two and opposite interference at length 1025 with a defect near $0.00307$.

## A family that takes quadratically long

The general $d^2-1$ deadline is of the right order. Choose $`0<k<d`$ coprime to $d$, and $B e_j=e_{j-1}$ on a cycle. Let $v_j=e_j+e_{j+k}/2$. Let $W$ be the reflection $`I-2|v_0\rangle\langle v_0|/\|v_0\|^2`$. Use controlled $B,BW$. For a faithful start the first equality occurs at

$$
m=d-1+k(d-k).
$$

After removing $B^n$, expansion and subtraction of the idle choice at each slot give the span of all chronological products of the rank-one projections onto $v_j$, and identity. A nonzero product starting at $a$ and ending at $b$ is proportional to $|v_b\rangle\langle v_a|$. Consecutive nonorthogonal labels must differ by $0$ or $\pm k$ modulo $d$.

The first possible slot for a start label $a$ is $a$, counted from zero. Reaching $a+tk$ modulo $d$ takes at least $\min(tk,(d-t)(d-k))$ additional slots for $`0\le t<d`$. A forward step costs $k$, a reverse step costs $d-k$, a repeated label costs a full turn. Removing a backtrack saves a full turn. The cheaper monotone route attains the bound. The largest cost occurs uniquely at $t=d-k$.

The column matrix of the vectors is $I$ plus half a permutation, so they form a basis. In the outer-product basis identity has coefficient matrix the inverse Gram. Expanding the inverses as geometric series on the cycle gives entries proportional to $(-1/2)^u+(-1/2)^{d-u}$ at lag $uk$ modulo $d$, with common nonzero factor. None vanish. Thus the rank is the count of reachable pairs plus one, capped at $d^2$. The unique last pair would first occur at slot $d-1+k(d-k)$. The penultimate pair occurs one slot earlier, by taking $a=d-2$ and the same maximum cost. Identity fills the last direction then. Counting slots from zero gives the claimed $m$, since no earlier plateau can precede growth.

[general.py](general.py) checks reachable pairs for every coprime choice through dimension 31 and verifies matrix ranks directly at dimensions 5, 7 and 9. At $d=31,k=15$ the plateau starts at 270. [Horizon.md](Horizon.md) concerns a different deadline, the time to falsify a preassigned classical list of phases.

The nine-dimensional fixture uses a pattern related to the [18-vector construction of Cabello, Estebaranz and García-Alcaine](https://arxiv.org/abs/quant-ph/9706009). Its one-letter blocks are skew symmetric in odd dimension. Every linear combination has zero determinant since transposition preserves determinant and negation changes its sign. The exact-length spans nevertheless reach all 81 directions by length three in the [numerical check](general.txt).
