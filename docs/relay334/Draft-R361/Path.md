[R361 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R361/Path.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Could their shared past have supplied the answers?

**R361 · Exact threshold from internal path readings · Review draft**

[Original two-step experiment](../../../papers/relay-2026-12-29/Inside-R353/Inside.md) · [Lean proof](../../../papers/relay-2026-12-29/Draft-R361/Path.lean) · [Log](../../../papers/relay-2026-12-29/Draft-R361/Path-log.txt) · [Calculation](../../../papers/relay-2026-12-29/Draft-R361/path_check.py) · [Output](../../../papers/relay-2026-12-29/Draft-R361/path_check.txt) · [Finite test](Trial.md)

Two readers meet and separate. Each uses a physical system to choose one of two questions. They want to know whether their answers require anything beyond ordinary information shared in advance. Seeing each question asked half the time tells them very little. Can they use a local intervention on the choice mechanism to say more?

**Yes under explicit measurement assumptions.** In this model a combined error below **0.0279160058 to rounding** excludes a purely shared-classical explanation of the ideal quantum CHSH score. There is an exact shared-classical construction at the threshold that reproduces the question frequencies, every conditional answer probability and both local error rates. The threshold concerns a particular sum of two measurable defects. It is not a percentage of the questions that were known in advance.

## 1. The records and the alternative runs

Use a fixed split into two laboratories. No message, interaction or jointly accessible system can connect the laboratories from commitment until both answers are fixed. Under the null, the state at commitment is a mixture of products across this split. The mixture label may be known to both sides and can specify their hardware. Within each lab allow quantum memory and arbitrary correlations with the question generator. The null includes any separable finite state. Previous interaction is unrestricted if it has left only a separable state.

At each lab read an initial side $i$ of a sharp partition, evolve, and read the final side $j$ after a second step. The middle side, when recorded, is the local question bit. Use the same evolution on the different modes. The two steps may differ. No extra control may use the middle record until the path experiment ends. The three possible modes are

* **Play.** Record the middle side with the projection instrument. Use this bit as the question. Answer locally after the final side has been read.
* **Unread.** Leave the middle alone. Record an error if the final side differs from the initial side. Write $u$ for the probability.
* **Signed.** Apply the relative sign of the two sides in the middle. Record an error if the final side equals the initial side. Write $v$ for the probability.

The mode may only choose the indicated operation. The initial state and the rest of the path instrument must agree across the alternatives. A preknown mode that selects a different preparation breaks the comparison. A mode-dependent change in the response after recording is harmless if it is local and only play answers are used.

Let $\delta=(u+v)/2$ at a lab, and $D=\delta_L+\delta_R$. From [R353](../../../papers/relay-2026-12-29/Inside-R353/Stability.md), $\delta=1/2-\Delta$, where $\Delta$ is the change in the probability of switching sides when the middle is recorded instead of left unread. We do not require full-rank calibration. The comparisons use the **same input ensemble as play**.

Let $x,y$ be the two question bits and $a,b$ the answer bits. Win if $a\oplus b=xy$. Write $L$ for the probability of a loss on play and $q=1-2L$ for the average signed product. This raw score does not divide by question frequencies. It coincides with the visibility of the uniform unbiased family in [R360](../../../papers/relay-2026-12-29/Inside-R360/Seed.md).

## 2. Turning the intervention into a bias bound

Condition on a product component. Locally purify everything. Denote the two middle amplitudes for each pair of endpoints by $K_0,K_1$, with the initial state included. For instance $K_b=P_j U_2 P_b U_1 P_i|\psi\rangle$. Stack the endpoint pairs in orthogonal registers. Form $z_0$ from $K_0$ and $z_1$ from $K_1$ with its sign reversed at a change of side. This last sign is an algebraic convention that leaves the probability of any recorded path unchanged.

Then $`\|z_0\|^2+\|z_1\|^2=1`$. At a change of side the difference $z_0-z_1$ gives the unread amplitude. At a return it gives the signed amplitude. Therefore

```math
2\delta=\|z_0-z_1\|^2,\qquad
b_*^2+(1-2\delta)^2\le1,\qquad
b_*=\left|\|z_0\|^2-\|z_1\|^2\right|.
```

The inequality is Cauchy–Schwarz on the real parts of the inner products. In particular a hidden bias requires a measurable defect in at least one alternative path. This conclusion applies within each product component, even when the different components give completely balanced pooled counts.

For local biases $`a_*,b_*`$, the four probabilities of question pairs factor within a component. Each pair occurs with probability at least $`(1-a_*)(1-b_*)/4`$. A deterministic pair of local answer tables loses on at least one pair, since multiplying the four required signs gives minus one and multiplying the four actual signs gives plus one. Local stochastic responses are mixtures of such tables using private coins independent of the questions to sample the conditional distributions. This remains true with local memory, since all within-lab information beyond the question has been averaged into the local response probabilities. Thus

```math
L\ge(1-a_*)(1-b_*)/4
```

within a component. The biases here are magnitudes. The answer bits themselves need not be balanced.

## 3. A sharp inequality usable without seeing the components

Choose $`0<m\le1/2`$, $r=\sqrt{1-m^2}$ and $\lambda=r(1-m)/m$. Then

$$
\boxed{L+\frac{\lambda}{2}D\ \ge\
\frac{(1-m)^2}{4}+\frac{\lambda}{2}(1-r)}.
$$

To prove it, subtract the disk inequalities from $m^2+r^2=1$ and expand the squared distances to $(m,r)$. With $`s=a_*-m`$ and $`t=b_*-m`$ this gives $2r(D-1+r)\ge m(s+t)+(s^2+t^2)/2$. Substitute into the boxed inequality and multiply the difference by $4m$. The remaining lower bound is $[(1-2m)(s^2+t^2)+m(s+t)^2]/2\ge0$. Average over the hidden components. The [Lean proof](../../../papers/relay-2026-12-29/Draft-R361/Path.lean) goes from the two stacked vectors per side and arbitrary Boolean local tables to this mixed bound. The interpretation of the vectors as the three physical instruments is a written assumption and calculation.

At a specified target $q\in(1/2,7/8]$, choose

$$
m=1-\sqrt{2(1-q)},\qquad D_{\min}=1-\sqrt{1-m^2}.
$$

Substitution proves that matching or exceeding that score requires $D\ge D_{\min}$. At $q=1/\sqrt2$ the bias $m$ is about 0.234633 and $D_{\min}$ is about 0.027916. Equality is possible.

## 4. A mechanism that attains the boundary

In each lab start a two-state side in zero. Prepare amplitudes $(\cos(\pi/4-\xi),\sin(\pi/4-\xi))$ in the first step. Apply a Hadamard as the second step. The middle bias is $\sin(2\xi)$ and both $u$ and $v$ are $\sin^2\xi$. Thus the disk bound is exact. A single repeated unitary can implement both steps. Use an extra local stage bit initially zero, flip it each step and use the incoming stage to select the rotation or the Hadamard. The side projectors ignore that bit.

Use bias $m$ on both sides and constant zero answers. Only the rare pair $11$ loses. To make the **observed** questions uniform, pre-share uniform independent label bits $i,j$ and locally exchange the side labels by $i$ and $j$ respectively, including the endpoint labels. This leaves unread and signed error rates unchanged. In terms of the observed questions use answer bits $jx\oplus ij$ and $iy$, with one further shared fair flip of both answers. Now $a\oplus b\oplus xy=(x\oplus i)(y\oplus j)$. Given any observed pair, the two unshifted bits have the original biased product distribution. The loss probability is exactly $(1-m)^2/4$ in every cell and both conditional answer means vanish. Equivalently conjugate the local steps and starting side by the label flip while keeping the reading fixed. The label changes the preparation and the program together, independently of which mode will be used.

No initial entanglement across the labs and no subsequent contact are needed for this construction. By contrast, with an entangled pair independent of the two systems choosing the questions one can use the unbiased path mechanisms and the ordinary maximizing measurements, attaining the same play table with $D=0$.

## 5. Where the inference stops

A violation excludes a separable commitment with the stipulated instruments and isolation. A mode label arriving early, later communication or an extra copying operation outside the instrument can also explain a violation. The result does not establish the existence of a metaphysically free choice or diagnose which physical assumption failed. The [trial design](Trial.md) makes the remaining dependence on trusted interventions explicit.

[Hall and Branciard](https://arxiv.org/abs/2007.11903) analyze the cost of measurement dependence in CHSH simulations, including causal models. [Pütz and colleagues](https://arxiv.org/abs/1407.5634) study nonlocality under limited independence. [Lawson, Linden and Popescu](https://arxiv.org/abs/1011.6245) analyze biased quantum games. Here the restriction comes from the two alternative path probabilities of specified instruments. No priority claim is made.
