# What if the witnesses only have to be almost right?

**Daniel John Murray · R536 supplement · Paper proof**  
[Exact conversion criterion](Draft-R536/Source.md) · [Rebuild the three-age devices](R536-tolerance.py) · [Transcript](R536-tolerance.txt)

An exact preparation limit can give a misleading impression of how easy it would be to check. In the [three-age example](Draft-R536/Source.md), making two perfect target records from the negative source requires rejecting at least 10% of the attempts. Yet keeping **every** attempt can reach 99.940838% joint fidelity. For three targets the maximum falls to 99.278327%. Here is the exact trade-off including unequal success probabilities.

## Operational question

The input age $n$ is uniform over a period $L$. Write $x_n=U^n x$ for the input state, $Y_n=(V^ny)^{\otimes k}$ for the desired product, and assume $U^L=V^L=I$. A fixed instrument with one input has a success probability $p_n$. On success let the reduced output be $\sigma_n$. Treat the term with $p_n=0$ as zero. Define

$$
 p=L^{-1}\sum_n p_n,\qquad
 g=L^{-1}\sum_n p_n\langle Y_n,\sigma_n Y_n\rangle .
$$

The average fidelity **among accepted trials** is $g/p$ when $p>0$. This is the squared overlap convention. Each trial is graded against the full product target for its true age, so correlated outputs with good individual marginals can still do badly. The source setting must be hidden from the device and retained separately for grading. We take the entire pure input and target families as calibrated.

## Finite spectral formula

Let $\mu,\beta$ be the input and target phase distributions on the $`L`$th roots, where $`\beta=\nu^{*k}`$ for the single target distribution $\nu$. For fixed $p\in[0,1]$ the exact optimum is

```math
 \boxed{\displaystyle
 g_{\max}(p)=
 \max_{\eta,\tau}
 \left(\sum_{\ell=0}^{L-1}
 \sqrt{\tau_\ell\,(\beta*\eta)_\ell}\right)^2}
```

over probability vectors $\eta$ and vectors $0\le\tau\le\mu$ with $\sum_\ell\tau_\ell=p$. The same optimum is attainable with equal acceptance and equal conditional fidelity at each age. All additions in phase labels are modulo $L$.

**Proof of the ceiling.** Dilate the instrument to an isometry sending $x_n$ to the direct sum of an unnormalized successful vector $s_n$ and a failed vector. Introduce a label for the proof and form $s=L^{-1/2}\sum_n |n\rangle\otimes s_n$. Its squared norm is $p$. Let $P_\ell$ select the label Fourier vector with entries $L^{-1/2}\exp(2\pi i n\ell/L)$. The input has squared weight $\mu_\ell$ in this subspace. Acting only on the system preserves that weight between both flags, so $`\tau_\ell=\|P_\ell s\|^2\le\mu_\ell`$.

Let $Q$ project branchwise onto $Y_n$ tensored with arbitrary environment. Then $`\|Qs\|^2=g`$. If $g>0$, take $q=Qs/\sqrt g$. It has the form $L^{-1/2}\sum_n|n\rangle\otimes Y_n\otimes e_n$, where $`L^{-1}\sum_n\|e_n\|^2=1`$. Let $\eta$ be the squared norms of the normalized Fourier components of this environment list, using $\widehat e_j=L^{-1}\sum_n e_n\exp(-2\pi i nj/L)$. Expand $Y_n$ in its mutually orthogonal eigencomponents of squared norms $\beta_j$. In label mode $\ell$ the environment paired with component $j$ is $\widehat e_{\ell-j}$. Thus $`\|P_\ell q\|^2=(\beta*\eta)_\ell`$. Cauchy–Schwarz mode by mode gives the desired bound on $\sqrt g=\langle q,s\rangle$.

**Attainment.** For any chosen $\eta$ take environment vectors along a unitary orbit with those phase weights. The target-environment products then have orthogonal phase components of squared norms $`\gamma_\ell=(\beta*\eta)_\ell`$. Scale their components to squared norms $\tau_\ell$, keeping directions. When $\gamma_\ell=0$ and $\tau_\ell>0$ use orthogonal auxiliary success directions in a separate environment sector with the required phase. Add orthogonal failure components of squared norms $\mu_\ell-\tau_\ell$. The entire output orbit has the input Gram matrix. It is therefore obtained by one isometry on the input span. Its success norm is constant and covariance makes its fidelity constant across ages. Its overlap with the unscaled target-environment orbit equals the displayed sum, so it does at least that well. Maximizing gives equality. This also shows why an arbitrary age bias in acceptance cannot improve the optimum here. The argument requires uniform input frequencies in the grading.

## Closed curve for the negative source

Use $L=3$, $\mu=(1/6,5/12,5/12)$ and $\nu=(7/9,1/9,1/9)$. For $k\ge2$ put $a=1/6$ and $m=(1-(2/3)^k)/3$. Then $\gamma_0\ge m$ for every $\eta$. By the exact criterion $g_{\max}=p$ for $p\le a/m$. Above that threshold,

$$
 \boxed{\displaystyle
 \frac{g_{\max}(p)}p=
 \frac{(\sqrt{am}+\sqrt{(p-a)(1-m)})^2}{p}.}
$$

Indeed combine the last two terms by Cauchy–Schwarz. The remaining expression divided by $\sqrt p$ is the inner product of unit vectors $(\sqrt t,\sqrt{1-t})$ and $(\sqrt u,\sqrt{1-u})$ with $`t=\tau_0/p\le a/p<m\le u=\gamma_0`$. The angle between them is smallest at $t=a/p$ and $u=m$. Take $\eta=(0,1/2,1/2)$ and $\tau=(a,(p-a)/2,(p-a)/2)$. The other two coordinates then attain equality.

| Independent target records requested | Most attempts kept for perfect products | Best joint fidelity keeping all attempts |
|---:|---:|---:|
| 2 | 90.0000% | 99.940838% |
| 3 | 71.0526% | 99.278327% |
| 4 | 62.3077% | 98.493864% |
| 5 | 57.5829% | 97.839489% |

Here the target records are independent **in the specification**. Approximate outputs need not be products. The [script](R536-tolerance.py) checks 404 constructions at and above the perfect-product thresholds, verifying every joint projection and input Gram matrix. Replay beside this file with Python 3.11 and NumPy using `python -B R536-tolerance.py`.

## What would count as evidence?

At full acceptance, randomly select the age, hide it from the device and subsequently test the product projection selected by the retained age. A joint pass frequency reliably exceeding the ceiling challenges at least one assumption about the source, access, labels or measurement. For the ideal three-target ceiling, even a flawless sequence has probability at most $0.992783274^N$ in $N$ independent trials. With 500 such trials this is about 0.027. For two targets the analogous probability is about 0.744. These are prospective calculations for one prespecified test, assuming perfect calibration and full acceptance. A finite calibration uncertainty must be accounted for before using them. A leak of the hidden setting or a second input could explain a violation. This exercise supplies no empirical evidence that the universe follows the programme.
