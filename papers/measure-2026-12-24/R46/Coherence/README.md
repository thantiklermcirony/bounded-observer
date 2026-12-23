# Three uses of the same unknown interaction

**R46 · Prediction, simulation and what the record discards**  
[Matrix and counting checks](three.py) · [Results](results.txt) · [Lean algebra](../Learner.lean) · [Prediction from recorded signs](../Calibration/README.md)

A physical memory can keep the interfering alternatives, or keep just a sign from each wait. How much difference does that make if we want the machine to produce a single bit with the predicted probability?

## 1. The question

Use hidden Hermitian involutions $S,T$ as in [R45](../Earlier/Inside-Process-README.md). Put
$$
 A=(S+T)/2,\quad D=(S-T)/2,\quad B=Z_1 A+ Z_2 D,\quad
 C=(ST+TS)/2,\quad J=(ST-TS)/2.
$$
Here $A,D$ are operators, distinct from the sign probabilities in the calibration note. Then $B^2=I$, $AD=-DA=-J/2$, $J^\dagger J=I-C^2$, and $C$ commutes with the entire hidden algebra. The initially independent hidden state may have an inaccessible reference.

One call means the field-free half wait $U=cI+i b B$, with $\theta=\pi s/2$, $c=\cos\theta$, $b=\sin\theta$ and $r=b^2$. The common time-scale multiplier $s$ is unknown. Every visible pair starts at $|++\rangle$ in the $X$ basis. The target is the R43 probability of both signs reversing with the second, oppositely driven generator at the prescribed relative duration. In a sector $C=x$ the target is

```math
 F(x,s)=(1-x^2)\,r^3. 
```

The two available learning outcomes, first-only and second-only flips, have probabilities $u=r(1+x)/2$ and $v=r(1-x)/2$. Thus $F=4uv(u+v)$. A signed or unbounded estimate, a probability forecast and a physical output bit are different tasks.

## 2. An exact physical bit

Keep the visible pair coherent between two calls and insert the fixed visible $X_1$. Check for $--$ on that pair. On a third call with a fresh visible pair check for either single reversal. Keep the same hidden system. Return 1 exactly when both checks pass.

The amplitude of $--$ after $U X_1 U$ is
$$
 -b^2(AD-DA)=rJ.
$$
The constant and single-hop terms vanish. The opposite signs of the two histories turn their cancellation into addition. The probability of a single reversal on the third call is $r$ independently of the hidden state, including after the first check. This gives $F$ exactly for every sector and every multiplier. Averaging gives the correct answer for every hidden preparation. The procedure simulates a particular event. Its conditional hidden output need not match that of the driven apparatus.

**Minimum calls for this unknown-scale task.** Suppose the only dependence on the scale is through calls of this duration, with fixed scale-independent controls, arbitrary ancillas and bounded call count. Each amplitude has trigonometric degree at most the number of calls in $\theta$, so every outcome probability has degree at most twice that. This remains true after summing probabilities over adaptive histories, without postselection. For $x=0$, $\sin^6\theta$ has nonzero degree six. Three calls are necessary. Calibrated scale, other durations, a supplied extra drive, or conditioning on a success event changes the question.

**Variable information leakage.** Suppose only the two single-reversal histories after the first call are marked by normalized vectors with real overlap $w$, or use the real part of a complex overlap. The resulting success probability is $(1+w)F/2$ by adding the two equal amplitude vectors. An unread perfect path record gives $F/2$. With no path marker it is $F$. This prediction concerns a specified controlled tagging operation. It has no dependence on a person noticing the outcome.

The two-call ordering mechanism extends the R42 flip calculation. The additional call, the exact all-scale objective, and the comparisons below define the scope here.

## 3. If only individual sign records survive

Restrict this reader to $n$ identically prepared visible pairs, each read separately after one field-free half wait, with only these classical signs retained. The reader can use independent coins and arbitrary computation. The hidden system persists. On a sector $x$ the probabilities are the same after every history because the three effects are scalar there and the sector is preserved. Thus the signs are conditionally independent. The dependence between sectors survives. Resetting the hidden system after every read would change this experiment.

Let $K,L$ count the first-only and second-only reversals. Write a probability
$$g_n=4KL(K+L)/n^3.$$
It belongs to $[0,1]$. A randomized classical reader can return 1 with that probability, for example by comparison with a uniform integer in $[0,n^3)$. This uses an independent randomness resource. Unrolling the multinomial moments gives
$$E[g_n]=4uv(n-1)((n-2)r+2)/n^2.$$
Indeed $KL(K+L)=K(K-1)L+KL(L-1)+2KL$. With $h=1/n$ the bias is
$$
 (1-x^2)r^2 h [2(1-h)(1-r)-r].
$$
Its absolute value is at most $1/n$, since $0\le r\le1$ and $2r^2(1-r)\le1$. At $x=0$, $r=1$ it equals $-1/n$.

For a forecast rather than just the mean output bit, each record replacement changes $g_n$ by at most $4/n$. On the probability triangle the two partial derivatives of $4uv(u+v)$ and their difference have absolute value at most four. The bounded differences inequality therefore gives
$$
 \Pr(|g_n-F|>1/n+t\mid x,s)\le 2\exp(-nt^2/8).
$$
It also holds for a threshold fixed in advance with a margin larger than this error. The observation learned on one device is a forecast for its retained sector. One run need not learn the ensemble weights.

### Lower bound for every sign-only bit generator

Take $r=1$. A sign is then a binary variable $z_i=\pm1$ with probability $(1+xz_i)/2$. For any rule on at most $n$ records pad unused draws and let $H(x)$ be the probability it returns **zero**. This is a weighted sum of $W_x=\prod_i(1+xz_i)$ over words, with nonnegative weights $2^{-n}$ times each conditional probability of zero. To simulate the bit within absolute error $\epsilon$, we need $|H(x)-x^2|\le\epsilon$.

Put $x=1/\sqrt n$ and $y=2x/(1+x^2)$. Then
$$
 W_x^2=(1+x^2)^n W_y\le 3W_y,\qquad
 28W_x\le196+W_x^2.
$$
Summing gives $28H(x)\le196H(0)+3H(y)$. Since $y^2\le4/n$ this forces
$$
\boxed{\frac{16}{227n}\le \inf_{\rm rules}\sup_{x,s}|\Pr(1)-F(x,s)|\le\frac1n.}
$$
The constant on the left is a bound. The order in $n$ is sharp. The Lean file checks the finite-weight tilt, summation and bound, and a separate algebraic bias calculation. The reduction to the specified measurement experiment is written here.

Even if stopping after a random number of records is permitted, almost-sure finite exact simulation fails at $r=1$. At $x=0$ every finite sign word has positive probability. An exact generator could therefore have no finite word giving zero with positive conditional probability. It then cannot give zero at any interior $x$.

## 4. What would falsify the model?

For a common scale and the same hidden preparation compare the driven double-flip rate, the three-call coherent bit, and the tagged bit. A perfectly distinguishing marker predicts the ratio one half whenever the untagged rate is nonzero. Estimate the uncertainty in each rate and marker overlap separately. A persistent mismatch challenges the phase relation, clock stability, preparation, intervention or hidden coupling. The [clock-drift calculation](../Calibration/Variation.md) gives a reason the matching can fail.

At unit click rate $4p(1-p)$ is a familiar quantum Bernoulli factory objective. See [Dale, Jennings and Rudolph](https://www.nature.com/articles/ncomms9203) and [the experimental study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6357723/). The resources here are repeated calls to a shared hidden interaction and the specified visible operations. No general separation of quantum and classical science or priority for the Bernoulli task is claimed.
