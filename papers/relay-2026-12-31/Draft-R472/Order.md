# When does a second visit improve the guess?

**Daniel John Murray · The Bounded Observer · R472 · 31 December 2026 · Local draft**

[Guide](README.md) · [Lean selection theorem](Visits.lean) · [Checks](order.py) · [Numerical record](order.txt)

## The task

Hide a fair sign in the relation between two registers. The reader sees only whether a signal returns. On success the reader may send the returned state through once more. All attempts count. When can this second visit improve the reader's best guess of the sign?

**Within the class below, only four active exchanges can give a strict gain.** The sharp increase in the probability of guessing correctly is $24/2401$, just under one percentage point. Two exchanges can already give information on the first visit. A second observation in that case may change posterior probabilities without improving the best guessing accuracy. With six exchanges an example first gives information on the third visit.

This singles out a number for a specified information task. A physical observer's reason to use that task is open. The proof assigns no direction to space or time.

## What is supplied

Use an exact joint minimizer of [R471](../Draft-R471/Choice.md) with $n\ge2$ active exchanges. Write $\Gamma_i$ for Hermitian involutions with $`\{\Gamma_i,\Gamma_j\}=2\delta_{ij}I`$. No angle between operators was required in the proof of that result. Here we assume in addition the following.

1. There is a calibrated Hermitian involution $\chi$ reversing **all** these directions by conjugation. For odd $n$ this can require more than a minimal representation. It has trace zero.
2. A second register supports arbitrary Hermitian involutions $M_i$ and a balanced Hermitian sign $J$. Activate each exchange by applying a quarter turn $T_i=iM_i$ on its forward branch and $T_i^\dagger$ on its reverse. This is a coherent extension of the R471 phase controls. It is an extra capability.
3. With $\tau$ denoting normalized trace, the two preparations are $\rho_\pm=(I\pm\chi\otimes J)/D$ in total dimension $D$. They can be made by mixing sign sectors with the required parity. The individual registers are maximally mixed in both cases. No external record of the sign is visible to the guesser. Calibration trials can of course retain the truth for scoring.
4. At each return project onto the same launch subspace and preserve the two returned registers without resetting or applying another control. The reader receives only the stopping record. Access to the preparation tag, arbitrary tomography or a different probe changes the task.

Set $S=\sum_i\Gamma_i\otimes M_i$, $d_n=2n-1$ and $a=n^2-n+1$. The return amplitude is $A=(-(n-1)I+iS)/d_n$. It is normal, so $r$ successive successes have effect $F^r$ with

```math
 F=A^\dagger A=\frac{aI+X}{d_n^2},\qquad
 X=\sum_{i<j}\Gamma_i\Gamma_j\otimes[M_i,M_j].
```

Let $`t(Z)=\mathrm{Re}\,\tau((\chi\otimes J)Z)`$ and $b_r=t(F^r)$. The two success probabilities are $\tau(F^r)\pm b_r$.

## Information in a stopped history

The three outcomes are first failure, return followed by failure, and two returns. The signed halves of the differences of their two probability vectors are $-b_1,b_1-b_2,b_2$. In a fair binary comparison the best accuracy is half plus one quarter of the absolute probability differences summed over outcomes. The extra accuracy from the finer record is therefore
$$
 G=\frac{|b_1-b_2|+|b_2|-|b_1|}{2}
   =\mathrm{dist}(b_2,[\min(0,b_1),\max(0,b_1)]).
$$
In particular $0\le G\le |W|$ for $W=b_2-\tfrac23 b_1$.

## Counting by signs

Under conjugation by $\Gamma_i\otimes I$ the functional $t$ changes sign. A summand of $X$ also changes sign exactly when its two-element label set contains $i$. Therefore a single term can contribute only when that set contains every label, giving $n=2$. For a product of two terms each label must occur exactly once. Their sets must be disjoint and exhaustive, giving $n=4$. This elementary argument works for arbitrarily large registers.

Since $t(I)=0$, for $n=2$ one gets $b_2=2a b_1/d_n^2=2b_1/3$. For $n\ne2,4$ both signed means vanish. For $n=4$, $b_1=0$ and $G=|b_2|$. Thus a nonzero $W$ selects four, with the same answer as positive $G$ in a single homogeneous device. [Visits472.selects_four](Visits.lean) proves the selection from the signed functional, conjugation rules, expansion and normalization. It accepts a general ring and an arbitrary finite set of labels.

For $n=4$, put $\kappa=\tau_{\rm spin}(\chi\Gamma_1\Gamma_2\Gamma_3\Gamma_4)$. The only surviving terms of $S^4$ use all labels. Hence
$$
 b_2=\frac{\kappa}{2401}\sum_{\pi\in S_4}\mathrm{sgn}(\pi)
 \tau_{\rm reg}(J M_{\pi(1)}M_{\pi(2)}M_{\pi(3)}M_{\pi(4)}) .
$$
Every normalized trace here has modulus at most one. Equality in $|b_2|\le24/2401$ is attained by taking $\chi=\Gamma_1\Gamma_2\Gamma_3\Gamma_4$, a second copy of the four generators as the $M_i$, and $J=M_1M_2M_3M_4$. The table gives probabilities with all attempts included.

| Observation | Positive sign | Negative sign |
|---|---:|---:|
| First return | $13/49$ | $13/49$ |
| Both returns | $217/2401$ | $169/2401$ |
| Second conditional on first | $31/91$ | $13/49$ |

The best one-attempt accuracy rises from $1/2$ to $2449/4802$. For even $n$ the same missing-label rule gives $b_r=0$ if $`2r<n`$. A matched pair of Clifford registers with appropriately phased volume signs gives $|b_{n/2}|=n!/(2n-1)^n$. For odd $n$ an even word cannot contain all labels an odd number of times. This is a hierarchy of different tasks. Selecting the second visit is consequential.

## What equality requires of the other register

Fix $n=4$ for this section. Let $`\|\cdot\|_2`$ denote normalized Hilbert–Schmidt norm. If $|b_2|\ge(1-\eta)24/2401$ for $0\le\eta<1$, both $|\kappa|$ and the absolute mean of the 24 signed traces are at least $1-\eta$. The mean is real by reversing the words. Thus for some sign $\sigma$, the mean squared distance from the 24 signed products to $\sigma J$ is at most $2\eta$. Similarly $\chi$ lies within $\sqrt{2\eta}$ of a signed volume operator.

Swap any adjacent pair of letters. The squared distance between the two signed words is $`\|\{M_i,M_j\}\|_2^2`$. Each pair occurs adjacently in twelve words and each word has three neighbours. The squared triangle bound gives

```math
 \|\{M_i,M_j\}\|_2^2\le16\eta,\qquad
 \sum_{i<j}\|\{M_i,M_j\}\|_2^2\le48\eta .
```

For the sum, count six unordered edges per label pair. The total squared distances over the 36 edges are at most $2\cdot3\cdot24\cdot2\eta$. Dividing by six gives the second estimate. At exact saturation the second register itself must carry the Clifford relations and $J$ must equal its volume up to sign. Both registers have dimension divisible by four by the paired signs argument in [R470](../Draft-R470/Records.md).

## Mixtures, tests and failures

For incoherent mixtures with sign-independent weights fixed across both visits, the signed means and $W$ are linear. If $w_4$ is the fraction in the four-control class, $w_4\ge2401|W|/24$. A nonzero reading guarantees a component. Cancellation can hide it. A dark reading cannot exclude four.

Score first failure, second failure and two returns as $0,-2/3,1/3$. Half the difference of the two sign means estimates $W$. With $N$ fresh independent trials **per sign**, the two-sided Hoeffding bound at error $t$ is $2\exp(-4Nt^2)$, since the weighted observations have range widths $1/(2N)$. With $N=53{,}028$, classify as the four-control alternative if the absolute estimate exceeds $12/2401$. The error is at most 1% against either a device with no four component or an exactly saturated four device. Intermediate cases and systematic errors need different bounds. This is a synthetic design. The [replay](order.txt) also treats the different question of a fixed unknown sign in the saturated device.

**What can fool the test?** With Pauli matrices $X,Y,Z$ take two controls $\Gamma=(X,Y)$ and $\chi=Z$. Let $C=Z\otimes I$ on two auxiliary bits, $M_1=I\otimes X$, $M_2=I\otimes Y$ and $J=Z\otimes Z$. Use the unitary $T_i=C/2+i\sqrt3 M_i/2$ instead of a pure quarter turn. Then $b_1=0$ and $b_2=2/27$, larger than the certified four-control optimum. Dropping reversal instead, $\Gamma=(X,Y,Z)$ with $\chi=Z$, $M=(X,Y,(X+Z)/\sqrt2)$ and $J=X$ gives $b_1=0$ and $b_2=-4/625$. Both are [checked directly](full.py).

## A constraint connecting the two experiments

Define $`J_s=\frac12\sum_{i<j\le3}\|[M_i,M_j]\|_2^2`$ and $`J_4=\frac12\sum_{j\le3}\|[M_j,M_4]\|_2^2`$. The alternating four-letter product above is

```math
 \{[M_1,M_2],[M_3,M_4]\}
 -\{[M_1,M_3],[M_2,M_4]\}
 +\{[M_1,M_4],[M_2,M_3]\}.
```

Cauchy–Schwarz for the trace with unitary $J$ and then for the three terms yields
$$
 2401|b_2|\le 4\sqrt{J_s J_4}\le 2(J_s+J_4).
$$
Both inequalities are sharp at the matched example. [The unsigned experiment](Loops.md) measures these order costs. In particular a nonzero signed response and a perfectly passive fourth exchange are incompatible **in the same configuration**. Using the probe to identify the number of available controls and then exchanging it for a clock is a change of setting. A dynamical explanation of that change remains open.

The grade cancellation is a finite version of a familiar chiral trace selection rule. Compare the [heat-kernel calculation of chiral traces](https://arxiv.org/pdf/gr-qc/9702011#page=15). The binary game, controls and normalizations above are specified separately.
