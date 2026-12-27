[Reading edition](../README.md) · [R300 overview](../R300.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R300/Aim.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html)

# What geometry is forced by a record you can still use?

Daniel John Murray · Bounded Observer · R300 · 27 December 2026 UTC

[Guide](README.md) · [Fixed device](Fixed.md) · [Motion](Motion.md) · [Lean](../../../papers/relay-2026-12-28/Inside-R300/Record.lean) · [Checks](Checks.md)

A sealed, finite apparatus can remove interference perfectly and have no readable copy of the past. Change the demand. A question will arrive after the apparatus has finished. How well could it answer any one question about what passed through it?

## 1. Same apparatus, two tests

Use an odd number $n=2k-1$ of binary calls, $D=2^k$ active memory dimensions and $K=2^n=D^2/2$ possible words. The device starts in a fixed state $\rho$, independent of the inputs. The same reversible quantum gate acts on the active memory and one incoming signal, returning that signal before the next call. No fresh private memory, flag, purification or discarded private environment may enter. The upper bound also permits gates that change with the call.

* The outside experiment must see independent complete dephasing in the given basis on every call, including with entangled inputs, retained outputs and adaptive interventions. Dephasing preserves basis letters and removes coherence between them.
* In a separate run, independent uniform signs $`x_i\in\{-1,1\}`$ are sent as basis letters. Only after the last call is the question $i$ revealed. The reader uses just the final private memory. The answer can control an action, with success defined as choosing the matching sign. There is one question per run. A binary measurement is represented by a Hermitian contraction $A_i$, the positive effect minus the negative one.

The tests share the same preparation and operation. A new run needs a new preparation. We take the quantum state and effect calculus, the split into systems, the order of calls and the source of the questions as inputs. No coordinate system for motion is used here.

Let $b_i$ be twice the probability of answering question $i$ correctly minus one, averaged uniformly over words. Then

$$
 \boxed{\ \sum_i b_i^2\le1\ } .
$$

Every point is possible. The [fixed device](Fixed.md) achieves the nonnegative part and a reader can reverse any answer sign. Its success holds for each word. The single gate is independent of the chosen allocation. For question probabilities $q_i$ the optimum is

```math
 P_*(q)=\tfrac12\left(1+\sqrt{\sum_i q_i^2}\right).
```

Take $`b=q/\|q\|_2`$. With uniform questions the optimum is $(1+1/\sqrt n)/2$. For three calls it is **78.8675%**. A list containing all three answers before the question is chosen cannot do as well.

## 2. Why there is a ball

Prepare every input in the equal superposition and inspect all outputs together. They must have state $I/K$. Choose a largest eigenvalue $p$ of the initial memory. The corresponding pure component contributes a positive signal matrix of trace $p$ with rank at most $D$ because the joint evolution on this component is pure. The support of that matrix has weight at most $D/K$ in the total signal state. Thus $p\le D/K=2/D$. This is the exact probe argument of R299.

A basis word is returned with certainty. On the input support its private update is an isometry, which extends to a unitary on memory. Thus the conditional state $\rho_x$ has eigenvalues at most $2/D$. Put

$$
 Y_x=D\rho_x-I,\quad -I\preceq Y_x\preceq I,\qquad
 \tau(M)=\mathrm{Tr}(M)/D .
$$

On Hermitian matrices use the real inner product $\tau(MN)$ and write $`\|M\|_2^2=\tau(M^2)`$. This normalization comes from the finite trace. It does not measure a spatial distance. The signs have zero mean and are orthogonal in the uniform average, so $`b_i=\mathbb E_x\,x_i\tau(Y_x A_i)`$.

For any real unit vector $v$ let $X_x=\sum_i x_i v_i A_i$. Expand a square and average. The cross terms between different questions vanish.

```math
 \begin{aligned}
  2(1-v\cdot b)={}&\mathbb E_x\tau(I-Y_x^2)
       +\sum_i v_i^2\tau(I-A_i^2)\\
      &+\mathbb E_x\|Y_x-X_x\|_2^2 .
 \end{aligned}
```

Every term is nonnegative. Taking $v$ parallel to any nonzero $b$ proves the bound. A deficit $\delta=1-v\cdot b$ bounds the mean square deviation from the linear encoding by $2\delta$. It does not give a dimension-free operator norm estimate. The [Lean file](../../../papers/relay-2026-12-28/Inside-R300/Record.lean) proves the inner product calculation for arbitrary finite orthogonal question columns given the norm bounds.

## 3. Equality forces the matrices

Suppose $b=v$ with every component nonzero. Positivity and the faithful trace force $A_i^2=I$, $Y_x^2=I$ and $Y_x=\sum_i x_i v_i A_i$ for every word. Squaring this last expression at the four possible signs of $i,j$ with all other signs fixed and taking the alternating difference gives

$$
 4v_i v_j(A_i A_j+A_j A_i)=0 \qquad(i\ne j).
$$

Thus the optimal readers have to anticommute. We imposed no restriction on which higher order features the memory could store. The equality case itself deletes them from $\rho_x$. Even learning the product of any two or more signs from that register has zero advantage. The state is uniform on exactly $D/2$ dimensions for every word. The whole-word guessing probability is exactly $2/K$ since the effects $D\rho_x/K$ sum to identity and achieve the R299 cap.

The binary observables give a second ball. Put $A(u)=\sum_i u_i A_i$. Then $A(u)^2=(\sum_i u_i^2)I$. Also $\tau(A_i)=0$ by the encoding and zero trace of $Y_x$. For $u\ne0$ both eigenvalues $`\pm\|u\|_2`$ occur. Therefore

$$
 tI+A(u)\succeq0 \quad\Longleftrightarrow\quad t\ge \sqrt{\sum_i u_i^2}.
$$

This is a Lorentz cone in the linear space of these operators. States $(I+A(u))/D$ for $`\|u\|_2\le1`$ realize every expectation vector $u$. The scalar $t$ is a coefficient of the identity. No elapsed time or causal propagation has been established by that calculation.

## 4. The last letter forces an extra direction

Take $n\ge3$. On the span of all reachable prefix supports, each final letter acts by an isometry. This follows from perfect return of the last letter on each support and linearity. Extend those isometries to unitaries $V_+$ and $V_-$ on the register. In fact the average final state for either fixed last sign is $(I\pm v_n A_n)/D$, which has full rank because $|v_n|<1$. Thus the prefix span already fills the memory.

Let $J=V_- V_+^\dagger$. Conjugation by $J$ takes the output for each prefix ending in $+$ to that for the same prefix ending in $-$. Taking the constant and first sign coefficients over the prefixes gives

```math
 J A_n J^\dagger=-A_n,\qquad J A_i J^\dagger=A_i\quad(i<n).
```

Define $\Omega=i^{k-1} A_1\cdots A_n$. This is a Hermitian involution commuting with every $A_i$. Conjugation by $J$ exchanges its two sectors. They must have the same dimension. An abstract code using two identical copies of one sector would miss this physical requirement of the last update.

We can also recover a Hermitian involution $G$ anticommuting with **all** the readers. The unitary $U=J A_n$ anticommutes with each. Its square commutes with them. Choose a unitary inverse square root of $U^2$ on its finite spectrum. Multiplying $U$ by this function of $U^2$ produces $G$, whose square is identity. This proves existence without choosing a phase for $J$.

There are $n+1=2k$ mutually anticommuting generators including $G$. Their $2^{2k}=D^2$ ordered subset products form an orthogonal basis of all complex matrices. Indeed, conjugation by a present generator negates a nonempty even product and conjugation by an absent generator negates an odd product. Each then has trace zero. Comparing two products reduces to their symmetric difference up to sign.

In this basis, the only products commuting with all $A_i$ are identity and the product of all $n$ readers. To see this, commuting with any included reader requires odd length and with any omitted reader requires even length. Thus any Hermitian $B$ anticommuting with every reader has the form

```math
 B=aG+b\,i\Omega G,\qquad a,b\in\mathbb R,\qquad B^2=(a^2+b^2)I.
```

Indeed $BG$ commutes with the readers, and $\Omega$ anticommutes with $G$. In particular $J^2$ commutes with the readers and also with $J$, so it is scalar. The inverse square root in this construction can be a single phase. In the [explicit implementation](Fixed.md), one can take $G=G_0$.

## 5. What this buys us

The [motion experiment](Motion.md) uses a direction of travel as the answer itself. A separate [test with finite counts](Trial.md) can reject the hypothesis that one stored list could have supplied all the answers. A stronger [commuting record theorem](Classical.md) uses the actual order of arrival.

The optimal bias and the algebra of familiar quantum random access codes have precedents. See [Chailloux, Kerenidis, Kundu and Sikora](https://arxiv.org/abs/1404.5153) and [Singh and colleagues](https://arxiv.org/abs/2505.19581). Those works study restrictions on parity information. Here we start from the external channel, the dimension and the timing of the calls. The spectral cap precedes the optimization. The loss of higher order information and the need to exchange the two sectors follow at equality. No claim of priority is made.

The result is about optimal performance under a specified task. A bounded system can choose a different tradeoff, preserve one detail perfectly, or keep no usable record. An organism would also need an independent reason why the correct answer improves its survival. These calculations establish neither a biological imperative nor a subjective experience.
