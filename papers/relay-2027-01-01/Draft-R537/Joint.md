# Can an internal reader distinguish the two sources?

**Daniel John Murray · Bounded Observer R537 · Conditional optimization**  
[Exact certificates](joint.py) · [Output](joint.txt) · [Formal upper bound](Cap.lean) · [Closed implementation](Whole.md)

A source offers one of three records of an unknown age. A converter is asked to make three specified weaker witnesses. The experiment has a clock of its own, with just two energy levels. It holds no readable copy of the age label. Can the converter pass the check? The answer still distinguishes the capabilities of two sources that have identical pairwise distinguishability.

## Physical contract

The two source families have energies $i=0,1,2$ with initial probabilities

$$
 \mu^-=(2,5,5)/12,\qquad \mu^+=(6,3,3)/12.
$$

The inputs are pure translates $x_\theta=\sum_i\sqrt{\mu_i}e^{-\mathrm i i\theta}|i\rangle$ where the exponent means $`-\mathrm i\,i\theta`$ with energy index $i$. At the three ages $0,2\pi/3,4\pi/3$ their pairwise overlaps are respectively $-1/4$ and $+1/4$. Here minus and plus refer to those signs. Each requested target has probabilities $(7,1,1)/9$ and the same energy labels. The desired joint state $Y_\theta$ is the product of $k$ such states. Write $\beta_j$ for its energy probabilities and $|j\rangle$ for its normalized occupied direction at energy $j$. The population in a degenerate space orthogonal to that direction cannot help pass the check.

A sealed clock $R_\theta=(|0\rangle+e^{-\mathrm i\theta}|1\rangle)/\sqrt2$ accompanies the input but is inaccessible to the converter. It is aligned at preparation. The converter receives one source, stationary ancillas independent of the source and clock, and any amount of work in energy eigenstates. It has to submit on every trial. Its isometry conserves the additive bare energy, with all outgoing systems counted including anything discarded. The judge receives the submitted systems and clock only. It uses the minimal test $P$ that accepts every aligned ideal pair with certainty under continuous time translations, as derived in [Clock](Clock.md).

No external time register is needed. [Whole](Whole.md) constructs the mean input directly in one total energy eigenspace. All allowed converter and comparator operations give the same score at every common phase. The choice to conserve this particular additive generator is extra physics relative to observing only three discrete ticks.

## 1. The effective test

Contract $P$ with $R_0$. In the target directions the resulting matrix $A$ is tridiagonal. With absent probabilities set to zero,

$$
 A_{jj}=\tfrac12\left(\frac{\beta_j}{\beta_{j-1}+\beta_j}+
 \frac{\beta_j}{\beta_j+\beta_{j+1}}\right),\qquad
 A_{j,j+1}=\frac{\sqrt{\beta_j\beta_{j+1}}}{2(\beta_j+\beta_{j+1})}.
$$

Each term follows by retaining one total energy of the clock and target. For $v_j=\sqrt{\beta_j}u_j$ the deficit is

```math
 \|v\|^2-v^*Av
 =\tfrac12\sum_{j=0}^{2k-1}
 \frac{\beta_j\beta_{j+1}}{\beta_j+\beta_{j+1}}\,|u_j-u_{j+1}|^2 .
```

Thus perfect acceptance forces a constant ratio on the connected chain. The eigenvalue one is simple and belongs to the intended product. If the second eigenvalue is $\lambda<1$, a pass rate $s$ bounds the fidelity $F$ of an arbitrary submission with the product by $F\ge1-(1-s)/(1-\lambda)$. This conclusion requires the calibrated independent clock at fixed phase, or an implementation reduced to it by covariance. A malicious device sharing the clock or its purifier could evade this model. A weaker measurement accepting extra modes need not obey the bound.

## 2. Exact reduction to a finite optimization

Condition on an input work energy. Resolve discarded systems into energy eigenvectors $\alpha$ and let $h$ be the change of submitted energy relative to source energy. At fixed discarded energy a source component $i$ can contribute only at $j=i+h$. In the occupied target direction let the amplitude including $\sqrt{\mu_i}$ be $v_{h,\alpha,i}$. The isometry gives

$$
 \sum_{h,\alpha}|v_{h,\alpha,i}|^2\le\mu_i,\qquad i=0,1,2.
$$

For each $h$ take $A_h$ to be the restriction to $i+h$ with $0\le i+h\le2k$. Missing entries are zero. The score is the sum of $`v_{h,\alpha}^*A_hv_{h,\alpha}`$. Only $-2\le h\le2k$ matter. Since the entries of $A$ are nonnegative, taking absolute values only increases each quadratic form. Cauchy–Schwarz lets us combine all discarded directions at each shift by adding squared amplitudes coordinatewise. Conversely any such nonnegative allocation has an isometric implementation. Put its components into orthogonal exhaust labels of energies $E_{\rm work}-h$, dividing by $\sqrt{\mu_i}$ on input $i$. Different inputs map to distinct total energies. Choose enough starting work if positive shifts are needed. Spare weight can be assigned within an allowed shift to increase or maintain the score. The maximizing constructions below use only nonpositive shifts.

It follows that any diagonal matrix $D$ with $D-A_h\ge0$ for all $h$ bounds the score by $\sum_i \mu_i D_{ii}$. A matching feasible allocation proves equality. This argument also covers mixed stationary supplies by linearity and conditioning on a pure eigenstate decomposition.

## 3. Two sharp comparisons

| Requested witnesses | Source | Best internal pass probability |
|---:|---|---:|
| 2 | Minus | $70924267/74849184$ |
| 3 | Minus | $1945993/2086080$ or 93.28467748% |
| 3 | Plus | 97.37664967% |

For the minus triple use $D=\mathrm{diag}(46321/43460,77/80,17/20)$. The nine tests involve tridiagonal matrices of size at most three. Starting at the left of each nonempty restriction, set $l_0$ to its first diagonal entry in $D-A_h$. Each later pivot is the next diagonal minus the squared off-diagonal divided by the previous pivot. The earlier pivots are positive and the last is nonnegative, vanishing at shifts $0,-1,-2$. The [certificate script](joint.py) uses rational arithmetic throughout this test.

For attainment start with input masses $\mu^-$. At shift zero use all remaining mass of the first input. In the kernel of $D-A_h$ the ratio of successive squared amplitudes is $l_i^2/(A_{i+h,i+h+1})^2$. Use these ratios to determine the remaining masses and subtract them from the available amounts. Do the same at $-1$, starting with the remaining second input, then at $-2$ with the third. All remainders are nonnegative, and the last step exhausts the budget. The [exact masses](joint.txt) also verify the two-witness case with the corresponding pivots.

For the plus triple, spend every input at shift zero. Let $u_i=\sqrt{\mu_i^+}$. The optimum is $u^\top A_0u$. The candidate diagonal price is $`(A_0u)_i/u_i`$. Round each of the off-diagonal contributions upwards to a multiple of $10^{-19}$ by integer square roots. The rounded prices certify all nine inequalities with rationals and bound the total to within $2\cdot10^{-19}$ of the construction. For strict equality, the unrounded shift-zero inequality is the weighted sum of squares obtained from the positive kernel vector $u$. For the other shifts the lower endpoints also certify positivity, as verified in the [replay](joint.py).

The [formal calculation](Cap.lean) covers the minus triple. It writes each real amplitude as $\sqrt{b_j}x_i$, where $b=(343,147,168,43,24,3,1)$ are unnormalized target weights. This removes every radical. Padded zeros handle absent modes. For each of the nine shifts the difference between bound and score is checked by a sum of three nonnegative squares. The formal result adds the inequalities for an arbitrary finite number of contributions under the three mass constraints. It also checks a two-point error margin. The physical reduction and the attaining isometry are paper arguments and numerical checks.

## 4. A discriminating protocol

Prepare the minus or plus circuit as specified. Isolate the clock and preparation remainder, and apply a calibrated joint projection to every submission and its clock. Include any missing submissions as failures. Check the phase relationship by dephasing the clock in a control arm. With its marginal energies unchanged this removes the interference terms. Then $A$ becomes diagonal and no submission can exceed $17/20$ for the triple. In the actual fixed optimal circuits the scores fall to about 70.11% and 68.70%.

A lower confidence bound on the true score above $1945993/2086080$ excludes the minus-source model with the stated budgets. For example a reported 95.3% with total absolute error below two percentage points suffices. Under independent identically distributed trials, a prespecified one-sided Hoeffding allowance at 95% confidence with 20,000 trials is about 0.00866. This leaves about 0.0113 for systematic error if the total budget is 0.02. A lower score cannot identify the source since a device can deliberately perform poorly. These are prospective design numbers. The closed circuit has not supplied 20,000 independent trials. A single recurrence with an erased notebook is not a new independent preparation.

A violation could expose an extra reference, preparation leakage, an incorrect energy model or a different test. This comparison distinguishes specific implementations inside conventional quantum mechanics. It is not a prediction against quantum mechanics or a measurement of the structure of our universe.
