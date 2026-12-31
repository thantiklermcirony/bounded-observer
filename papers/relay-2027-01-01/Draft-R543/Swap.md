# Testing whether readers evolve independently

**Daniel John Murray · Bounded Observer R543 · Repeatable preparations**

[Rearrangement test](Cross.md) · [Independent matrix calculations](swap.py) · [Transcript](swap.txt)

The [seven-cell test](Cross.md) can be fooled by a coupling spanning cells. Here is a different route if a source can repeat *other* preparations. It works for arbitrary interaction order and any number of finite registers. It can test independence even when the internal hardware has no known division into isolated cells. A division into the **registers to be tested** is still required.

## 1. What changes

Prepare the same pure product twice, with each register's input chosen independently from a specified distribution. Evolve the two copies independently with the same unknown, time-independent Hamiltonian $H$ on the full device. At the end measure the swap of each corresponding register pair. Fail if any swap is antisymmetric. This uses the product test of [Harrow and Montanaro](https://arxiv.org/abs/1001.0017). Averaging entanglement generation over product inputs also has a substantial history, including [Zanardi, Zalka and Faoro](https://arxiv.org/abs/quant-ph/0005031).

We derive the precise generator weights for this test, use them to constrain every interaction from the rate of failures at unknown times, and show how the inference changes for mismatched waits. The test requires access to two outputs together. It can use a stored copy if storage preserves the required state. It cannot diagnose arbitrary couplings between the two repetitions themselves.

Let $P_j=(I+S_j)/2$ with $S_j$ the swap at register $j$. Write $P=\prod_jP_j$ and $`D=\mathrm{tr}\,P`$. The two-copy preparation average must be $P/D$. This holds for independent uniform pure inputs on the local spheres, repeated identically. For dimension three the following finite choice suffices. Choose uniformly from the three standard vectors and the nine vectors with entries $\omega^{ax^2+bx}/\sqrt3$, $`a,b,x\in\{0,1,2\}`$, $\omega=e^{2\pi i/3}$. Averaging over $a,b$ requires equal sums and equal sums of squares of two indices modulo three, hence the same unordered pair. Adding the standard vectors gives $P_j/6$. The [script](swap.py) also verifies the identity.

## 2. No cancellation across interaction orders

Expand $H=\sum_S H_S$ in identity and traceless local operators, with $S$ the exact support. Use the squared normalized matrix norm $w_S=\mathrm{tr}(H_S^\dagger H_S)/\dim\mathcal H$ with identities included. Set $q_j=1/(d_j+1)$ for register dimension $d_j\ge2$, and take $\hbar=1$. The common evolution generator is $G=H\otimes I+I\otimes H$. Write $F(t)$ for the failure probability averaged over the preparations at common time $t$. Then

```math
 \begin{aligned}
 F(t)&=D^{-1}\|(I-P)e^{-itG}P\|_{\rm HS}^2,\\
 C&=\lim_{t\to0} F(t)/t^2=D^{-1}\|(I-P)GP\|_{\rm HS}^2\\
 &=\sum_S 2\left[1+\prod_{j\in S}q_j
             -2\prod_{j\in S}\frac{1+q_j}{2}\right]w_S .
 \end{aligned}
```

The coefficients for zero or one register vanish. For a pair the coefficient is $(1-q_i)(1-q_j)$. Appending a factor with parameter $q$ increases the coefficient by $2(1-q)(\prod(1+q_j)/2-\prod q_j)$ where the first product means $\prod_j((1+q_j)/2)$. Thus every interaction has weight at least $4/9$, or $9/16$ for three-level registers.

**Trace proof.** At one register use a Hermitian basis containing the identity, orthonormal under normalized trace. For traceless basis elements $X,Y$ the normalized trace in the symmetric state $`P_j/\mathrm{tr}\,P_j`$ is $\delta_{XY}$ for $(XY)\otimes I$ and $q_j\delta_{XY}$ for $X\otimes Y$. These follow from $\mathrm{tr}(S(A\otimes B))=\mathrm{tr}(AB)$. A single traceless element paired with identity gives zero. Inserting the symmetric projector between $X$ on the first copy and $Y$ on either copy gives $(1+q_j)\delta_{XY}/2$, since compression identifies the two copy positions. Multiply these identities over registers. Different operator strings give zero cross terms. The two same-copy and two opposite-copy terms in $D^{-1}\mathrm{tr}(PG^2)$ give $2+2\prod q_j$ per squared coefficient. The four terms of $D^{-1}\mathrm{tr}(PGPG)$ give $4\prod_j((1+q_j)/2)$. Their difference proves the formula.

## 3. Unknown waiting times

Let the wait distribution be independent of the preparation. If it has interval support and the average failure is zero, continuity and analyticity force $(I-P)e^{-itG}P=0$ for all $t$. Hence $C=0$. All interactions vanish. Conversely a sum of local fields evolves products to products and passes at every common time.

For a quantitative test diagonalize $G$ with eigenvalues $E_a$. In that basis,

$$
 F(t)=D^{-1}\sum_{a,b}|P_{ab}|^2(1-\cos((E_a-E_b)t)),\qquad
 C=(2D)^{-1}\sum_{a,b}|P_{ab}|^2(E_a-E_b)^2 .
$$

For continuous long-time averaging, each nonzero gap gives mean cosine zero. If $W$ bounds the spectral width of $H$, then the width of $G$ is at most $2W$. Thus

$$
 \boxed{\sum_{|S|\ge2} w_S\le\frac94 C
 \le\frac92 W^2\overline F.}
$$

For all three-level registers replace $9/2$ by $32/9$. For a finite waiting distribution replace $\overline F$ on the right by the measured mean divided by a known lower bound on $1-\mathbb E\cos(\Delta t)$ over occupied nonzero gaps of **the doubled generator**. If the bound is zero this version gives no estimate. For a known short delay $0<2W|t|\le\pi$ the direct inequality $4Ct^2/\pi^2\le F(t)\le Ct^2$ avoids the minimum-gap assumption.

**Two unequal waits.** For two states $\rho,\sigma$ the all-symmetric probability is $2^{-L}\sum_T\mathrm{tr}(\rho_T\sigma_T)$ on $L$ registers, summing all subsets. Expanding the local swap product proves this formula. It is at most the average of the probabilities for $\rho,\rho$ and $\sigma,\sigma$ by nonnegativity of $`\|\rho_T-\sigma_T\|_{\rm HS}^2`$. Therefore even an arbitrary mismatch of waits can only increase the mean failure relative to the matched test using the pooled marginal wait distribution, when both copies have the specified common input. The preceding **upper bounds on interaction strength** remain valid with the mismatched failure rate if the marginal waits satisfy their conditions. A rejection alone cannot establish coupling. A different local rotation on one copy can also cause a failure.

## 4. Discriminating predictions and limits

Take $Z=\mathrm{diag}(-3,1,2)$ on each of three registers and $H=(Z_1+Z_2+Z_3)^2$. Every permutation record of the balanced alphabet is stationary at zero energy, just as for $H=0$. The product probe predicts $C=147$ in the chosen units and common continuous long-time failure $17/64$ for this interaction. For zero generator both are zero. The [direct calculation](swap.txt) uses the full doubled generator, checks the support formula on ten more devices and exhibits a coupled evolution that passes at every scheduled revival.

This addresses a physical ambiguity **within the chosen system**. The stronger experiment requires new preparations, trusted pairwise swap measurements and isolation between repetitions. Returning only the balanced records never supplied those resources. The result is a mathematical consequence of the finite quantum measurement assumptions. No laboratory implementation has yet been checked.

## 5. A fixed comparison for two explicit models

This is a prospective decision rule. No trial data have been seen. Use three three-level registers per preparation, with the 12 local states chosen independently and repeated, so six physical registers participate in each trial. Use matched delays $t=2\pi j/163$ in the proposed interaction units, with $j$ uniform from 0 to 162 and independent of the preparations. Record any antisymmetric swap as a failure. Fix treatment of all scheduled trials before collection, for example counting missing reads as failures and including them in calibration.

* Under any additive generator, ideal matched failure is zero.
* Under the specified collective square, all doubled energy differences are integers of magnitude at most 162. The delay grid therefore gives the continuous long-time average exactly. In the product basis each $P$ entry is its number of local swap routings divided by eight. The [integer calculation](swap.py) sums their squared numerators across unequal-energy entries and divides by $64\cdot6^3$, giving exactly $17/64$.

For a concrete design suppose an independent calibration justifies an absolute failure-probability error at most 0.02 on each trial conditional on prior data, including residual synchronization error. This allowance is hypothetical. Set a fixed 60 trials. If at least six fail, reject the additive model in this two-model comparison. At the worst additive rate $1/50$ the binomial upper tail is 0.001271606 rounded. At the lowest alternative rate $17/64-1/50$ the probability of fewer than six failures is 0.001214201 rounded. Conditional bounds suffice by coupling the indicators to fresh uniform variables. No optional stopping is included. Without the calibration promise those error guarantees do not apply. Beyond these two specified models, other interactions or apparatus faults can also produce failures.

The time grid assumes the proposed physical scale. It does not convert a null result into proof that arbitrary high-frequency interactions are absent. This design distinguishes selected implementations within ordinary quantum theory. It does not distinguish the whole programme from quantum theory.
