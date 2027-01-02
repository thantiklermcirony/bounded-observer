# Detecting silent inputs without looking inside the converter

**R579 · A test based on the totals of successive records**  
[Contact theorem](Contact.md) · [Direct joint test](Silent.md) · [Exact calculation](totals.py) · [Transcript](totals.txt)

A three-state memory can turn a stream of silent records into a stream of apparently fair signs. In the [singlet example](Contact.md) started empty, the first two signs always cancel. So do the next two. A histogram of individual readings hides this. Here is a finite test based only on **whole-run totals** when the reference cannot be measured.

## 1. An observable event

Use one normalized direction of the contact theorem after the active and silent decomposition has been established. Let the record charge be $A$ with input values $-1,0,1$ on the reachable space and output values $-1,1$ on the receiver. Write $p_0$ for the probability of the silent value. Let the hidden memory charge $D$ be fixed with a known upper bound $d$ on its dimension. Conditional on any preceding blocks the joint initial state of the new block and memory is $\rho^{\otimes N}\otimes\tau$. Each transfer is a unitary on the next record and memory commuting with $A\otimes I+I\otimes D$. Earlier outputs are left alone. Both conditions matter. Externally prepared pairs of opposite signs can cancel even with an inert memory. Independence of each record from the memory alone would miss this. No postselection, no uncounted reservoir and no intermediate replacement of the memory. Every output is in the receiving space. Measure the signed total $S$ of $N$ outputs. Individual output signs need not be independent or identically distributed.

**Example.** Suppose $d\le3$. Prespecify seven runs of 64 outputs. If every total is zero, the probability of this event under a wholly active input is at most **0.004895**, even if the active input signs are biased. Ten prespecified zero totals have probability at most **0.008573** under the larger null $p_0\le1/2$. These are separate possible designs, each subject to its own assumptions and error budget. They are predictions of a model, with no hardware data. A rejection could also reflect failure of conservation, the dimension ceiling, state preparation, support or the readout convention.

## 2. A dimension bound even without a calibrated memory scale

There is a coupling of the observed $S$ and a hypothetical sum $T$ of $N$ independent incoming charge readings such that

$$
 |S-T|\le W,\qquad W=2(d-1).
$$

If known, a smaller spectral diameter of $D$ may be substituted. The word coupling means a joint probability law with the two prescribed marginal distributions. We do not measure each input before the experiment.

Join two different memory eigenvalues in a graph when they differ by one or two. Every connected component has diameter at most $2(d-1)$ by a simple path. In one transfer between the incoming and receiving subspaces, conservation implies that a nonzero transition amplitude connects memory levels in the **same** component. The reason is that the difference of the two record eigenvalues is an integer of magnitude at most two. Off-diagonal quantum coherences require some care when extending this observation to the whole run.

Let $P_C$ project onto the reachable space of the sender and $P_Q$ onto the receiver. Both commute with $A$. Compress the global run unitary between the products of these input and output projectors, obtaining a contraction $V$. Because each record interacts only once, its own input projector may be placed immediately before its gate and the output projector immediately after. Thus $V$ preserves the memory components and commutes with the total charge. It also commutes with the total charge after subtracting the lowest memory level in each component from the memory operator. Call this revised memory charge $D'$. It lies between 0 and $W$.

The incoming joint state $\omega$ is supported on the specified inputs, and successful output support has probability one. Hence $V\omega V^\dagger$ is the true final state, and $I-V^\dagger V\ge0$ has zero expectation in $\omega$. It annihilates its support. Therefore for every spectral projector $E$ of the revised total charge,

$$
 \mathrm{tr}(E V\omega V^\dagger)=\mathrm{tr}(E V^\dagger V\omega)=\mathrm{tr}(E\omega).
$$

Sample that common total and couple the decompositions of input and output given the total. Each record sum differs from it by a number in $[0,W]$. This proves the claim, without a classical hidden path or a reset at any step. Coherent interference between paths cannot enlarge the bound.

## 3. A finite probability bound

A zero total requires $|T|\le W$ in the coupling. Conditional on $m$ active inputs, their positive count has a binomial distribution with some parameter $p$. The probability of the symmetric window $|2j-m|\le W$ is maximized at $p=1/2$. To see this, write the acceptable interval as $l\le j\le m-l$. If empty or full the result is immediate. Otherwise differentiating its probability gives $m$ times the difference of the binomial masses for $m-1$ trials at $l-1$ and $m-l$. These are reflected indices. The difference is nonnegative up to one half and nonpositive thereafter.

Set

$$
 a_m=2^{-m}\sum_{|2j-m|\le W}\binom mj,\qquad
 A_m=\max_{m\le r\le N} a_r.
$$

The upper envelope handles parity. Under $p_0\le\theta$, the number of active inputs stochastically dominates a binomial count of size $N$ with probability $1-\theta$. Since $A_m$ is nonincreasing,

$$
 \Pr(S=0)\le B=\sum_{m=0}^N\binom Nm (1-\theta)^m\theta^{N-m} A_m .
$$

With $N=64,W=4$ the bounds for $\theta=0$ and $1/2$ are 0.467691224 and 0.621312337. If each new block again has the stated fresh input and conservation properties conditional on the past, multiply these bounds across blocks. No independence of block outputs is needed. Previous outputs may be read at the end of each block. Selecting only blocks with a convenient total or searching for a streak invalidates the calculation.

[The script](totals.py) uses rational arithmetic for the probability bounds and explicitly propagates the quantum instrument of the silent example through 64 signs. With a known memory diameter 2, four prespecified zero totals suffice at 1% against the active-only case. This special signature is useful for distinguishing specified alternatives. Absence of cancellation cannot prove there is no silent input.

## 4. A population estimate when cancellation is incomplete

Write $\mu$ for the incoming mean and $r=\mathbb E S/N$. The coupling gives $|\mu-r|\le W/N$. The reverse triangle inequality for centred random variables gives

$$
 \left|\sqrt{\mathrm{Var}(S)/N}-\sqrt{1-p_0-\mu^2}\right|\le W/\sqrt N.
$$

Consequently

$$
 \left|1-r^2-\mathrm{Var}(S)/N-p_0\right|
 \le 2W/N+2W/\sqrt N+W^2/N.
$$

This identifies the silent mass from the limiting spread of whole-run totals under the model. The bound concerns population moments. A finite set of recorded blocks also carries estimation error. The event test above avoids replacing those moments with noisy estimates. This extends the [earlier covariance argument](../R578-Exchange/Exchange.md) by allowing a changing memory state, arbitrary receiving marginals and a dimension-only bound on the hidden charge excursion.
