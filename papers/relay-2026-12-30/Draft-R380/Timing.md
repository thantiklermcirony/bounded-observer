# How to make finite memory visible by moving a pulse

**Daniel John Murray · Bounded Observer · R380 · 29 December 2026**

[Lean proof](Frame.lean) · [Dependency report](Frame-log.txt) · [Direct test](placement.py) · [Monitoring test](monitor.py) · [Repeated use](Reader.md)

## The question and the quantifiers

Independent service means a specified channel after every intervention, including interventions entangled with a reference or conditioned on past outputs. Our two targets are dephasing in a known computational basis and complete replacement by $I/2$. The alternative repeats the same unknown unitary on a qubit and inaccessible memory of dimension at most $D$, with no extra state, side channel or fresh hidden inputs. The experimenter has trusted controls, a private schedule and a query clock. Count calls in ordinary causal order. The initial state of the memory is arbitrary and may be correlated with earlier records. The new control registers begin independent of it. A dimension of four means room for two qubits.

Choose **one** binary experiment before learning the unitary or its state. Let $H_0(D)$ be the minimum number of calls such that every allowed finite device has a different answer **probability** from the independent target. The definition permits either direction of difference. Our constructions even give a common sign.

| Target | Necessary | Sufficient | Signed mean contrast at that upper bound |
|---|---:|---:|---:|
| Dephasing | $D+1$ | $4D-2$ | $1/(2D-1)^2$ |
| Replacement | $D+1$ | $8D-2$ | $1/(4D-1)^2$ |

The [lower bound](Lower.md) already holds with maximally mixed memory and unrestricted tester storage. It therefore holds also for the larger alternative here. The bounds establish linear growth, leaving the best constants open. The [six-call optimum](../Draft-R379/Six.md) used the much stronger promise of four exact calls and minimal tracial memory. A zero-probability event on every finite mechanism is a different demand, analysed in [Prior.md](Prior.md).

## 1. Interference inequality

Take two unitary actions $U,V$ in dimension $d>0$. Write the initial density matrix as $FF^\dagger$ with $`\|F\|_F=1`$. A purification outside the device is harmless when left untouched. Take $J,K\ge2$. Choose a positive separation $j=|a-b|$ from a uniform ordered pair of distinct integers in $[0,J-1]$. Thus $w_j=2(J-j)/[J(J-1)]$. For $`0\le r<K`$ define forward histories

```math
 W_{rj}=U^{K-1-r}V^jU^r,\qquad
 g_j=\left\|\frac1K\sum_r W_{rj}F\right\|_F^2,\qquad g=\sum_{j=1}^{J-1}w_jg_j .
```

Run these histories in superposition controlled by a uniform $K$-level register and test its return to the uniform state. Its return probability is $g$. A smaller version samples a uniform pair $r\ne s$, runs the two histories on the arms of one qubit and measures its $X$ sign. Averaging the cross terms gives $c=(Kg-1)/(K-1)$. Each history takes $K-1+j$ calls. Then
$$
 g\ge \frac{J-d}{d(J-1)},\qquad
 c\ge b(d,J,K)=\frac{JK-d(J+K-1)}{d(J-1)(K-1)} .
$$
These decrease with the dimension bound. At $J=K=2d$ the sign is at least $1/(2d-1)^2$. This is the first total length certified positive by this inequality. For $S=J+K\le4d-1$, the integer maximum $\lfloor S^2/4\rfloor$ of $JK$ is at most $d(S-1)$ (check $S=4$ and $4d-1$ by convexity, with $d=1$ vacuous). At $J=K=4d$ the stronger signal is $(8d+1)/(4d-1)^2$.

### Proof

Stack the $K$ matrices $V^aU^rF/\sqrt K$ as a single unit vector $Y_a$ in a direct sum with the Hilbert–Schmidt inner product. The operation on $V^a$ is linear and the powers span at most $d$ dimensions by Cayley–Hamilton. The Gram matrix of the $J$ vectors has trace $J$ and rank at most $d$. Cauchy on its nonzero eigenvalues gives the [Welch bound](https://doi.org/10.1109/TIT.1974.1055219)
$$
 J^2/d\le \sum_{a,b}|\langle Y_a,Y_b\rangle|^2.
$$
For $b\ge a$, the inner product equals
$$
 \left\langle F,\frac1K\sum_r(U^r)^\dagger V^{b-a}U^rF\right\rangle_F.
$$
Cauchy and a common left multiplication by $U^{K-1}$ bound its squared modulus by $g_{b-a}$. For the other order conjugate the inner product. The diagonal gives exactly $J$. Thus $J^2/d\le J+J(J-1)g$. Substitution proves both bounds. The adjoints appear only in the proof.

### Where the founding law enters

Let $W$ be the programme's return table satisfying the precise Law in InsideKernel.Reconstruction with $W(1)\ne0$. Suppose the action monoid includes two reversible elements $u,v$ with the star as two-sided inverse. Set

```math
 x_{ab}=(v^a)^*v^b,\qquad z_{abr}=(u^r)^*x_{ab}u^r .
```

Front380.from_law proves, with all indices starting at zero and including the diagonals,

```math
 \sum_{a,b<J}\sum_{r,s<K}\mathrm{Re}\,W(z_{abr}^*z_{abs})\ge J^2 K^2 .
```

The representation theorem converts $W$ to an unnormalized matrix trace with $W(1)=d$. The normalized average is at least $1/d$. For tracial input each sum over $r,s$ is the squared Frobenius norm of the summed conjugates. Swapping $a,b$ takes the adjoint of that sum and preserves its norm. This gives the tracial experiment after normalization. Specific nontracial preparations require the separate arbitrary-state argument above.

Frame380.single_device checks that argument through the forward-word tally

```math
 d\sum_{a\ne b}\left(\left\|\sum_r W_{r,|a-b|}F\right\|_F^2-K\right)
 \ \ge\ JK[JK-d(J+K-1)] .
```

Divide by $dJ(J-1)K(K-1)$ to obtain the sign bound. The law has substantive positivity, composition and finiteness content. It supplies neither a qubit interface nor a chosen pair of reversible controls, a calibrated state or the Born readout by this proof alone.

## 2. One port used over and over

Set $d=2D$ as an upper bound and $V=(X\otimes I)U$. At a selected step apply a bit flip to the exposed qubit just after the call. The box always receives the same kind of call. No controlled version of the unknown unitary is needed. For any two placements $`r<s`$, their first differing flip is after call $r+1$. The ideal port has just become block diagonal in the computational basis, also in the cross term because the histories are still identical. The one-sided flip makes that cross term off-diagonal on the port. There is at least one further call. Independent dephasing or replacement sends the cross term to zero, and later linear maps preserve zero. Thus the ideal return is $1/K$ and its pair sign is zero. This proves the $8D-2$ upper bound for both targets with arbitrary joint input.

**Equality for all initial states.** Write $\zeta=\exp(i\pi/D)$. Let $A$ be the diagonal clock with entries $\zeta^{2k}$ and $B$ the cyclic shift on $D$ letters. Set $U=\mathrm{diag}(A,\zeta B)$. Its spectrum runs through all $2D$ roots once. For $K$ a multiple of $2D$ the average over conjugation by $U^r$ keeps exactly the diagonal in the eigenbasis of $U$. Odd powers of $V$ have zero diagonal. Even powers are
$$
 V^{2t}=\zeta^t\mathrm{diag}((BA)^t,(AB)^t).
$$
The first block shifts the clock labels by $t$, the second shifts the Fourier labels by $\pm t$. Both diagonals vanish unless $D\mid t$. At multiples of $D$ the products are equal scalar phases, since each basis vector then encounters every clock entry equally often. Hence $g_j$ equals one on multiples of $2D$ and zero elsewhere. For $J$ a multiple of $2D$, summing the triangular weights gives $(J/d-1)/(J-1)$ as claimed.

## 3. Paying for a monitor halves the dephasing bound

Let $A=U_{00}$ and $B=U_{11}$ be diagonal port blocks, contractions on the hidden space. Start the exposed port at zero. In place of the letters $U,V$ above schedule bits 0,1. Flip before and after a call when the scheduled bit is 1. Increment a private counter modulo $N+1$ if the residual port bit is 1, where $N=J+K-2$. This is a coherent controlled permutation. At most $N$ increments are possible, so the zero sector consists precisely of paths where every requested basis value returned correctly. On these paths the port ends at zero and the hidden evolution is
$$
 P_{rj}=A^{K-1-r}B^jA^r .
$$
Count any nonzero counter as a hit. When clean, count return of the register or the plus sign of the pair as a hit. No outcome is discarded. Independent dephasing returns each requested bit but erases all interference between distinct schedules at the first differing bit, so its hit probabilities are $1/K$ and $1/2$.

The complementary probability is the norm squared of a vector of **unnormalized** clean amplitudes. For the register use all components of the projection orthogonal to the uniform state of $`(P_{rj}F/\sqrt K)_r`$. For a pair use $(P_{rj}-P_{sj})F/2$. Stack the choices with square-root weights. The resulting vector is polynomial in entries of $A,B$, containing no conjugates of them. Take separate singular value decompositions, hold the outside unitaries fixed and replace each singular value by one complex disk variable, shared across every occurrence of that block. The norm cannot exceed its maximum on the torus. Indeed support the vector at the interior point with a norm-one scalar functional and apply the maximum modulus principle in each variable. At the boundary both blocks are unitary and jointly realizable by a controlled direct sum. Section 1 applies there in dimension at most $D$. It therefore bounds the hit rate from below for every unitary box. Taking $A,B$ equal to the clock and shift gives equality for multiples $J,K$ of $D$, since the clock average erases every nontrivial shift. This proves the $4D-2$ upper bound.

### An exact reduction for general testers

For this dephasing target one can optimize worst-case acceptance of independent service over just the controlled direct sums. Take any purified fixed-order tester. Coherently copy the input basis bit to a clean ancillary bit before each call. XOR the output bit into that ancillary bit after the call. Retain the bits and require them all zero before accepting the independent model. For ideal dephasing and controlled direct sums they always return zero and the original tester is unchanged. For arbitrary devices the all-zero branch substitutes the two contractions in the original circuit. Its acceptance amplitude, including a fixed square root of the final effect, is a vector polynomial, so the same maximum argument applies. Conversely controlled devices are a subset. Thus the optimal worst-case false acceptance at a fixed ideal rate is identical in the two classes when tester storage is unconstrained. The tape of flags costs resources. For replacement even a perfect device changes basis bits, so the argument does not transfer.

## 4. Scope

These are statements about stipulated models. The matrix inequalities have machine proofs. The circuit translations, sharpness examples, maximum-modulus argument and statistical use are written proofs for review. [The separate pulse experiment](Echo.md) uses less protected coherent space under different assumptions. [The support test](Prior.md) can use much more space. No observed signal or claim of priority follows from these comparisons.
