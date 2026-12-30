# How much initial order does a reliable test require?

**Daniel John Murray · Bounded Observer R435 · 30 December 2026 · Theorem for review**

[Guide](README.md) · [General lower bound](Sharpen.md) · [Attaining the limit](Label.md) · [One visit](Contrast.md) · [Checks](window.py) · [Output](window.txt)

Suppose a proposed physical law makes a wrong prediction. A detector has to expose it without knowing when it will be inspected. How much order has to be present **before** the detector starts?

In a finite static quantum model with the controls below, the least initial entropy deficit tends to
$$
 \boxed{\log_2(1/\alpha)\ {\rm bits}}
$$
as the permitted interval of inspection grows, where $\alpha$ is the largest permitted miss probability. Arbitrary nonuniform states and arbitrary finite auxiliary spaces cannot beat the limit. It can be approached by imposing a single condition on otherwise random local measurement labels. The hardware cost can be enormous.

## 1. What is being minimized?

Fix $0<\alpha<1$. Set the shortest allowed inspection time to 1. Give a finite apparatus an initial density $\rho$, a time-independent Hamiltonian under each hypothesis and a fixed final red effect $0\le E\le I$. There is one first inspection at a common unknown $t\in[1,L]$, independent of the private launch variables. No intervention occurs during the wait. Require these two pointwise promises.

* For an exactly matched candidate, red probability is zero.
* For every bad candidate, red probability is at least $1-\alpha$.

There must be at least one alternative in each class. The preparation and readout are common to the hypotheses. We assume a common finite space when comparing them. In the application the test acts on accessible factors and works for every finite hidden dimension, each held fixed when comparing a matched and a wrong law. Hidden factors start maximally mixed.

Measure initial order by

```math
 J=\log_2 d+\mathrm{Tr}\,\rho\log_2\rho
```

where $d$ counts the **whole initial state**, including idle memory, tested systems, hidden factors and replicas. The convention is $0\log0=0$. This is a state resource relative to complete mixing. The chosen couplings, control access, preparation work, precision, waiting time, inspection, final computer and reset are separate costs. The binary output alone does not specify $J$.

For the upper bound take the [prediction problem](Cell.md) with fixed $n$, $K$, error tolerance $0<\epsilon<2$, positive prediction horizon $T_0>0$ and a nonempty set of wrong predictions. Allow the specified additive controls, arbitrary finite numbers of separate replicas of the dynamics, idle digits and a joint final test. An apparatus may be redesigned at each $L$. Write $`J_*(L,\alpha)`$ for the infimum with these resources. The lower bound applies even to more general fixed instruments satisfying the two promises.

## 2. A bound using only forward visits

Take $L>1$. In finite dimension the matched red probability is a finite sum of exponentials. Vanishing throughout an interval forces it to vanish at launch as well. Hence $EP=0$ for the support projector $P$ of $\rho$, by positivity. For any one bad generator and its evolution $U(t)$ the return weight
$$
 s(t)=\mathrm{Tr}(P U(t)\rho U(t)^\dagger)
$$
is bounded by the miss probability, since $P\le I-E$. We only have the guarantee $s(t)\le\alpha$ at **positive** times from 1 to $L$.

The [exponential average proof](Sharpen.md) applies even when returns at negative times differ. Its key observation is that a time average $X$ with exponential density of mean $b$ satisfies $\rho=X+ib[H_{\rm bad},X]$, where $H_{\rm bad}$ is the generator of the complete apparatus on this alternative. Thus in an eigenbasis of $X$ the diagonal entries of $\rho$ are exactly the eigenvalues of $X$. This suffices to show $2^{-J}\le\mathrm{Tr}(PX)$.

Choose $b=(L-1)/\ln L$. The exponential mass outside the interval is $w_L=1-e^{-1/b}+e^{-L/b}$. Therefore

```math
 -\log_2\!\big(\alpha+(1-\alpha)w_L\big)
 \ \le\ J_*(L,\alpha)\ \le\ \log_2(1/\alpha).
```

The [single visit result](Contrast.md) gives the additional lower bound $J\ge 1-\alpha$ at every length. This can be stronger for short windows. The upper bound above follows from [the joint label](Label.md). For any finite window [Scale](Scale.md) supplies a finite set of couplings giving positive readiness. The construction takes the allowed fraction of joint states arbitrarily close to $\alpha$ from below. Since $w_L\le(\ln L)/(L-1)+1/L$, the two bounds have the same limit. The exponential density is a proof device. The experiment does not draw its inspection times from it.

## 3. A tighter finite result for uniform launches

When $\rho=P/k$ with $`k=\mathrm{Tr}\,P`$, put $M=1+\lfloor L\rfloor$. In the real Hilbert space of Hermitian operators with ordinary trace inner product let

```math
 a_i=U(i)PU(i)^\dagger/\sqrt{k}\quad(0\le i<M),\qquad u=I/\sqrt d .
```

All are unit vectors and $\langle a_i,u\rangle=\sqrt{k/d}$. For $`i<j`$ the inner product $\langle a_i,a_j\rangle=s(j-i)$ is at most $\alpha$. The squared norm of $\sum a_i$ is at least its squared projection onto $u$ and at most $M+M(M-1)\alpha$. As $k/d=2^{-J}$,
$$
 J\ge \log_2\frac{M}{1+(M-1)\alpha}.
$$
[Returns.lean](Returns.lean) checks this vector argument. It also works with $a_i=U(i)\sqrt{\rho}U(i)^\dagger$ for arbitrary $\rho$ if both time directions obey the same bound. Indeed the arithmetic–geometric mean in the eigenbasis of $\rho$ bounds the inner product by the mean of the two return weights, and $`\mathrm{Tr}\,\sqrt{\rho}/\sqrt{d}\ge2^{-J/2}`$.

It is tempting to assume the two returns are equal. Take three basis states with launch weights $0.9,0.1,0$, and let one forward step shift each state to the next cyclically. This unitary has a static Hermitian logarithm. Forward return to the two occupied states is $0.9$, reverse return is $0.1$. Reversing the generator interchanges them. The proof in Section 2 avoids assuming access to the missing direction.

## 4. Size of the remaining interval

For $L=65535$ and $\alpha=0.05$, the infimum is between **4.316880 and 4.321929 bits**. For uniform-on-support launches the lower bound improves to **4.321509 bits**. [A specific construction](Label.md) uses **4.321957 bits** and 10,570,920 genuine replicas. The upper endpoint for the infimum is obtained by a sequence of finite constructions. There is no claim of a single finite optimizer.

A fixed finite closed apparatus starting dark can return arbitrarily close to launch at late times by simultaneous phase recurrence. The theorem concerns a family of finite windows. The order bound does not buy a permanent record. Relaxing exact darkness, using external time-dependent controls, admitting a bath, requiring many independent readers or charging the final computation changes the optimization. A detector which is exactly dark throughout the matched interval is an idealization.

## 5. Why this belongs with the study of observers

The choice of a record matters twice. It determines how much the observer must prepare and which alternatives the observer can distinguish later. A decision about a proposed law can survive the loss of the whole list of local changes. This is a limited operational meaning for initial negentropy. It neither supplies an evolution law nor identifies the physical origin of that order.

For context see [Knill and Laflamme on computation with mixed states](https://arxiv.org/abs/quant-ph/9802037), [Streltsov et al. on purity as a resource](https://arxiv.org/abs/1612.07570) and [Short and Farrelly on finite-time equilibration](https://arxiv.org/abs/1110.5759). The question here is a uniform first-inspection guarantee for testing a proposed dynamics. We make no claim of literature priority.
