# Can a finite instrument keep hiding recoil?

[Main study](README.md) · [Verification](Checks.md) · [Checks](walk.py) · [Transcript](walk.txt)

**R149 · One-frame control · Written derivation [D]**

A repeated push in one direction fills a finite reservoir. Alternating equal pushes can cancel forever. If the next direction is a fresh fair choice, how often must the instrument fail, even when it uses its entire memory to manage the recoil?

## 1. Make both directions charge the same account

Work in a single frame. Use the signed momentum coordinate of R148 and fix three readings of momentum per energy, $l=-3/2$, $z_0=-3/4$ and $u=3/2$. Define $Q=P-z_0H$ for the instrument and every hidden store, including any controls that exchange those quantities. Suppose additive energy and momentum are exactly conserved and the parent reading is $z_0$. For daughter energies with sum $D>0$ and ratio $r$ in the stated order, the reservoir gains

$$
\Delta Q=D\left(z_0-\frac{rl+u}{1+r}\right).
$$

At 7 the gain is $3D/8$. At $5/3$ the gain is $-3D/8$. Require the same daughter energy sum and resolved line assignments. Flipping the momentum axis between trials would change the quantity being charged.

If each actual line can depart by $\epsilon$ from its assigned value, the signed gain is at least $3D/8-\epsilon(D+E_{\rm in})$ in the requested direction, with exact $D,r$ and incoming energy $E_{\rm in}$. Subtract further certified error bounds for imperfect ratios or other exchanges. Use a strictly positive **uniform** lower bound $q$. Exact steps require equal kick magnitudes, a stronger condition.

The challenge asks for one of these two splits after the apparatus is prepared. Each sign must be fair and independent of the entire prior state, including any hidden memory. Count every assigned slot, including misses, refusals and resets. A control injecting a compensating transfer outside the account breaks the premise. The challenge presupposes the ability to request these outputs. It neither produces two moving observers nor demonstrates that the required settings exist in nature.

## 2. What can be guaranteed

Suppose the entire apparatus has $Q$ spectrum in $[Q_0,Q_0+W]$ at each trial boundary. Set $N=\lfloor W/q\rfloor$ and label the bins by $J=\lfloor(Q-Q_0)/q\rfloor$, from 0 to $N$. An exact successful step changes $J$ by the requested sign. A minimum step may jump any positive number of bins in that direction. Failure may reset the device arbitrarily inside the permitted range, a deliberately generous allowance. A reset cannot be hidden between successive successes.

Let $F_n$ count failed slots in a fixed schedule of length $n$. If play permanently stops, count all uncovered slots as failures for this statistic. A separate calculation below covers a run observed only until the first failure.

| Success rule | Maximum mean slots to first failure, counting the failure, in the bin model | Minimum long-run expected fraction failed |
|---|---:|---:|
| Exact steps | $M=\lfloor(N+2)^2/4\rfloor$ | $1/M$ |
| Minimum steps, $N=2m$ | $M=3\cdot2^m-2$ | $1/M$ |
| Minimum steps, $N=2m+1$ | $M=2^{m+2}-2$ | $1/M$ |

For $N=8$, exact steps force at least one failure per 25 slots on average in the long run. The minimum guarantee alone gives one per 46. At $N=20$ the denominators are 121 and 3070. Large optional kicks can help a device return to the centre after a change of sign. An apparatus limited to a narrow interval of possible kick sizes might do worse.

For finite $n$ let $V_{\min}$ be the smallest potential below. Then

$$
\mathbb E F_n\ \ge\ \frac{n-M+V_{\min}}{M}.
$$

These bounds cover arbitrary internal memory and coherent states under the transfer support condition in section 4. The optima are attained by abstract bin policies with all designated moves available and a reset on failure. A physical device may have stricter energy, momentum or control constraints.

## 3. The remaining number of slots

For each bin $j$, write $V_j$ for its potential and $U_\pm(j)$ for the highest potential among its legal successful destinations with the requested sign. Use zero for an empty set. Choose the potential to obey

$$
V_j=1+\frac{U_+(j)+U_-(j)}2,\qquad \max_j V_j=M.
$$

For exact steps use $V_j=(j+1)(N+1-j)$ with zeros at $-1,N+1$. Its second difference is $-2$. The maximum is at a central bin and $V_{\min}=N+1$.

For minimum steps put $i=\min(j,N-j)$. At the single centre of an even $N$ take $V_j=M$. Everywhere else take

$$
V_j=(M+2)(1-2^{-i-1}).
$$

From the left half, a step to the right can reach a centre. The best leftward move lands one bin farther from the centre, or fails at zero. Therefore $2V_j=2+M+V_{j-1}$ there, starting with $V_{-1}=0$. Reflect for the right half. At the single centre $m$ of $N=2m$, use $M=1+V_{m-1}$. At the left of two centres for $N=2m+1$, use $M=(M+2)(1-2^{-m-1})$. These give the displayed values. For $N\ge1$ the minimum is $1+M/2$ in this case. With $N=0$ every slot fails.

Success has next potential at most $U_\pm(j)$. Failure adds at most $M$ to that upper bound. Average over the fresh sign and sum over slots. The expected final potential is at least $V_{\min}$ and the initial one at most $M$, proving the finite bound. Starting in a centre, always choose the reachable bin closest to the centre. When no such bin exists, fail and reset to a centre. The one-step inequalities are then equalities. The bounded endpoint difference divided by $n$ tends to zero, proving sharpness for the long-run expected fraction. This policy uses $N+1$ evenly spaced values of $Q$.

## 4. Coherent reservoirs and permanent stops

Let $P_j$ project onto bin $j$, including all its internal degrees of freedom. For either sign and any prior history, write the success operation as $\mathcal S(\rho)=\sum_a K_a\rho K_a^\dagger$ and the failure operation as $\mathcal F$. Their sum preserves trace. Require $P_kK_aP_j=0$ whenever $k$ is not a legal destination from $j$. This holds for resolved conserved transfers of the stipulated support. One can establish it by checking that the entire input and output spectral supports of the recorded wave states permit only those apparatus changes. A bound on the **mean** transfer alone is insufficient.

Regard $V,U$ as operators diagonal on the bins, using $U$ for the requested sign. Let $A_t=1_{V\ge t}$ and $B_t=1_{U\ge t}$ for $t>0$. The support condition gives $A_tK_a=A_tK_aB_t$. Thus $`\mathcal S^*(A_t)`$ is supported on $B_t$ and bounded by identity, so it is bounded by $B_t$. Integration over $t$ gives $`\mathcal S^*(V)\le U`$. Also $`\mathcal F^*(V)\le M\mathcal F^*(I)`$. Averaging the two signs now proves the same expected-potential inequality without measuring the intermediate bins. A terminal failure can be represented by a dummy state with an absorbing failure flag when scoring a fixed schedule.

**Stopping at first failure.** Let $\rho_t$ be the unnormalized state on histories of $t$ successes, carrying all records needed for adaptive decisions. Let $`\lambda_t=\mathrm{tr}\,\rho_t=\Pr(\tau>t)`$ where $\tau$ is the index of first failure and $\lambda_0=1$. Propagate only the two equally weighted success operations. The removed mass $\lambda_{t-1}-\lambda_t$ is the probability of first failure at $t$. Never renormalize the surviving states. Then

$$
\mathrm{tr}(V\rho_t)\le\mathrm{tr}(V\rho_{t-1})-\lambda_{t-1},\qquad
\mathbb E\min(\tau,n)=\sum_{t=0}^{n-1}\lambda_t\le M-\mathrm{tr}(V\rho_n).
$$

Hence $\mathbb E\tau\le M$. For the central policy with no reset after the first failure, the displayed bound is an equality and the residual potential tends to zero since $\sum_t\lambda_t$ is finite. This gives the mean in the table.

## 5. A finite tail test

Set $b=\max_j|U_+(j)-U_-(j)|/2$, equal to $N$ for exact steps and $M/2$ for minimum steps when $N\ge1$. For $b>0$ and $n\ge1$,

```math
\Pr(F_n\le f)\le
\exp\left(-\frac{[n-M+V_{\min}-Mf]_+^2}{2nb^2}\right),
\qquad [x]_+=\max(x,0).
```

For $\theta>0$ integrate the projector inequality with weight $\theta e^{\theta t}$ to bound $`\mathcal S^*(e^{\theta V}-I)\le e^{\theta U}-I`$. Since $V\le M I$ and the total operation preserves trace,

```math
\mathcal S^*(e^{\theta V})+e^{-\theta M}\mathcal F^*(e^{\theta V})\le e^{\theta U}.
```

Averaging signs gives an upper bound $e^{\theta V}\exp(-\theta+\theta^2b^2/2)$ by $\cosh x\le e^{x^2/2}$, which follows termwise from the power series. Iterate on histories weighted by $e^{-\theta M F_t}$, bound the final exponential below by $e^{\theta V_{\min}}$ and the initial one above by $e^{\theta M}$. On $F_n\le f$ the history weight is at least $e^{-\theta M f}$. Minimizing over $\theta$ gives the stated bound. Outcome independence is unnecessary.

## 6. Failure controls and replay

On two bins a predictable alternating sequence can succeed forever. A sequence of ever smaller signed transfers whose magnitudes sum to at most $W/2$ also fits inside the interval from its midpoint, given continuous storage. Both defeat a premise. Postselection, leakage to uncounted supports and unrecorded resets invalidate the inference too.

Run **python -B walk.py** in this directory. The standard-library script uses exact arithmetic for 162 potential checks, 5,824 finite-horizon optimization tests and a four-bin coherent contraction with off-diagonal terms. It retains lost probability mass in the first-failure accounting. This checks finite examples. The general proof is written mathematics. No claim about a physical device or a human observer is verified by this replay.
