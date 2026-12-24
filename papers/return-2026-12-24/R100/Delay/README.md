# One bit arrives late

[Research map](../README.md) · [Selection](../Select/README.md) · [Proof in Lean](Delay.lean) · [Direct simulation](check.py) · [Results](results.txt) · [Score new trials](score.py)

## A game played entirely with readings

Three fresh meters couple to the same balanced sign without changing it. A arrives first. B produces a clue $S=\pm1$ a little later. C supplies the hidden answer $Y=\pm1$ for scoring. Predict **C's actual reading**. Nobody needs to know the original sign. B and C are read in fixed bases, without feedback from A. Store no correlated side information outside A.

* **Early reader.** Make any finite measurement on A now. Keep the entire classical result and use the clue later to choose a prediction. Unlimited classical processing and independent randomness are allowed.
* **Delayed reader.** Preserve A until the clue arrives and then choose how to measure it.

They receive identical inputs. In the ideal example, all three contrasts are 0.6.

| Strategy | Success |
|---|---:|
| Use the clue alone | 68% |
| Read A in its best single-forecast basis and break ties using the clue | 68% |
| Best early measurement, including all three-outcome strategies | **71.2%** |
| Keep A and choose one of two simple axes | **73.04%** |
| Best possible delayed measurement | **73.051247%** |

The surprising part is the first improvement. The best early reader sometimes records **“use the later clue”** instead of guessing a sign. Comparing only with an early yes/no test would exaggerate the value of waiting.

## Derivation from recorded moments

Use Pauli coordinates $(I,X,Y_{\rm P},Z)$ for the first qubit. For the two later signs define four-vectors $m_i=\mathbb E[\sigma_i Y]$ and $n_i=\mathbb E[\sigma_i S Y]$. Each component uses its own matched setting. With subnormalized qubit states $\rho_{sy}$ for the two later readings, put

$$
H_s=2\sum_y y\rho_{sy}=\tfrac12[(m_0+s n_0) I+(\mathbf m+s\mathbf n)\cdot\boldsymbol\sigma].
$$

This identity only requires a common joint state and the stated disjoint operations. Let bias mean twice success minus one. Optimizing a binary guess after learning $s$ gives delayed bias $`D=\tfrac12\sum_s\|H_s\|_1`$ by measuring the sign of each $H_s$. For an early measurement write $E_i=w_i I+\mathbf e_i\cdot\sigma$, $|\mathbf e_i|\le w_i$, $\sum w_i=1$, $\sum\mathbf e_i=0$, and $v_i=(w_i,\mathbf e_i)$. Optimizing each guess separately gives

$$
A(E)=\tfrac12\sum_{i,s}|\mathrm{Tr}(E_i H_s)|=
\sum_i\max(|m\cdot v_i|,|n\cdot v_i|).
$$

This follows from $(|a+b|+|a-b|)/2=\max(|a|,|b|)$. The four deterministic pairs of guesses either always supply a sign or follow or reverse the clue. Even a continuous early outcome can be grouped by these four actions.

## Solve the model exactly

Use the [two-branch meter](../Select/README.md) with contrasts $\eta,\beta,\gamma\in[0,1]$ on A, B and C, respectively. The conditional qubits have Bloch vectors $(\sqrt{1-t^2},0,\pm t)$ for contrast $t$, and are independent given the sign. Read B and C along Z. Write $c=\sqrt{1-\eta^2}$, $h=\gamma\eta$, $b=\gamma\beta$, $k=b c$. Then $m=(0,0,0,h)$ and $n=(b,k,0,0)$. Because $h^2+k^2\ge b^2$, the late optimum has $D=\sqrt{h^2+k^2}$, using axes $(s k,0,h)/D$ when $D>0$.

Put $T=b+k$. If $T\le h$, choose $u=h,\ell=0$. Otherwise choose

$$
u=(T+h^2/T)/2,\qquad \ell=(T-h^2/T)/2.
$$

In both cases $0\le\ell\le k\le b$, $u^2=h^2+\ell^2$ and $u+\ell\ge T$. The upper bound on $\ell$ uses $b^2-k^2\le h^2$. For each permitted $(w,x,y,z)$,

$$
\max(|hz|,|bw+kx|)\le u w+\ell x.
$$

For the first term, squaring leaves $(\ell w+u x)^2+h^2(w^2-x^2-z^2)\ge0$. For the second, use $|x|\le w$. Summing cancels $x$, hence the upper bound is $u$. To attain it choose $t=\min(1,h/T)$ when $T>0$ and $t=1$ otherwise. The three effects have coordinates

$$
v_\pm=((1+t^2)/4,-(1-t^2)/4,0,\pm t/2),\qquad
v_?=((1-t^2)/2,(1-t^2)/2,0,0).
$$

Guess the indicated sign for the first two, and use $S$ on the third. The resulting bias $ht+T(1-t^2)/2=u$ certifies optimality. At $0<\eta,\beta<1$ and $\gamma>0$ one has $`\ell<k`$ and $D>u$. The gap vanishes for an uninformative target, an uninformative or perfect clue, or an uninformative or perfect A.

At equal contrasts $3/5$, $(h,b,k,u,\ell)=(45,45,36,53,28)/125$. Choosing the axis $(3s/5,0,4/5)$ beats every early reader by at least $23/1250$. [Lean](Lean-log.txt) verifies the absolute-value identity, dual inequality for every finite meter, attaining example, unit-disk upper bound and rational gap. State preparation and Pauli reduction are written arguments. [The simulation](results.txt) checks all 512 contrast triples on a grid via the full joint state. A depolarizing memory must preserve more than $`53/\sqrt{45^2+36^2}\simeq91.969\%`$ of the Bloch vector to beat the ideal early reader even with optimal delayed axes. See also the [finite reference threshold](../Cost/README.md).

## A prospective test that allows correlations between the meters

Freeze the protocol before collecting data. Interleave four arms using independent random assignments after preparation. On three arms measure A along X, Y or Z, with B and C fixed. On the fourth keep A, receive S and use the rational axes above. Log the prediction before revealing C. Retain every trial, define outcomes for loss in advance and check for communication, leakage, drifting calibration and timing changes. A delayed decoder must receive only A and the advertised clue. Include phase-randomized and duplicated-label controls. Changing the B measurement in response to A changes the game.

For **arbitrary** measured $m,n$ fix $\ell=28/125$ in advance. The early bias is at most

```math
U=\max_{v\in\{m,-m,n,-n\}}[v_0+\|\mathbf v-\ell\hat x\|_2].
```

Indeed $v\cdot v_i\le U w_i+\ell x_i$ for each choice. This bound requires neither conditional independence of the meters nor a privileged latent branch. It still requires a calibrated two-dimensional A, common statistics, trustworthy operations and isolation. It cannot certify the physical origin of a correlation. A loss of power or failure does not rule out quantum mechanics.

[score.py](score.py) accepts JSON with keys X, Y, Z each holding eight nonnegative integer counts in lexicographic order of (first outcome, S, Y), minus before plus. The key `late` holds [losses, wins]. Run `python -B score.py counts.json` with a fresh file. Positive margin is the predeclared criterion. Under independent identically distributed trials, with fixed or independently assigned arm sizes, $\alpha=0.01$, calibration minimum $N$ and delayed count $M$, bound each of eight moment errors by $r=\sqrt{2\log(32/\alpha)/N}$ using Hoeffding and a union bound. Estimate identity components on Z runs. Raise $\widehat U$ by $(1+\sqrt3)r$, convert to success, and subtract $\sqrt{\log(2/\alpha)/(2M)}$ from the observed delayed win fraction. The combined one-sided coverage is at least 99%. This does not budget apparatus errors. Measure and bound them separately. No optional stopping.

With **synthetic** counts, a million trials per arm gave a margin of +1.10 percentage points. A thousand per arm was inconclusive. Perfect copies and fully mixed inputs did not pass. These simulations use the unrestricted rational axes. The simple three-charge excess of 0.16 percentage points is smaller than the stated penalty at this sample size. The penalty alone would require 19,779,627 trials per arm at that excess, before budgeting power or calibration errors. These are checks of the scoring method. No physical delayed-choice trial is reported here.

### Prior work and boundaries

The underlying distinction between learning side information before and after a measurement is established in [Carmeli, Heinosaari and Toigo](https://arxiv.org/abs/1804.09693). [Acín and colleagues](https://arxiv.org/abs/quant-ph/0410097) show the power of adaptive individual measurements on pure copies. Our clue is fixed and the target is an actual third reading. The contribution here is the explicit reduction for these meters, the attainable benchmark, resource calculation and test specification. No priority claim is made.
