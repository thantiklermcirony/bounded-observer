# What pays for a common orientation?

**Daniel John Murray · Bounded Observer R415 · 30 December 2026 · Written argument for review**

[Guide](README.md) · [R414 detector](../Draft-R414/Direction.md) · [Autonomous implementation](Apparatus.md) · [Code](source.py) · [Output](source.txt)

A source sends a sign encoded in a complex phase. A second source supplies a reference. Measuring the two together gives the R414 prediction. Does that prove the two sources carried separate oriented states? There is another explanation for all the allowed readings. The distinction matters if we want the observer to live inside the very apparatus used to establish a direction.

## 1. What all allowed experiments can see

The path has degenerate energy, with $\rho_s=(I+sY)/2$, $s=\pm1$. The label is chosen independently of all shared source preparation. Let $\sigma$ denote the reference after pinching into its energy sectors, as in [R414](../Draft-R414/Direction.md). Use an energy eigenbasis with real Hamiltonian. Every effective effect is real and commutes with total bare energy. For any density $X$ the complete accessible state is
$$
 \mathcal E(X)=\tfrac12\Delta(X+\bar X).
$$
Indeed every such effect has the same expectation on $X$ and $\mathcal E(X)$. If two accessible states differ, the positive spectral projection of their difference is itself allowed and separates them. Thus the representative among real energy-block-diagonal states is unique. This is an equality about a specified set of effects, including any apparatus that realizes them.

Put $\tau=(\sigma+\bar\sigma)/2$, $D=(\sigma-\bar\sigma)/2$. For the nominal independent sources the representative is
$$
 \Omega_s=\mathcal E(\rho_s\otimes\sigma)
   =\tfrac12(I\otimes\tau+sY\otimes D)
   =\tfrac12(\rho_s\otimes\sigma+\rho_{-s}\otimes\bar\sigma). \tag{1}
$$
It is real and stationary under the bare energy. Each marginal $I/2,\tau$ has lost the orientation. Together the systems keep exactly the original contrast $`\|D\|_1`$. In particular $\Omega_-$ is obtained from $\Omega_+$ by the real gate $Z$ **on the path alone**. The reference source need never learn the sign. The [machine](Apparatus.md) prepares $\Omega_+$ from a fixed real state before the sign is applied.

If the two sources must instead be independent and each must itself supply a real state, the expectation of every odd-times-odd test $Y\otimes J$, $\bar J=-J$, vanishes. Shared classical randomness among products of locally real states still gives zero. The representation (1) is separable in ordinary complex quantum theory. It is not a mixture of real products when $D\ne0$. A deliberate common preparation or a physical phase convention changes the answer.

## 2. An exact correlation price

Use bits, $S(\rho)=-\mathrm{Tr}\rho\log_2\rho$ and $I(P:R)=S(P)+S(R)-S(PR)$. Condition throughout on the externally chosen sign. Averaging over an equally likely sign before computing the information would erase the correlation. Among all **real** states reproducing the complete allowed statistics of the nominal product, the minimum path–reference mutual information is
$$
 \boxed{\ I_{\min}=S(\tau)-S(\sigma).\ } \tag{2}
$$
The two path eigenvectors of $Y$ are orthogonal. Reading (1) as a block matrix in that basis gives $S(\Omega_s)=1+S(\sigma)$. Any real simulator with the same readings reduces to $\Omega_s$ under energy pinching on the reference. This local channel cannot increase mutual information. Equation (1) attains the bound. This uses the usual data-processing inequality for quantum relative entropy, as in [Müller-Hermes and Reeb](https://arxiv.org/abs/1512.06117).

This is a minimum over the **supplied joint state** under a real-state requirement. The ordinary complex product has zero mutual information. No energy, communication cost, or hardware price in bits is identified with (2).

For identical three-level references in [R414](../Draft-R414/Three.md), write $A_E,B_E$ for the masses of even and odd top-level counts at energy $E$. Each pinched sector is pure up to its mass $q_E=A_E+B_E$. Its real part has the two eigenvalues $A_E,B_E$. With binary entropy $h_2$,
$$
 I_{\min}=\sum_{q_E>0}q_E h_2(A_E/q_E),\qquad
 C=\sum_E 2\sqrt{A_E B_E}.
$$
Both first become positive at the same copy count. At the first collision with equal populations, $n=M$, the price is $(M+1)h_2(1/(M+1))/3^M$ bits. Hence a first possible reading can correspond to a very small correlation. No continuous time parameter was estimated to obtain it.

## 3. One score rather than a full table

Consider two references with levels $0,1,2$ and complex amplitudes $(1,1,i)/\sqrt3$. Pinch the pair by their **total** energy. Only energy two has an imaginary term. Set
$$
 u=|11\rangle,\qquad v=(|02\rangle+|20\rangle)/\sqrt2,\qquad
 J=i(|v\rangle\langle u|-|u\rangle\langle v|).
$$
The real marginal $\tau$ has weights $a=1/9,b=2/9$ on $u,v$. Its other four energy sectors have weights $1/9,2/9,2/9,1/9$ on one real direction each. The sign score is $c=\mathbb E[sY\otimes J]$. For real joint states with these fixed marginals, the **entire tradeoff** is

```math
 |c|\le2\sqrt{ab},\qquad
 I_{\min}(c)=q\left[h_2(a/q)-
 h_2\!\left(\frac{1+\sqrt{(a-b)^2+c^2}/q}{2}\right)\right],\qquad q=a+b. \tag{3}
```

**Proof.** Pinch the reference in energy and dephase the path in the $Y$ basis. The latter is an average of identity and conjugation by the real matrix $iY$. Both preserve the marginals, reality and score and cannot increase mutual information. The twirled state has conjugate conditional densities on the two path signs, averaging to $\tau$. Any zero direction of $\tau$ vanishes in both by positivity. A real one-dimensional sector has no imaginary freedom. On $u,v$ the only possible imaginary Hermitian correction is a real multiple of $J$. The score fixes it to $s(c/2)J$ for the positive path branch. Positivity gives the stated range, and diagonalizing the two by two block gives (3). The state already in this form attains it for every allowed $c$.

At the R414 target $c=2\sqrt2/9$, equation (3) gives $h_2(1/3)/3$, approximately **0.3061 bits**. With zero score the minimum is zero. Treating sign labels as a shortcut to setting the pointer would change the experiment. The next construction carries the sign to the path only.

## 4. How to tell two preparations apart

Use two freshly made pairs at each trial. Take each reference in its already energy-pinched state. With coherent references and a common unknown wait one must pinch the combined energy. Separate pinching could erase a measurable coherence in that different experiment. Independently choose the two sign labels, apply them only to the paths, and randomize a **real swap** of the references before testing path one. The routing choice is independent of both preparations. The measurement is always the same $Y\otimes J$, a real observable commuting with energy. The references have equal Hamiltonians so the swap preserves their combined energy.

| Preparation assumption | Original pairing | Swapped pairing |
|---|---:|---:|
| Complex product sources using the same orientation | $2\sqrt2/9$ | $2\sqrt2/9$ |
| Two independent copies of the real representative (1) | $2\sqrt2/9$ | 0 |
| One unresolved global conjugation shared by both pairs | $2\sqrt2/9$ | $2\sqrt2/9$ |
| Locally real products without the shared preparation | 0 | 0 |

Every entry is a signed mean including zero outcomes. After swapping independent copies of (1), the new path–reference marginal is exactly $I/2\otimes\tau$. For one shared convention, apply conjugation once to the entire product, with probability one half. The two signs of orientation always cancel in $Y\otimes J$. The same operation done globally over **any** finite family reproduces its entire table of allowed effects. Thus re-pairing tests independence of the particular source preparations. It cannot rule out an arbitrary common cause.

**A diagnostic for shared drift.** Suppose the sole error is a latent reversal $`g_i\in\{\pm1\}`$ on each path and its reference. Conditional on those labels the pairs are ideal product states with either orientation. Then the mean score of path $i$ with reference $j$ is $`c_*\mathbb E[g_i g_j]`$, $`c_*=2\sqrt2/9`$. Divide by $`c_*`$ to read the correlation only under this error model. For three sources with correlations $r_{ij}$, one necessarily has $1+r_{12}+r_{23}+r_{31}\ge0$ and the three versions from flipping one sign. These inequalities are sufficient by mixing the four relative sign patterns with weights equal to the four left sides divided by four. Failure would reject that drift model subject to routing and detector calibration. It would not single out a unique replacement.

**Possible predeclared comparison.** In independent balanced trials record the score $s_1 B$ on the first path with its own or the swapped reference. At 2,000 trials per setting and no losses, simultaneous error bars of radius $\sqrt{2\log(400)/2000}\approx0.07740$ for the two means fail with probability at most 0.01 by the bounded-variable exponential inequality. Add separately justified systematic allowances. Mean scores of 0 and 0.31427 in the swapped setting are separated by more than two such radii. Test also the zero-phase preparation, reverse the programmed relative phase and blind the sign and routing from the terminal reader. Uncontrolled common memory, label leakage, routing errors and outcome-dependent losses can all invalidate the inference. If the trial labels remain correlated across runs the independent-trial inequality needs replacing.

## 5. Where this sits

The need for an explicit source independence contract in real simulations has direct precedents. See [Caves, Fuchs and Rungta on rebits](https://arxiv.org/abs/quant-ph/0009063), [Renou et al. on network sources](https://arxiv.org/abs/2101.10873) and [Weilenmann, Gisin and Sekatski on partial independence](https://arxiv.org/abs/2502.20102). The present calculation fixes a particular signal, reference marginal, energy rule and detector. Equations (2) and (3) price ordinary mutual information in that model. The network and entanglement costs in those papers have different definitions. [Reuse](Reuse.md) asks what happens if the same reference is deliberately used for several readings. No experimental result or general novelty claim is implied here.
