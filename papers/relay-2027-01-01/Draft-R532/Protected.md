# Can the observer check the question source?

**Bounded Observer R532 · A conditional answer with a cost**   
[Four-site derivation](Trial.md) · [Controls](protect.py) · [Scalar checks](Timing.lean)

In the parity experiment of Trial, even the choice of which question to ask is made by physical equipment. It can share a cause with the device being checked. In [Late, §5](Late.md) such a cause defeats every test of the ordinary answer frequencies in the absence of a trusted reference. Here we let the **entire question** be correlated with the joint state and replace that independence assumption by a physical comparison with two inputs.

## 1. Claim

Fix a true source word $u$ and let $k=(s,t,j)$ be the entire question seed with the advertised conditional law $\pi$ of Trial. Permit *any* dependence between $k$ and the apparatus state $\rho_{uk}$ before the questions are delivered. Include every memory and control affecting answers in this state. The stipulated local response maps are fixed. The reference computes the correct parity for the actual input, and the setting is routed as specified. Define

```math
\bar\rho_u=\sum_k\pi_k\rho_{uk},\quad
p=\mathbb E_{u,k}\mathrm{Tr}\, M_{uk}\rho_{uk},\quad
p_*=\mathbb E_{u,k}\mathrm{Tr}\, M_{uk}\bar\rho_u,
```

where $0\le M_{uk}\le1$ is the effect of a joint failure. The first loss uses the actual correlated setting. The second is what the same response maps would lose under a fresh independent setting drawn at the same input.

On a separate branch compare two **independent preparations of the entire apparatus** at the same $u$ with independent internal seeds, before delivering questions. The swap is on the four devices together, excluding the external reference and setting tickets. Equivalently swap each pair of homologous sites and multiply the resulting four signs. Let $a$ be the probability of a minus sign for the product. Then

```math
I=2a=\mathbb E_u(1-\mathrm{Tr}\,\bar\rho_u^2),\qquad
\boxed{\sqrt{p_*}\le\sqrt p+\sqrt{2a}.}
```

Thus the probability $G_U$ of successful local recovery of the actual word at all sites before delivery satisfies

```math
\boxed{\delta(1-G_U)\le2p_*\le2(\sqrt p+\sqrt{2a})^2\le4p+8a.}
```

The equality of the two pre-question recovery statistics uses only linearity. The decoders for the independent experiment act on the very same average state at each $u$. They never receive $k$ or $u$. Losses bound the existence of these readouts, without giving ordinary black-box access to them.

## 2. Why this works

Choose any pure decompositions of the conditional states. Conditional on $u$, sample $k$ and a unit vector $x$ from its decomposition, and independently a unit vector $y$ from the mixture with the setting forgotten. Write $M=M_{uk}$. Decompose $y=\langle x,y\rangle x+z$ with $z$ orthogonal to $x$. Since $\sqrt M$ is a contraction,

```math
\|\sqrt M\,y\|
\le|\langle x,y\rangle|\,\|\sqrt M\,x\|+\|\sqrt M\,z\|
\le\|\sqrt M\,x\|+\sqrt{1-|\langle x,y\rangle|^2}.
```

Take the norm of these nonnegative random variables in mean square. The first squared expectation on the right is $p$. The second is $I$ by the independent draws and the identity $`\mathrm{Tr}(|x\rangle\langle x|\,|y\rangle\langle y|)=|\langle x,y\rangle|^2`$. The left squared expectation is $`p_*`$. This proves the claim by the norm triangle inequality, followed by Trial. The first inequality does not need any particular number of sites, dimensions or form of the failure effect.

If the actual conditional setting law differs from its advertised law by mean total variation at most $\eta$, first apply this argument using the actual law. Redrawing from the advertised law against the same $\bar\rho_u$ raises loss by at most $\eta$ because the loss lies in $[0,1]$. Add $2\eta$ to the final bound on $\delta(1-G_U)$. Estimating that deviation for a large seed alphabet is a separate cost.

## 3. One protected branch instead of a protected question sequence

Prepare the pair for every round. Hide an **independent binary decision** until the two preparations are fixed. With probability one third, run the ordinary source-referenced trial on the first device set. Otherwise perform the full swap comparison. Define a failure as the ordinary joint failure or the swap minus on its respective branch. Its mean is $L=(p+2a)/3$, so

$$
\delta(1-G_U)\le12L.
$$

The advertised setting law, trusted source and isolated interfaces remain premises. Only the large seed's independence from the devices has been replaced. Plainly this can be a bad trade in a laboratory. It requires two independent implementations and a known comparison on their complete states. Tracing out a hidden common controller can invalidate the interpretation. A device can also pass the original test honestly while carrying unused mixed memory, giving a large minus rate and hence an inconclusive certificate.

At $\delta=11/32$, a mean conditional recovery failure of at least 5% requires mean loss at least $11/7680$. Prespecifying 3,213 rounds with no losses allowed bounds the probability of meeting that threshold while recovery is this poor by 1%, using the conditional product argument of Trial. This is a different design from the 534-round test under full question independence. No trial has been run.

## 4. What can still fool the observer?

Consider a classical register storing a fair preselected challenge bit. It always answers that bit correctly, yet under an independent challenge it errs half the time. Two independent samples of this register give a swap minus rate of one quarter. Preparing the two copies with a **shared** hidden bit instead gives zero minus, while preserving both single-copy marginals. This saturates the first inequality at $p=0$ in the independent case and demonstrates why the pair assumption cannot be removed by simply reusing a preparation. It illustrates the general loss-transfer step only.

There is also a direct failure of the four-device conclusion without the independent-pair premise. Take all $2^n$ masks with equal probability, a uniform input and the correct setting law. For each setting give the first reader and verifier only the true parity sign for that question, stored classically. Give the other two readers constant plus signs. Ignore the incoming questions. This has zero joint loss and the latter two cannot guess better than $2^{-n}$. Duplicate the whole preparation including the hidden setting and parity sign. Each paired memory is now identical and pure on each branch, so all swaps pass. The protected branch coin alone is insufficient.

That is the remaining physical problem in concrete form. Which two procedures can be justified as independent by their preparation histories, and at what cost? This calculation reduces a particular assumption. It cannot supply a completely independent tester from observations of a single transcript.
