# When earlier agreement forces the next answer

**Daniel John Murray · The Bounded Observer · R323 · Mathematical test for review**

[Guide](README.md) · [Reconstruction](Two.md) · [Calculation](future.py) · [Results](future.txt)

A unique fit in a specified model can still give a false forecast. Here we separate a test of the fit from a theorem about how long an overlooked physical memory can postpone disagreement.

## 1. Leave a time out

Use the [two-duration equations](Two.md) to fit a coefficient vector $\hat w$. Reserve the measurements at the third tick. Before examining them, fix error allowances for the measured matrices $\hat L$ and vectors $\hat b$. Use spectral and Euclidean norm bounds $e_L,e_b$. When $s=\sigma_{\min}(\hat L)>e_L$, any true solution within the model and allowances obeys

```math
 \|w-\hat w\|\le R=
 \frac{\|\hat L\hat w-\hat b\|+e_b+e_L\|\hat w\|}{s-e_L}.
```

For the reserved rows $\hat J,\hat h$ the necessary condition is

```math
 \|\hat J\hat w-\hat h\|
 \le e_h+e_J\|\hat w\|+(\|\hat J\|+e_J)R .
```

Both follow by the triangle inequality. These tests do not need a value for the tick length. A violation challenges the proposed Hamiltonian form, the closure of the apparatus, reproducibility of preparations or the error model. A pass is necessary only. In an experiment use independently justified joint bounds and check the actual output states too.

**Deliberate failure.** The replay uses the two-state blocks $F=Z,H=1.1X-0.2Z$ and $t=1$. We prescribe all four allowances as 0.001 for this numerical test, inject no noise and compare two devices. The first is the fitted device. The second has a three-state counter. For its first two ticks, even the complete visible operations agree with the first device. On tick three it adds a switch flip. The first device gives zero residual to displayed precision. The second gives **1.538632 against an allowed 0.041468**. No observation on the first two ticks can detect this particular change. This is an adversarial synthetic control.

## 2. Exact memory cost of a delayed disagreement

Here the data assumption is stronger than in section 1. Suppose a candidate visible tick is a unitary $U$ on a space of dimension $d$. The actual evolution is a fixed unitary $W$ on the visible space and a hidden memory of dimension $D$, starting in a fixed pure state $e_0$ independent of the visible input. No external interventions are needed in the theorem. Check the entire visible channel from launch at each time.

**If the visible channel agrees with $U^j$ for every $j=1,\ldots,D$, then it agrees at every later tick.** In fact the visible operation is $U$ for arbitrary intervening visible controls, including coherent ones with other registers initialized independently of the hidden memory.

For exact agreement, for every input $x$,

$$
 W^j(x\otimes e_0)=U^j x\otimes e_j .
$$

The visible output is pure for pure input. The hidden vector is independent of $x$ by applying linearity to superpositions of basis vectors. The phase convention is included in $e_j$. It follows that $W(x\otimes e_j)=Ux\otimes e_{j+1}$ for $`0\le j<D`$ since $U^j$ is onto. Among $e_0,\ldots,e_D$ there is a first vector in the span of its predecessors. That span is invariant under the induced shift, which preserves inner products by unitarity. On the visible space tensored with this span, $W$ factors as $U$ times the shift. This proves the claim.

**Sharpness.** With $D$ counter states take $W$ to advance the counter by one cyclically, applying $U$ on the first $D-1$ transitions and $VU$ on the last, with $V$ nonscalar. This is unitary. The visible channels agree even under arbitrary interventions before the last tick. With a traceless flip $V$ the final discrepancy is perfect on a maximally entangled probe. Thus the minimum hidden dimension to first disagree at tick $D$ is exactly $D$ under these assumptions. Spectrally choosing phases in $[-\pi,\pi]$ gives a constant Hermitian generator with norm at most $\pi/T$ for any $D$ and physical tick $T>0$. That generator need not be local, weakly coupled or of the fitted two-block form.

The cost counts a pure hidden launch. For mixed hidden preparations diagonalize the state. If the visible channel is exactly unitary, every component with nonzero weight must give the same channel because every pure input has a pure visible output. The same exact bound follows component by component. Preparation correlations, restricted input access and a nonunitary target require separate analysis.

## 3. Finite precision for one further tick

Let $r_j$ be the failure probability of projecting the visible half and an idle reference back onto the predicted pure entangled state after $j$ ticks, starting from a normalized maximally entangled pair. For a known upper bound $D$ on the hidden dimension one may pad the hidden space. Then

$$
 \sqrt{r_{D+1}}\le
 \left[(D/2+2)2^D-1\right]\max_{1\le j\le D}\sqrt{r_j}.
$$

The constant can be very loose. This bound is useful only with small errors or small memories. It does not provide an infinite-horizon error guarantee.

**Proof.** Regard a map from the visible space into the joint space as a vector, with norm equal to its Hilbert–Schmidt norm divided by $\sqrt d$. Write $I_e:x\mapsto x\otimes e$. Decompose

$$
 W^j I_{e_0}=I_{e_j} U^j+R_j
$$

by orthogonal projection onto the subspace of maps $I_e U^j$. Under the maximally entangled input this is the success projection just specified, so $`\|R_j\|=\sqrt{r_j}`$. The projected vectors $e_j$ need not be normalized. Similarly write $W I_e=I_{Le}U+B e$. Both $L$ and $B$ are linear contractions by projection. Composition on the right by a unitary preserves this norm. Thus projection of the next iterate and of its remainder gives

```math
 \|e_{j+1}-L e_j\|\le\sqrt{r_j},\qquad
 \|B e_j\|\le\sqrt{r_j}+\sqrt{r_{j+1}},\qquad
 \sqrt{r_{j+1}}\le\|B e_j\|+\sqrt{r_j}.
```

Put $\epsilon=\max_{1\le j\le D}\sqrt{r_j}$. For $0\le j\le D$, $`\|e_j-L^je_0\|\le j\epsilon`$. For $`j<D`$, $`\|BL^j e_0\|\le(j+2)\epsilon`$. The coefficient of $z^j$ in the monic characteristic polynomial of $L$ has modulus at most $\binom Dj$ because every eigenvalue has modulus at most one. Cayley–Hamilton bounds $`\|BL^D e_0\|`$ by $`\epsilon\sum_{j<D}\binom Dj(j+2)`$. Adding $(D+1)\epsilon$ for the last two errors gives the displayed bound. Mixed launches follow by averaging the squared estimate with a common bound replaced, if needed, by the sum of the earlier failure probabilities instead of their maximum. The exact displayed maximum bound also follows by applying the triangle inequalities in the weighted direct sum for the components, using the same $L,B$.

The [replay](future.py) tests delayed counters of dimensions 2 through 15 and the inequality on 144 perturbed unitary examples. The proof is on paper. The extra entangled input and readout for section 3 are independent resources. Section 1's two-duration fit does not certify them or the hidden dimension.
