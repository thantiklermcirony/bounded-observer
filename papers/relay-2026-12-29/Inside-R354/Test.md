# Two tests starting from records

**R354 · What an observer can check about hidden motion**

[Conservation in Lean](Witness.lean) · [Return in Lean](Back.lean) · [Examples](witness.py) · [Checked output](witness.txt) · [Construction](Surface.md)

Can finite readings identify conservation without learning every matrix element? Which response requires fresh preparation?

## 1. Test a change using two layers

Assume the programme's finite return law on words with composition and reversal. In the representation furnished by that law $`F(a)=\mathrm{tr}\,A`$, with reversal represented by the adjoint. Thus the weight $`F(a^*a)`$ is a squared Hilbert–Schmidt norm. Equality of represented words can be tested by the squared norm of their difference expanded in four trace terms. All zero tests below mean exact population statements.

Test $U^\dagger U=I$ and a joint sharp reading by testing that the words $P_i$ are self-adjoint idempotents with pairwise zero products and traces adding up to the full trace. This excludes an omitted sector. Assume positive dimension $d=F(1)$. Supply the regional source $n$ and additive layer counts $m_\ell$, $\ell=1,\ldots,k$ as calibrated functions of the bins. A turn alone gives a residue modulo six. Using it as an integer difference requires a separate range bound or an unwrapped counter.

Prepare $I/d$, read, apply $U$ and read again. For first and last bins $i,j$ the joint probability is $`\|P_j U P_i\|_{\rm HS}^2/d`$. Choose two layers $\ell,\ell'$ independently and uniformly **with replacement**, independently of the motion. Keep the same chosen labels for both endpoints. Form

$$
X_\ell=k\Delta m_\ell-b\Delta n,\qquad Y=X_\ell X_{\ell'}.
$$

It suffices to read the joint coarse bins for $n$ and the selected counts. For this preparation summing over unobserved bins gives exactly the coarse probabilities, since different matrix blocks are orthogonal in Hilbert–Schmidt inner product. This simplification can fail for a coherent preparation.

Let $M=\sum m_\ell$ and set $G_b=\sum_i(M(i)-b n(i))P_i$. Conditional on bins the mean product is $(\Delta M-b\Delta n)^2$. A block of the commutator is the corresponding signed difference times $P_jUP_i$. Hence

```math
W(b)=\mathbb E Y=\mathbb E(\Delta M-b\Delta n)^2
=\frac{\|G_b U-U G_b\|_{\rm HS}^2}{d}.
```

Zero means that on every possible input, all spectral sectors of $G_b$ are preserved by this tick. [Witness354.law](Witness.lean) checks the equivalence with commutation directly from the scalar law. Its score is $dk^2 W$ before normalization. The trace formula for the magnitude is written above. Testing each singleton region suffices for all region sums. Preparing only a component in which the constraint is already constant tells us nothing about other sectors.

When $\mathbb E[(\Delta n)^2]>0$, least squares gives

```math
b_*=\frac{\mathbb E[\Delta M\,\Delta n]}{\mathbb E[(\Delta n)^2]}.
```

If the source never moves relative to the region the coupling is unidentified. In [two equally weighted swap blocks](witness.txt), the slopes $+1$ and $-1$ can each hold exactly, whereas mixing opposite signs gives slope zero with residual one. Preparing just the good block misses the violation completely.

## 2. How the test can fool us

* With two layers, changes $(1,0)$ and source change one, the contrasts at $b=1$ are $+1,-1$. Always picking different layers gives $-1$. Always using the same gives $+1$. Independent sampling gives the correct zero.
* For integer discrepancies, the fraction of mismatched bins under full uniform preparation is at most $W$. Worst-case coherent errors can be larger, with operator norm of the commutator at most $\sqrt{dW}$. No dimension-free guarantee follows from a small average alone.
* For two layers, absolute changes at most one and $b=1$, the product lies in $[-9,9]$. For independent identical trials with a fixed test, Hoeffding's bound for error at least $z$ in the sample mean is $2\exp(-Nz^2/162)$. A conservative 95 percent interval of half-width 0.05 takes 239,040 trials. Fitting on test data or testing many regions requires separate statistical control. Finite data cannot establish exact zero.
* Even exact zero on one tick can reflect a recurrence. For a single continuous one-parameter group, exact zero at two times of irrational ratio suffices. Products and inverses give commutation on a dense subgroup, hence by continuity at all times. This argument does not give robust inference from two noisy readings.

## 3. Does the apparatus have to forget?

Let $P,Q$ be two nonzero sharp answers, not necessarily disjoint. Start uniformly on $P$, apply the full unitary $U$ and test $Q$. In a second experiment start uniformly on $Q$, apply $U^\dagger$ and test $P$. Let $K=QUP$, $A=K^\dagger K$, $`c=\mathrm{tr}\,A>0`$. Fresh probabilities are $`x=c/\mathrm{rank}\,P`$ and $`y=c/\mathrm{rank}\,Q`$.

On a success in the first experiment, keep the projected state, without any reset inside the successful subspace. Apply the true inverse on the moving apparatus and test $P$. Repeat this design with the roles reversed in the second experiment. In both cases the conditional return probability is

```math
z=\frac{\mathrm{tr}(A^2)}c,\qquad
z-x=\frac{\|A-xP\|_{\rm HS}^2}c,\qquad
z-y=\frac{\|KK^\dagger-yQ\|_{\rm HS}^2}c .
```

Indeed the conditional state at $Q$ is $KK^\dagger/c$. The reverse hit has probability $\mathrm{tr}((KK^\dagger)^2)/c$. Cyclicity gives the shared numerator. Expanding the two squares gives the gaps. The contraction $K$ gives $z\le 1$.

Thus $z\ge\max(x,y)$. At least one fresh prediction misses by at least $|x-y|$. Both are right exactly when the crossing is a scaled isometry onto the whole other side. Each input on a given side then has the same switching probability. [Back354.law_round_trip and law_every_input](Back.lean) start with the scalar law and sharpness, unitary and hit tests. Exact physical reversal, preparation and the projection update remain experimental requirements.

For ranks 25 and 16 let a permutation exchange sixteen pairs and leave the rest fixed. Then $x=16/25$, $y=1$ and $z=1$. In the second direction returning to $Q$ after success is certain, while replacing the intermediate state by the uniform one on $P$ predicts $16/25$. Under that fixed alternative eleven independent successes have probability about 0.00738. Equal ranks alone are insufficient. Two rank-two sides exchanging just one pair give $x=y=1/2$ and $z=1$.

This distinguishes retained information from a **specified** reset. It cannot detect every microscopic reset or identify a full energy response. The [clock calculation](Direction.md) illustrates how the choice of reset and test can reverse a predicted preference.
