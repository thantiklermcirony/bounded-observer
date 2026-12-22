# Can a random clock calibrate itself against a memory?

**Daniel John Murray · 23 December 2026 · R19 · Model calculation following [R18](https://github.com/thantiklermcirony/bounded-observer/tree/45f7fcb7d82ac498b1d0f46e1cc5905a28d626a8/papers/memory-2026-12-23/Inside-Store)**

[Lean algebra](FlipRatio.lean) · [Reports](FlipRatio-log.txt) · [Calculations](population.py) · [Results](population.txt)

Start several independent timers. Read the bit when the first timer rings. Keep only the number of timers, the preparation, the chosen gap setting and whether the bit changed. **In a finite model those records can give the ratio between the clock rate and the memory energy gap.** The calculation requires a specific timing rule. Nobody needs to read the elapsed time on a trial.

This is a testable proposal within quantum mechanics. It uses a supplied system, memory, readout and repeatable timers. All figures here are predictions.

## 1. One bit flip, two explanations

For a deliberately matched pair of models the calculations give the following flip frequencies. Start from the same preparation each time.

| Timers started | Coherent interaction | Fixed symmetric jump process |
|---|---:|---:|
| 1 | 9.5806% | 9.5806% |
| 2 | 5.9016% | 6.2517% |
| 3 | 3.5986% | 4.6397% |

At a single timer rate a suitably chosen jump process can reproduce the entire probe scan. Freeze it after calibration. The second and third rows then disagree. This comparison addresses the specified memoryless jump model. It does not rule out general classical processes.

**Fixed comparison for planning.** If both probabilities in the three-timer row are specified exactly in advance by the parameters below, use 9,000 fresh independent trials. At most 370 flips favours the coherent block. More than 370 favours the frozen jump process. Direct binomial tails give error probabilities of about 0.48% and 0.83%, respectively. This is a worked example for those two simple hypotheses. It does not account for fitting parameters, apparatus errors, multiple comparisons or a third possible model. Both models may be wrong. A lab would need separate calibration and goodness-of-fit checks.

## 2. Determine the probabilities without using the energies

Assume the same diagonal source is available on independent trials. Label the occupied levels by $i$ and fix an anchor $o$. Assume an energy eigenbasis, $p_i>0$ and $\hbar=1$. For each edge use the same isolated interaction of strength $g\ne0$ in both directions. It couples only $|o,1\rangle$ and $|i,0\rangle$. The bit has signed splitting $x$ and the system gap is $v=E_i-E_o$.

Start the bit once in 1 and once in 0 on separate trials. If the conditional transfer probability is $W$ in either direction, the respective mean flip rates are $d=p_oW$ and $d'=p_iW$. A two-dimensional unitary has equal off-diagonal squared magnitudes, so this is automatic under matched waits in the ideal block. For $W>0$ the ratio $O_i=d'/d=p_i/p_o$ does not use the energy fit. With all levels covered, $p_o=1/(1+\sum_{i\ne o} O_i)$.

This compares two preparations **on the same transition**. R18 reversed the coupling, a different operation. Setting $x=-k$ can be implemented by swapping the labels and relabelling which bit preparation initiates the forward transition.

## 3. Three splittings replace a phase measurement

Read after a nonnegative exponential wait of unknown rate $h>0$, independent of the system and outcome. Its density is $h e^{-ht}$. With $\Omega^2=g^2+(v-x)^2/4$, R18 gives $W(t)=g^2\sin^2(\Omega t)/\Omega^2$. Direct integration of the cosine gives $h^2/(h^2+4\Omega^2)$ at frequency $2\Omega$. Therefore

$$
d(x,h)=\frac{2p_o g^2}{h^2+4g^2+(v-x)^2},\qquad R(x,h)=1/d(x,h).
$$

The reciprocal is a parabola in $x$. An unknown but stable clock rate changes its height. Its centre stays at the true gap. Let $L,M,R$ denote those reciprocals at $-k,0,k$ with $k>0$. Then

$$
C_x=L-2M+R=\frac{k^2}{p_o g^2},\qquad \frac{v}{k}=\frac{L-R}{2C_x}.
$$

A fourth setting $2k$ must give $3R-3M+L$. Hold this reading out. The test requires a real zero splitting and controlled relative settings. Unknown $g$ and $h$ can vary by edge but must remain stable across the scan of that edge. A common multiplicative detection efficiency cancels from the vertex and the odds if it also applies to both directions. Background counts do not cancel in general.

With a common bit unit $k$, all observed vertices must be a single constant times $-\log O_i$ precisely when $E_i=B-c\log p_i$ for all $i$. Fit one nonzero gap and test the remaining levels on separate samples. The source itself still has to be named before the experiment. Agreement would establish compatibility for that source. It would leave open why nature supplies it or selects that rule.

## 4. Race the clocks

For $m$ independent identical timers the survival probability is $(e^{-ht})^m$. Thus the minimum has rate $mh$. At fixed $x$, use $m=1,2,3$ with the same system, interaction and preparation. The reciprocal difference is

$$
C_t=R(x,h)-2R(x,2h)+R(x,3h)=\frac{h^2}{p_o g^2},\qquad
\frac{C_t}{C_x}=\left(\frac{h}{k}\right)^2 .
$$

Taking $x=0$ reuses one setting of section 3. Along with the reverse preparation at $x=0$, six distinct settings suffice for the basic calibration on one edge. The held-out $2k$ check is a seventh. The result has no absolute energy or time scale. A factor of $\hbar$ multiplies $h$ when ordinary units are restored. If the same clock and bit are reused across the system, the ratio must agree on every edge even when the gains differ.

**A matched rival.** For a symmetric continuous-time two-state Markov process of jump rate $j$ in each direction, the conditional transfer starting on the left solves $W'=j(1-2W)$, $W(0)=0$. At an exponential wait the flip rate is $p_o j/(h+2j)$. Choose $j(x)=2hg^2/(h^2+(v-x)^2)$ at the first rate. This reproduces every single-timer reading, including the fourth splitting. After freezing $j$, the reciprocal is affine in the timer count so $C_t=0$. The coherent block instead has strictly positive $C_t$. The table uses $p_o=25/61$, $v=k=1$, $g=0.6$, $h=0.8$ and $x=0$, giving $C_t=4.33777778$ versus zero.

## 5. What could go wrong?

* A deterministic wait need not give the parabola. At $v=1.25$, $k=1$, $g=0.4$ and $t=2$, the formula incorrectly infers about $0.605$. The fourth point fails.
* If the coupling depends on the splitting, even a perfect parabola can mislead. In the fully dephased limit with true $v=1.25$, use $g_x=0.4|(1.25-x)/(0.75-x)|$ at the four settings. This exactly imitates $v=0.75$ with fixed coupling 0.4. A constant error in the assigned splitting can shift the apparent gap for every schedule.
* If timers influence the coupling, share a common fluctuation, respond to the state, or have a refractory interval, the calculation of the minimum and the comparison with a frozen rival need independent checks.
* Exponential waits have an unbounded tail. With a hard deadline $T$, recording an ordinary bit value at the deadline if no timer rang changes the mean by at most $e^{-mhT}$ by coupling the capped and original trials. A rate lower bound is needed to guarantee a chosen error. A delay in switching or preparation has its own effect.
* With finite counts use simultaneous binomial intervals over all settings, widen for preparation and timing tolerances, then propagate to reciprocal rates, differences and ratios. If a rate or required denominator interval includes zero the ratio is unresolved. Keep raw counts and the held-out data. No experiment has yet been registered or run.

## 6. Scope of verification

The [ten Lean declarations](FlipRatio.lean) check probability ratios, reciprocal algebra, curvature, the inferred gap, the fourth point, the single-rate rival and the log-law equivalence. The block dynamics, exponential integration, probability interpretation, timer independence and system preparation are written assumptions or arguments. The [simulation](population.py) checks 400 spectra under complete phase averaging, 800 exponential cases including 25 direct time integrals, and 200 timer comparisons. It evaluates the illustrative fixed-sample error probabilities using the unrounded rates. It also checks counterexamples. These are code checks with synthetic parameters.

For comparison the code integrates a different waiting density. For $u=at\ge0$ use $(3/\pi)(\sin u/u)^4$. This folds the two-sided phase randomisation of [Boixo, Knill and Somma, discussion of the fourth power of sinc](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=901135#page=7) onto positive times. Folding preserves cosine averages, which are all the population test uses. The cosine transform vanishes for frequencies at least $4$ in $u$ by the fourfold convolution of the interval spectrum. Taking $2a\le |g|$ kills the cosine at $2\Omega$. This gives the dephased formula with $h^2$ replaced by zero. Cutting off at $U$ loses mass at most $1/(\pi U^3)$ by bounding the sine by one. A different mechanism from the exponential trigger is required. Neither randomisation method is claimed as new.

Run Python 3.12 with NumPy and SciPy and assertions enabled. The formal file imports only Mathlib. The local check used leanprover/lean4:v4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Put the compiled Mathlib and its dependencies on LEAN_PATH. No earlier Bounded Observer modules are required.

    python -B population.py
    lean -DwarningAsError=true FlipRatio.lean
