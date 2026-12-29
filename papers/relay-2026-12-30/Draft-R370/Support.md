# What does it cost to hide one extra direction?

**R370 · Written proof and finite checks**

[Standard-library script](support.py) · [Output](support.txt)

An extra bit can hide a coupling if a first reading removes its active sector. A full-rank approximation can be arbitrarily hard to distinguish by finite observation. These two issues have separate prices. Purity for excluding a sector is measured here by entropy deficit in bits relative to uniform. All uncontrolled storage, including any environment taking the old bit, must be included.

## 1. A sharp price for losing support

A $D$-dimensional register starts maximally mixed, independently of an apparatus of dimension $d$, rank $r$ and state $\sigma$ with descending eigenvalues $\lambda_i$. Joint evolution is unitary. The reading is unconditional, with no rejected trials. For any designated subspace of dimension $`1\le s<D`$ in the register, write $sd/D=k+\theta$ with integer $k$ and $0\le\theta<1$. The largest attainable final probability of this subspace is

$$\sum_{i=1}^k\lambda_i+\theta\lambda_{k+1}.$$

Indeed the joint target has rank $sd$. Its weight is bounded by the sum of that many largest joint eigenvalues, because each eigenvector can contribute at most its full weight. Each $\lambda_i/D$ occurs $D$ times. Aligning eigenbases attains equality. This optimizes a support requirement alone. Other constraints on a specific instrument may cost more.

Exact confinement requires $Dr\le sd$. Thus the initial apparatus deficit $\log_2 d-S(\sigma)$ is at least $\log_2(D/s)$. Losing one direction costs at least $\log_2(D/(D-1))$ bits. Deleting the entire one-sector of a flag costs at least one bit. The rank condition applies to any independent full-rank register input. The probability formula assumes the maximally mixed input.

For a half-space occupied with probability at least $1-\epsilon$, $0\le\epsilon\le1/2$, the deficit is at least $1-h_2(\epsilon)$. The output flag has entropy at most $h_2(\epsilon)$, with $h_2$ binary entropy. This follows by dephasing the flag and bounding the entropy of its measured distribution. Subadditivity and conservation of the joint entropy give the result. Swapping the flag with a bit of probabilities $(1-\epsilon,\epsilon)$ attains it. An unconditional channel preserves full rank on all faithful inputs exactly when its image of the identity is positive definite, by comparison with multiples of identity. This property alone supplies no lower bound on its smallest eigenvalue.

## 2. Full support and almost identical transcripts

Let the original signed-outcome branches be $\mathcal J_s$ and assume their sum preserves full rank. Add a flag $f$, and replace the generator by

$$H'=H\otimes I+A\otimes |1\rangle\langle1|.$$

After every reading use the branches

```math
\mathcal J'_s(\rho)=\mathcal J_s(\mathrm{Tr}_f\rho)\otimes
  \mathrm{diag}(1-\epsilon,\epsilon).
```

This requires access to the flag at reads. The first reading precedes any differing wait, the initial marginal agrees, and intervening controls never mix the flag sectors. The controls in the zero sector are those of the original process. A tracial joint start allows arbitrary control prefixes before the first read. The original and enlarged models are compared only through their reported signs and settings. At $\epsilon=0$ the attempted extra coupling is invisible and the unconditional reading loses support. At every $0<\epsilon<1$ the unconditional reading preserves full rank.

With at most $N$ inter-read gaps, even a protocol choosing subsequent controls and wait durations adaptively satisfies

$$\boxed{\mathrm{TV}(\text{record laws})\le1-(1-\epsilon)^N.}$$

Pre-draw the $N$ independent flag values, including any unused ones. Conditional on all zeros the original process is reproduced exactly. Therefore no uniform finite sample bound can follow from full rank alone across this family.

**Attainment.** Take one tracial root, projective X readings, unit gaps, $H=0$, $A=(\pi/2)Z$. An active gap flips the X sign with certainty. The original sign never changes. The event of at least one flip attains the bound. With $\epsilon=10^{-5}$, 10,000 gaps give best equal-prior success about 0.5476. Reaching 95% probability of detecting the alternative at zero false alarms first takes 299,572 gaps. These are exact model probabilities. This example isolates the support issue and need not satisfy additional generic identification hypotheses.

## 3. Three meanings of repeatability

**One launch.** If the flag is reset only once and never disturbed afterward, one clean bit suffices to hide the sector indefinitely. A single biased blank instead leaves probability $\epsilon$ of entering the active sector. That is a single latent draw, with no independent opportunity at every gap.

**A universal reset on fresh inputs.** Replacing $N$ independently maximally mixed input flags by the prescribed biased state costs at least $N[1-h_2(\epsilon)]$ bits of initial deficit, even if only those output marginals are required. Apply subadditivity to all output flags and the remaining apparatus. Independent swaps attain equality. This charges the replacement component alone. A particular stream can have much less entropy to clear.

**A fixed repeated unitary holding the same flag at zero.** Consider a closed parking device on $f$ and its apparatus. The same $V$ acts each step with no outside time label or additional operation. For either starting flag value and apparatus state $\sigma$, require zero at every step $1,\ldots,N$, evaluated on uninterrupted runs. The exact condition is

$$\boxed{d\ge(N+1)r.}$$

Put $`E=|1\rangle\otimes\mathrm{supp}\,\sigma`$, $`F=|0\rangle\otimes\mathrm{supp}\,\sigma`$. The $N$ subspaces $V^jE$, $1\le j\le N$, lie in the zero sector and are mutually orthogonal by shifting the earlier exponent to zero. $V^N F$ also lies there and is orthogonal to each by the same shift. Conversely, for each occupied apparatus basis label $i$, cycle through $(1,i),(0,i),(0,i+r),\ldots,(0,i+Nr)$, then back to $(1,i)$. Other cells can remain fixed. The deficit $\log_2(N+1)$ is attained by flat rank-$`r`$ preparation at equality. No finite such closed device can park both possible inputs exactly forever.

There is a noisy version. Suppose each tested time and either starting flag have error at most $\epsilon\le1/2$. Then

$$\log_2 d-S(\sigma)\ge
\log_2(N+1)-\tfrac{N+4}{2}h_2(\epsilon).$$

For a uniform label $j=1,\ldots,N$, encode the initial one-flag state after $j$ steps. For the extra equally likely label $N+1$ use the initial zero-flag state after $N$ steps. Each state has entropy $S(\sigma)$. Their average has entropy at most $\log_2 d+h_2(\epsilon)$ by the final flag condition. For each $a=1,\ldots,N$, given $j\ge a$, the binary question $j=a$ can be decoded with error at most $\epsilon$ by undoing $a$ steps and testing for one. This is a mathematical decoder, with no reverse hardware assumed. The conditional entropy left for each such question is at most $h_2(\epsilon)$ by data processing and the binary error bit. Expand label information by the chain rule along the ordered questions. The probabilities of reaching them sum to $(N+2)/2$. Comparing this lower bound on label information with the entropy of the average minus $S(\sigma)$ proves the inequality.

The parking theorem includes every storage factor participating in that fixed unitary. An external clock, changing read operation, exported history or growing supply of fresh states changes its premises. It does not impose a logarithmic cost on an independently supplied one-time switch. No heat bath or energy price is assumed.
